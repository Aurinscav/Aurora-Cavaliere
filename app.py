"""Aurora Cavaliere: interactive portfolio.  Run with:  streamlit run app.py"""
import re
from datetime import date
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from data import (CERTIFICATIONS, EXPERIENCE, HIGHLIGHTS, PROFILE, PROJECTS,
                  SKILLS)

st.set_page_config(page_title=f"{PROFILE['name']} · Portfolio",
                   page_icon="⚗️", layout="wide")

ACCENT = "#1F7A5C"
TYPE_COLORS = {"Consulting": "#1F7A5C", "Research": "#3B6EA5",
               "Industry": "#C77D2E", "Teaching": "#8A5FA8",
               "Education": "#8C8C8C"}

st.markdown(f"""
<style>
  .block-container {{padding-top: 2rem; max-width: 1150px;}}
  h1, h2, h3 {{letter-spacing: -0.01em;}}
  .tag {{display:inline-block; padding:2px 10px; margin:2px 4px 2px 0;
         border-radius:999px; font-size:0.78rem;
         background:{ACCENT}1A; color:{ACCENT}; border:1px solid {ACCENT}40;}}
  .tool {{display:inline-block; padding:2px 8px; margin:2px 4px 2px 0;
          border-radius:6px; font-size:0.76rem; background:#00000010;}}
  .muted {{color:#6b6b6b; font-size:0.9rem;}}
</style>""", unsafe_allow_html=True)


def chips(items, cls="tag"):
    return "".join(f'<span class="{cls}">{i}</span>' for i in items)


# ---------- Sidebar ----------
with st.sidebar:
    st.markdown(f"## {PROFILE['name']}")
    st.caption(PROFILE["title"])
    PAGES = ["About", "Experience", "Projects", "Skills", "Contact"]
    # The page lives in the URL (?page=...&exp=...) so every view has its own link
    wanted = st.query_params.get("page", "About")
    page = st.radio("Navigate", PAGES, label_visibility="collapsed",
                    index=PAGES.index(wanted) if wanted in PAGES else 0)
    if page != wanted:
        st.query_params.clear()
        st.query_params["page"] = page
    st.divider()
    st.markdown(f"📍 {PROFILE['location']}  \n🛂 {PROFILE['work_rights']}")
    st.markdown(f"[✉️ Email](mailto:{PROFILE['email']}) · "
                f"[in LinkedIn]({PROFILE['linkedin']})")
    cv = Path(__file__).parent / "cv.pdf"
    if cv.exists():
        st.download_button("⬇️ Download CV", cv.read_bytes(),
                           file_name="Aurora_Cavaliere_CV.pdf",
                           width='stretch')


# ---------- About ----------
if page == "About":
    st.title(PROFILE["name"])
    st.subheader(PROFILE["title"])
    st.markdown(f"#### {PROFILE['tagline']}")
    st.write("")
    cols = st.columns(len(HIGHLIGHTS))
    for col, (num, label) in zip(cols, HIGHLIGHTS):
        col.metric(label, num)
    st.write("")
    left, right = st.columns([3, 2])
    with left:
        st.markdown("### Profile")
        for line in PROFILE["summary"]:
            st.markdown(f"- {line}")
    with right:
        st.markdown("### Focus areas")
        st.markdown(chips(["Reactor design & scale-up", "Synthetic fuels / DAC",
                           "Pyrolysis", "Plasma processes", "Adsorption & catalysis",
                           "LCA", "Techno-economics", "HAZOP & safety"]),
                    unsafe_allow_html=True)
        st.markdown("### Open to")
        st.markdown("Process / sustainability engineering and technical "
                    "consulting roles, in London, across Europe or remote.")


