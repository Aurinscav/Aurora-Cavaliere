"""Interactive tools for the plasma nitrogen-fixation page.
All numbers come from Aurora's slides."""
import plotly.graph_objects as go
import streamlit as st

from widgets import flow_diagram, hotspot_image

GREEN, BLUE, ORANGE, GREY, PURPLE = "#1F7A5C", "#3B6EA5", "#C77D2E", "#8C8C8C", "#8A5FA8"

ROUTES = {
    "Haber–Bosch today": {
        "colour": GREY,
        "steps": {
            "Air + natural gas": "Nitrogen comes from air; hydrogen from natural gas, so the route is tied to fossil fuel and its price swings.",
            "Hydrogen production": "**25–35 atm, 700–1100 °C.** Steam reforming takes **60–70% of the total energy**: the biggest target for decarbonisation.",
            "Ammonia synthesis": "**200–400 atm, 400–600 °C.** The Haber–Bosch loop uses **20–30%** of the energy. Compression, recycle, cooling and separation add about **10%**.",
            "Product collection": "Ammonia is collected and shipped to fertiliser plants, often over long, fragile supply chains.",
            "Fertilisers": "The problem reduces to two questions: **a better H₂ source**, and **a better synthesis** using that H₂.",
        },
    },
    "Electrochemical (EAS)": {
        "colour": BLUE,
        "steps": {
            "Air + renewables": "Renewable electricity replaces natural gas: zero-carbon, modular, distributed.",
            "Electrochemical synthesis": "Needs **8–10 kWh per kg** of ammonia. Constraints: grid variability, expensive or rare metals, pure water.",
            "Ammonia": "Today **£450–760+ per tonne**, against £150–300 for conventional ammonia. Scale-up is still a challenge.",
            "Fertilisers": "Who is moving: Topsoe and Johnson Matthey; start-ups NitroVolt and Ammobia.",
        },
    },
    "Plasma NOx": {
        "colour": PURPLE,
        "steps": {
            "Air + renewables": "Non-thermal (cold) plasma: hot electrons, while ions and gas stay near room temperature. Runs on renewable power.",
            "Plasma reactor": "Challenges: **high energy demand**, keeping the plasma **uniform** and **avoiding hotspots**, and understanding NOx kinetics under non-thermal plasma.",
            "Absorption in water": "Challenges: **incomplete absorption** (some NO₂ may escape as emissions) and NO recycling efficiency.",
            "Product collection": "Nitrate-rich water collected for use as fertiliser.",
            "Fertilisers": "Thermal plasma (> 1000 °C, Birkeland–Eyde) is impractical; the gap is a cold-plasma route that is efficient and stable.",
        },
    },
    "Our approach: plasma fluidised bed": {
        "colour": GREEN,
        "steps": {
            "Air + renewables": "Same clean inputs: air and renewable electricity, with less water than electrochemical routes.",
            "Plasma fluidised bed": "Large gas–solid contact → **higher conversion**. Excellent mixing → **uniform, stable plasma**. High heat transfer → **no hotspots**. Room for **catalytic particles**, and **easier scale-up** than pure plasma reactors.",
            "In-situ absorption": "Reactive species are absorbed inside the bed itself, tackling the escape problem of the plasma-NOx route.",
            "Fertilisers": "Made close to the farm: less exposure to geopolitical price swings and remote supply chains.",
        },
    },
}

PILOT_SPOTS = [
    {"label": "1", "x": 1305, "y": 1135, "title": "Liquid reservoir", "text": "Holds the absorbing liquid fed to the system."},
    {"label": "2", "x": 1065, "y": 1135, "title": "Pump", "text": "Circulates the liquid from the reservoir through the rig."},
    {"label": "3", "x": 873, "y": 990, "title": "Flow meters (R1, R2)", "text": "Rotameters that set and read the flows into the bed."},
    {"label": "4", "x": 450, "y": 772, "title": "Distributor section", "text": "Spreads the gas evenly across the bed so the particles fluidise uniformly (the detail continues on the next drawing)."},
    {"label": "5", "x": 375, "y": 420, "title": "Manometers", "text": "Pressure taps along the column, used to follow the fluidisation regime from the pressure drop."},
    {"label": "6", "x": 993, "y": 535, "title": "Vessel", "text": "Receives the gas leaving the bed (D2 × L3), with its own electrode connectors."},
    {"label": "7", "x": 450, "y": 835, "title": "Wind box", "text": "Plenum below the distributor where the gas enters from the chamber."},
    {"label": "8", "x": 440, "y": 150, "title": "Gas exit", "text": "Outlet at the top of the fluidised-bed column."},
    {"label": "A", "x": 405, "y": 262, "title": "Electrode connectors", "text": "Where the plasma power supply connects to the reactor."},
    {"label": "R3", "x": 167, "y": 640, "title": "Gas rotameter (R3)", "text": "Meters the N₂ or air from the cylinder into the column."},
    {"label": "N₂", "x": 168, "y": 68, "title": "N₂ / air cylinder", "text": "Feed gas: nitrogen or air, the raw material for fertiliser."},
    {"label": "T", "x": 1305, "y": 757, "title": "Tank and three-way valve", "text": "The liquid can be sent back or collected in the tank."},
    {"label": "⇕", "x": 610, "y": 500, "title": "Column dimensions (D1, L1, L2)", "text": "Diameter and heights sized for the fluidised bed; the whole system sits on a wheeled skid so it can be transported to farms."},
]


