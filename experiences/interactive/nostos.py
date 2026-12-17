"""Interactive tools for the NOSTOS page. Flows are from Aurora's mass balance."""
import plotly.graph_objects as go
import streamlit as st

from widgets import flow_diagram

GREEN, BLUE, ORANGE, GREY, PURPLE, RED = (
    "#1F7A5C", "#3B6EA5", "#C77D2E", "#8C8C8C", "#8A5FA8", "#C0392B")

# (source, target, flow, kind)  kind: feed / main / product / waste / recycle
LINKS = [
    ("Refuse-derived fuel", "Syngas generation", 8082.80, "feed"),
    ("Oxygen", "Syngas generation", 2992.79, "feed"),
    ("Chemicals", "Syngas generation", 208.65, "feed"),
    ("Steam", "Syngas generation", 937.37, "feed"),
    ("CO₂ purge", "Syngas generation", 391.03, "feed"),
    ("Syngas generation", "Solid residues", 1446.58, "waste"),
    ("Syngas generation", "Effluent", 1747.02, "waste"),
    ("Syngas generation", "WGS unit", 9419.04, "main"),
    ("Steam for WGS", "WGS unit", 1891.60, "feed"),
    ("Recycle to WGS", "WGS unit", 612.73, "recycle"),
    ("WGS unit", "Wastewater", 921.09, "waste"),
    ("WGS unit", "CO₂ capture", 11002.28, "main"),
    ("Fresh MEA", "CO₂ capture", 101.01, "feed"),
    ("CO₂ capture", "CO₂ separated", 7092.65, "product"),
    ("CO₂ capture", "Waste water", 115.29, "waste"),
    ("CO₂ capture", "SEOS system", 3895.35, "main"),
    ("SEOS system", "Distillation", 2001.33, "main"),
    ("SEOS system", "Water removed from zeolite", 1894.02, "waste"),
    ("Distillation", "Olefins", 1356.48, "product"),
    ("Distillation", "Light gas", 644.85, "main"),
    ("Light gas", "Recycle to WGS unit", 612.60, "recycle"),
    ("Light gas", "Tail gas", 32.25, "waste"),
]
KIND_COLOUR = {"feed": "rgba(59,110,165,0.35)", "main": "rgba(140,140,140,0.35)",
               "product": "rgba(31,122,92,0.6)", "waste": "rgba(199,125,46,0.5)",
               "recycle": "rgba(138,95,168,0.6)"}

ROUTES = {
    "A · Conventional (STM-MTO)": [
        ("Syngas conditioning", GREY), ("Carbon capture", GREY), ("Methanol synthesis", ORANGE),
        ("Methanol purification", ORANGE), ("Olefin synthesis", ORANGE), ("Olefin separation", ORANGE)],
    "B · Combined (SEOS)": [
        ("Syngas conditioning", GREY), ("Carbon capture", GREY),
        ("Olefin synthesis (SEOS)", GREEN), ("Olefin purification", GREEN)],
}
# Recycle loops from the process diagrams: (from step, back to step, label)
RECYCLES = {
    "A · Conventional (STM-MTO)": [(3, 2, "Syngas recycle"), (5, 4, "Methanol/DME recycle")],
    "B · Combined (SEOS)": [(3, 2, "Syngas recycle")],
}

# Read from Aurora's conversion figure (approximate)
CONVERSION = [("STM 10 bar / MTO 1 bar", "Conventional 2 steps", 7),
              ("50 bar", "Conventional 2 steps", 64),
              ("80 bar", "Conventional 2 steps", 73),
              ("10 bar, no sorption", "Combined process", 19),
              ("10 bar, sorption-enhanced", "Combined process", 95)]