# ---------- Experience ----------
elif page == "Experience":
    EXP_DIR = Path(__file__).parent / "experiences"
    BY_ID = {e["id"]: e for e in EXPERIENCE}

    def dates(e):
        start = pd.to_datetime(e["start"]).strftime("%b %Y")
        end = "Present" if e["end"] is None else pd.to_datetime(e["end"]).strftime("%b %Y")
        return f"{start} – {end}"

    def open_exp(exp_id):
        st.query_params["page"] = "Experience"
        if exp_id:
            st.query_params["exp"] = exp_id
        elif "exp" in st.query_params:
            del st.query_params["exp"]

    def read_sections(exp_id):
        """Split experiences/<id>.md into (heading, body) pairs, dropping
        comments and sections that have no real content yet."""
        f = EXP_DIR / f"{exp_id}.md"
        if not f.exists():
            return []
        text = re.sub(r"<!--.*?-->", "", f.read_text(encoding="utf-8"), flags=re.S)
        sections, heading, body = [], None, []
        for line in text.splitlines():
            if line.startswith("## "):
                if heading or "".join(body).strip():
                    sections.append((heading, "\n".join(body).strip()))
                heading, body = line[3:].strip(), []
            else:
                body.append(line)
        sections.append((heading, "\n".join(body).strip()))
        return [(h, b) for h, b in sections if b]

    selected = st.query_params.get("exp")

    # ----- One experience: its own page -----
    if selected in BY_ID:
        e = BY_ID[selected]
        st.button("← All experience", on_click=open_exp, args=(None,))
        st.title(e["role"])
        st.markdown(f"#### {e['org']}")
        st.markdown(
            f'<span class="tag" style="background:{TYPE_COLORS[e["type"]]}22;'
            f'color:{TYPE_COLORS[e["type"]]};border-color:{TYPE_COLORS[e["type"]]}55">'
            f'{e["type"]}</span> <span class="muted">{e["place"]} · {dates(e)}</span>',
            unsafe_allow_html=True)
        st.write("")

        sections = read_sections(selected)

        def show(secs):
            for heading, body in secs:
                if heading:
                    st.markdown(f"### {heading}")
                st.markdown(body)

        # Interactive tools (experiences/interactive/<id>.py) go right after the Overview
        tool = EXP_DIR / "interactive" / f"{selected}.py"
        split = 1 if sections and (sections[0][0] or "").lower() == "overview" else 0
        show(sections[:split])
        if tool.exists():
            import importlib.util
            spec = importlib.util.spec_from_file_location(
                f"tool_{selected}".replace("-", "_"), tool)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            st.markdown("### Explore it")
            with st.container(border=True):
                mod.render()
        show(sections[split:])
        if not sections and not tool.exists():
            st.info(f"Nothing here yet. Write this page in experiences/{selected}.md")

        # Photos: experiences/gallery/<id>/*  or  media/<id>__*  (one flat folder)
        IMG = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
        img_dir = EXP_DIR / "gallery" / selected
        media = Path(__file__).parent / "media"
        imgs = [p for p in img_dir.glob("*") if p.suffix.lower() in IMG] if img_dir.exists() else []
        if media.exists():
            imgs += [p for p in media.glob(f"{selected}__*") if p.suffix.lower() in IMG]
        imgs = sorted({p.name.split("__")[-1]: p for p in imgs}.values(),
                      key=lambda p: p.name.split("__")[-1])
        if imgs:
            st.markdown("### Gallery")
            from PIL import Image
            # rows of up to 2; column widths follow each image's shape so a row
            # of portrait + landscape photos shows them at the same height
            for r in range(0, len(imgs), 2):
                row = imgs[r:r + 2]
                ratios = []
                for img in row:
                    with Image.open(img) as im:
                        ratios.append(im.width / im.height)
                for col, img in zip(st.columns(ratios), row):
                    # "1_first sketch.jpg" -> "First sketch" (number only sets the order)
                    cap = re.sub(r"^\d+[_\- ]*", "", img.stem.split("__")[-1]).replace("_", " ").replace("-", " ")
                    col.image(str(img), caption=(cap[:1].upper() + cap[1:]).replace("P and ID", "P&ID"), width="stretch")

        # previous / next role
        st.divider()
        ids = [x["id"] for x in EXPERIENCE]
        k = ids.index(selected)
        left, _, right = st.columns([2, 1, 2])
        if k > 0:
            prev = BY_ID[ids[k - 1]]
            left.button(f"← {prev['org']}", on_click=open_exp, args=(prev["id"],),
                        width="stretch")
        if k < len(ids) - 1:
            nxt = BY_ID[ids[k + 1]]
            right.button(f"{nxt['org']} →", on_click=open_exp, args=(nxt["id"],),
                         width="stretch")

    # ----- Overview: timeline + a card per experience -----
    else:
        st.title("Experience")
        kinds = list(TYPE_COLORS)
        chosen = st.multiselect("Show", kinds, default=kinds)
        exp = [e for e in EXPERIENCE if e["type"] in chosen]

        if exp:
            df = pd.DataFrame([{
                "Role": f"{e['role']} · {e['org']}",
                "Start": e["start"],
                "End": e["end"] or date.today().isoformat(),
                "Type": e["type"]} for e in exp])
            fig = px.timeline(df, x_start="Start", x_end="End", y="Role",
                              color="Type", color_discrete_map=TYPE_COLORS)
            fig.update_yaxes(autorange="reversed", title=None)
            fig.update_layout(height=70 + 42 * len(df), margin=dict(l=0, r=0, t=10, b=0),
                              legend=dict(orientation="h", y=-0.15, title=None),
                              plot_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, width='stretch')

        st.caption("Open any role to see the full story.")
        for i in range(0, len(exp), 2):
            cols = st.columns(2)
            for col, e in zip(cols, exp[i:i + 2]):
                with col.container(border=True):
                    st.markdown(f"**{e['role']}**  \n{e['org']}")
                    st.markdown(f'<span class="muted">{dates(e)} · {e["type"]}</span>',
                                unsafe_allow_html=True)
                    if e["bullets"]:
                        st.markdown(f"- {e['bullets'][0]}")
                    st.button("Open →", key=f"open-{e['id']}", on_click=open_exp,
                              args=(e["id"],))


