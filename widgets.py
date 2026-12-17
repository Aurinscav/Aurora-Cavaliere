"""Reusable interactive pieces for the experience pages."""
import textwrap
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st
from PIL import Image

ACCENT = "#1F7A5C"
ASSETS = Path(__file__).parent / "media"
if not ASSETS.exists():
    ASSETS = Path(__file__).parent / "experiences" / "interactive" / "assets"


def hotspot_image(key, image_file, spots, crop=None, height=560):
    """Show a drawing with numbered hotspots. Hover a dot for its name;
    click it (or pick it from the list) to read what it does.

    spots: list of dicts {label, x, y, title, text} in original-image pixels.
    """
    path = ASSETS / image_file
    if not path.exists():
        st.info("Interactive drawing coming soon.")
        return
    img = Image.open(path).convert("RGB")
    if crop:
        img = img.crop(crop)
        spots = [dict(s, x=s["x"] - crop[0], y=s["y"] - crop[1]) for s in spots]
    W, H = img.size
    scale = 1400 / W if W > 1400 else 1.0
    bg = img.resize((int(W * scale), int(H * scale)))

    fig = go.Figure()
    fig.add_layout_image(dict(source=bg, x=0, y=0, sizex=W, sizey=H,
                              xref="x", yref="y", layer="below"))
    fig.add_trace(go.Scatter(
        x=[s["x"] for s in spots], y=[s["y"] for s in spots],
        mode="markers+text", text=[s["label"] for s in spots],
        textfont=dict(color="white", size=12, family="sans-serif"),
        marker=dict(size=26, color=ACCENT, opacity=0.85,
                    line=dict(color="white", width=2)),
        customdata=list(range(len(spots))),
        hovertemplate="<b>%{hovertext}</b><extra></extra>",
        hovertext=[s["title"] for s in spots]))
    fig.update_xaxes(visible=False, range=[0, W])
    fig.update_yaxes(visible=False, range=[H, 0], scaleanchor="x")
    fig.update_layout(height=height, margin=dict(l=0, r=0, t=0, b=0),
                      plot_bgcolor="white", showlegend=False, dragmode=False)

    event = st.plotly_chart(fig, key=f"{key}-fig", on_select="rerun",
                            selection_mode="points", width="stretch",
                            config={"displayModeBar": False})
    titles = [f"{s['label']} · {s['title']}" for s in spots]
    clicked = None
    try:
        pts = event.selection.points
        if pts:
            clicked = titles[pts[0]["point_index"]]
    except Exception:
        pass
    if clicked:
        st.session_state[f"{key}-pick"] = clicked
    pick = st.selectbox("Click a dot on the drawing, or choose a part:", titles,
                        key=f"{key}-pick")
    s = spots[titles.index(pick)]
    st.info(f"**{s['title']}**  \n{s['text']}")


def flow_diagram(steps, selected=None, height=230, recycles=(), inputs=None):
    """Draw a left-to-right process flow. steps: list of (name, colour).
    recycles: (from_index, to_index, label) loops drawn above the boxes,
    running from the top of one box back to the top of an earlier one.
    inputs: (step_index, [labels]) small input boxes drawn below one step."""
    fig = go.Figure()
    n = len(steps)
    for i, (name, colour) in enumerate(steps):
        x0, x1 = i * 1.4, i * 1.4 + 1.1
        on = name == selected
        fig.add_shape(type="rect", x0=x0, x1=x1, y0=0, y1=1,
                      line=dict(color=colour, width=3 if on else 1.5),
                      fillcolor=colour if on else "white", layer="below")
        fig.add_annotation(x=(x0 + x1) / 2, y=0.5, text="<br>".join(textwrap.wrap(name, 14, break_long_words=False)),
                           showarrow=False,
                           font=dict(size=13, color="white" if on else "#222"))
        if i < n - 1:
            fig.add_annotation(x=x1 + 0.28, y=0.5, ax=x1 + 0.02, ay=0.5,
                               xref="x", yref="y", axref="x", ayref="y",
                               showarrow=True, arrowhead=3, arrowsize=1.3,
                               arrowwidth=2, arrowcolor="#777", text="")
    bottom = -0.15
    if inputs:
        idx, labels = inputs
        cx = idx * 1.4 + 0.55
        m = len(labels)
        for j, lab in enumerate(labels):
            bx = cx + (j - (m - 1) / 2) * 1.25
            fig.add_shape(type="rect", x0=bx - 0.55, x1=bx + 0.55, y0=-1.05, y1=-0.6,
                          line=dict(color="#C77D2E", width=1.2), fillcolor="#FFF4E5")
            fig.add_annotation(x=bx, y=-0.825, text="<br>".join(textwrap.wrap(lab, 14, break_long_words=False)),
                               showarrow=False,
                               font=dict(size=11, color="#7A4A12"))
            fig.add_annotation(x=cx + (j - (m - 1) / 2) * 0.25, y=0.0, ax=bx, ay=-0.6,
                               xref="x", yref="y", axref="x", ayref="y", showarrow=True,
                               arrowhead=3, arrowsize=1, arrowwidth=1.5,
                               arrowcolor="#C77D2E", text="")
        bottom = -1.15
    top = 1.15
    for k, (a, b, label) in enumerate(recycles):
        xa, xb = a * 1.4 + 0.55, b * 1.4 + 0.55
        y = 1.4
        fig.add_shape(type="path", path=f"M {xa},1 L {xa},{y} L {xb},{y} L {xb},1.06",
                      line=dict(color="#8A5FA8", width=2, dash="dot"))
        fig.add_annotation(x=xb, y=1.0, ax=xb, ay=1.12, xref="x", yref="y",
                           axref="x", ayref="y", showarrow=True, arrowhead=3,
                           arrowsize=1.2, arrowwidth=2, arrowcolor="#8A5FA8", text="")
        fig.add_annotation(x=(xa + xb) / 2, y=y, text=label, showarrow=False,
                           yshift=10, font=dict(size=12, color="#8A5FA8"))
        top = max(top, y + 0.3)
    fig.update_xaxes(visible=False, range=[-0.1, n * 1.4 - 0.2])
    fig.update_yaxes(visible=False, range=[bottom, top])
    fig.update_layout(height=height, margin=dict(l=0, r=0, t=0, b=0),
                      plot_bgcolor="rgba(0,0,0,0)", dragmode=False)
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