def render():
    # ---------------- Process A vs B ----------------
    st.markdown("#### 1 · Two routes from syngas to olefins")
    route = st.segmented_control("Route", list(ROUTES), default=list(ROUTES)[1],
                                 key="nostos-route", label_visibility="collapsed") \
        or list(ROUTES)[1]
    flow_diagram(ROUTES[route], height=280, recycles=RECYCLES[route])
    a, b = len(ROUTES[list(ROUTES)[0]]), len(ROUTES[list(ROUTES)[1]])
    if route.startswith("A"):
        st.caption(f"{a} main units and two recycle loops: unconverted syngas back to methanol "
                   "synthesis, and methanol/DME back to olefin synthesis.")
    else:
        st.caption(f"{b} main units and one syngas recycle: one sorption-enhanced reactor replaces "
                   f"the whole methanol step and its recycle ({a - b} fewer units). The 3A adsorbent strips water in situ, pushing "
                   "the equilibrium towards olefins.")

    st.divider()

    # ---------------- Conversion ----------------
    st.markdown("#### 2 · How much CO + CO₂ gets converted?")
    fig = go.Figure(go.Bar(
        x=[c[0] for c in CONVERSION], y=[c[2] for c in CONVERSION],
        marker_color=[GREY, GREY, GREY, BLUE, GREEN],
        text=[f"~{c[2]}%" for c in CONVERSION], textposition="outside",
        customdata=[c[1] for c in CONVERSION],
        hovertemplate="%{customdata}<br>%{x}: ~%{y}%<extra></extra>"))
    fig.update_layout(height=330, margin=dict(l=0, r=0, t=20, b=0), yaxis_range=[0, 110],
                      yaxis_title="CO + CO₂ conversion (%)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
    st.caption("At only 10 bar, sorption enhancement beats the conventional route at 80 bar. "
               "Values read from the study's figure.")

    st.divider()

    # ---------------- Sankey ----------------
    st.markdown("#### 3 · Follow the mass through the plant")
    c1, c2 = st.columns([2, 1])
    show = c1.pills("Highlight", ["Everything", "Products", "Wastes", "Recycles"],
                    default="Everything", key="nostos-hl") or "Everything"
    feed = c2.number_input("RDF feed (t/h)", 0.1, 1000.0, 10.0, 1.0,
                           help="Scales the whole mass balance linearly")
    rdf = LINKS[0][2]
    f = feed / rdf

    pick = {"Products": "product", "Wastes": "waste", "Recycles": "recycle"}.get(show)
    nodes = list(dict.fromkeys([l[0] for l in LINKS] + [l[1] for l in LINKS]))
    colours = [KIND_COLOUR[k] if (pick is None or k == pick) else "rgba(200,200,200,0.15)"
               for *_, k in LINKS]
    fig = go.Figure(go.Sankey(
        arrangement="snap",
        node=dict(label=nodes, pad=14, thickness=14, color="#4a4a4a",
                  hovertemplate="%{label}: %{value:,.2f} t/h<extra></extra>"),
        link=dict(source=[nodes.index(l[0]) for l in LINKS],
                  target=[nodes.index(l[1]) for l in LINKS],
                  value=[l[2] * f for l in LINKS], color=colours,
                  hovertemplate="%{source.label} → %{target.label}: %{value:,.2f} t/h<extra></extra>")))
    fig.update_layout(height=560, margin=dict(l=0, r=0, t=10, b=0),
                      font=dict(size=12, color="#111"))
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})

    olefins = 1356.48 * f
    co2 = 7092.65 * f
    m1, m2, m3 = st.columns(3)
    m1.metric("Olefins", f"{olefins:,.2f} t/h", f"{1356.48 / rdf:.1%} of RDF mass",
              delta_color="off")
    m2.metric("CO₂ separated", f"{co2:,.2f} t/h", f"{7092.65 / rdf:.0%} of RDF mass",
              delta_color="off")
    m3.metric("Light gas recycled", f"{612.60 / 644.85:.0%}")
    st.caption("Mass balance from the study's model, scaled linearly to the feed you choose.")