# ---------- Projects ----------
elif page == "Projects":
    st.title("Projects")
    all_tags = sorted({t for p in PROJECTS for t in p["tags"]})
    all_tools = sorted({t for p in PROJECTS for t in p["tools"]})
    c1, c2, c3 = st.columns([2, 2, 2])
    tags = c1.multiselect("Filter by theme", all_tags)
    tools = c2.multiselect("Filter by tool", all_tools)
    query = c3.text_input("Search", placeholder="e.g. HAZOP, CO₂, catalyst")

    def keep(p):
        text = " ".join([p["name"], p["client"], p["problem"], p["work"],
                         *p["tags"], *p["tools"]]).lower()
        return ((not tags or set(tags) & set(p["tags"]))
                and (not tools or set(tools) & set(p["tools"]))
                and (not query or query.lower() in text))

    shown = [p for p in PROJECTS if keep(p)]
    st.caption(f"{len(shown)} of {len(PROJECTS)} projects")
    for i in range(0, len(shown), 2):
        cols = st.columns(2)
        for col, p in zip(cols, shown[i:i + 2]):
            with col.container(border=True):
                st.markdown(f"### {p['name']}")
                st.markdown(f'<span class="muted">{p["client"]}</span>',
                            unsafe_allow_html=True)
                st.markdown(chips(p["tags"]), unsafe_allow_html=True)
                st.markdown(f"**Challenge:** {p['problem']}")
                st.markdown(f"**What I did:** {p['work']}")
                st.markdown(chips(p["tools"], "tool"), unsafe_allow_html=True)
    if not shown:
        st.info("No projects match those filters.")


# ---------- Skills ----------
elif page == "Skills":
    st.title("Skills")
    cols = st.columns(len(SKILLS))
    for col, (group, items) in zip(cols, SKILLS.items()):
        col.markdown(f"**{group}**")
        for it in items:
            col.markdown(f"- {it}")

    st.markdown("### Where each skill was used")
    st.caption("Built from the projects page. Hover over a cell for details.")
    rows = [{"Project": p["name"], "Skill": s}
            for p in PROJECTS for s in p["tags"] + p["tools"]]
    m = pd.crosstab(pd.DataFrame(rows)["Skill"], pd.DataFrame(rows)["Project"])
    m = m.loc[m.sum(axis=1).sort_values(ascending=False).index]
    fig = px.imshow(m, color_continuous_scale=["#FFFFFF", ACCENT], aspect="auto")
    fig.update_traces(hovertemplate="%{y} → %{x}<extra></extra>")
    fig.update_layout(coloraxis_showscale=False, height=560,
                      margin=dict(l=0, r=0, t=10, b=0),
                      xaxis_title=None, yaxis_title=None)
    st.plotly_chart(fig, width='stretch')

    st.markdown("### Certifications")
    st.dataframe(pd.DataFrame(CERTIFICATIONS,
                              columns=["Certification", "Issuer", "Date"]),
                 hide_index=True, width='stretch')


# ---------- Contact ----------
elif page == "Contact":
    st.title("Get in touch")
    st.write("Hiring for process, sustainability or technical consulting work? "
             "I'd be glad to talk.")
    with st.form("contact"):
        name = st.text_input("Your name")
        company = st.text_input("Company")
        msg = st.text_area("Message")
        sent = st.form_submit_button("Prepare email")
    if sent:
        from urllib.parse import quote
        subject = quote(f"Portfolio enquiry from {name} ({company})")
        body = quote(msg)
        st.link_button("Open in your email app",
                       f"mailto:{PROFILE['email']}?subject={subject}&body={body}")
    st.markdown(f"**Email:** {PROFILE['email']}  \n"
                f"**LinkedIn:** [{PROFILE['linkedin'].split('/')[-1]}]({PROFILE['linkedin']})")