def render():
    # ---------------- Route explorer ----------------
    st.markdown("#### 1 · Compare the routes to fertiliser")
    st.caption("Pick a route, then a step, to see its conditions and challenges.")
    route = st.segmented_control("Route", list(ROUTES), default="Haber–Bosch today",
                                 key="nfix-route", label_visibility="collapsed") \
        or "Haber–Bosch today"
    r = ROUTES[route]
    names = list(r["steps"])
    step = st.pills("Step", names, default=names[1], key=f"nfix-step-{route}",
                    label_visibility="collapsed") or names[1]
    flow_diagram([(n, r["colour"]) for n in names], selected=step)
    st.markdown(f"**{step}** · {r['steps'][step]}")

    if route == "Haber–Bosch today":
        fig = go.Figure(go.Pie(
            labels=["Hydrogen production", "Haber–Bosch synthesis",
                    "Compression, recycle,<br>cooling, separation"],
            values=[65, 25, 10], hole=0.55, sort=False,
            marker=dict(colors=[ORANGE, GREY, "#C9C9C9"]),
            hovertemplate="%{label}: %{customdata}<extra></extra>",
            customdata=["60–70%", "20–30%", "~10%"], textinfo="label"))
        fig.update_layout(height=300, margin=dict(l=0, r=0, t=30, b=0), showlegend=False,
                          title=dict(text="Where the energy goes (midpoints of the ranges)",
                                     font=dict(size=14)))
        st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})

    st.divider()

    # ---------------- Electricity cost calculator ----------------
    st.markdown("#### 2 · What does electrified ammonia cost in electricity?")
    c1, c2 = st.columns(2)
    energy = c1.slider("Specific energy (kWh per kg NH₃)", 2.0, 15.0, 9.0, 0.5,
                       help="Electrochemical nitrogen fixation today: 8–10 kWh/kg")
    price = c2.slider("Renewable electricity price (£/kWh)", 0.02, 0.20, 0.06, 0.01,
                      help="Range on the slide: £0.04–0.08/kWh")
    cost = energy * price * 1000          # £ per tonne, electricity only
    m1, m2 = st.columns(2)
    m1.metric("Electricity cost", f"£{cost:,.0f} per tonne")
    m2.metric("Per kg of ammonia", f"£{cost / 1000:.2f}")

    fig = go.Figure()
    for name, lo, hi, col in [("Conventional ammonia", 150, 300, GREY),
                              ("Electrochemical (EAS)", 450, 760, BLUE)]:
        fig.add_trace(go.Bar(y=[name], x=[hi - lo], base=[lo], orientation="h",
                             marker_color=col, opacity=0.55, name=name,
                             hovertemplate=f"{name}: £{lo}–{hi}/t<extra></extra>"))
    fig.add_trace(go.Bar(y=["Your scenario (electricity only)"], x=[cost], orientation="h",
                         marker_color=GREEN, name="Your scenario",
                         hovertemplate="£%{x:,.0f}/t<extra></extra>"))
    fig.update_layout(height=230, margin=dict(l=0, r=10, t=10, b=30), showlegend=False,
                      xaxis_title="£ per tonne of ammonia", barmode="overlay",
                      plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
    st.caption("Plasma fixation has no cost estimate yet, so EAS (£450–760+/t) is the benchmark it has to beat.")

    st.divider()

    # ---------------- Pilot rig ----------------
    st.markdown("#### 3 · Explore the pilot rig")
    hotspot_image("pilot", "pilot_rig.png", PILOT_SPOTS, crop=(0, 0, 1450, 1205), height=600)
