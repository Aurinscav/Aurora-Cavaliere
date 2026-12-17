"""Interactive tools for the Rivan methanation page."""
import math

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from widgets import hotspot_image

GREEN, GREY = "#1F7A5C", "#8C8C8C"

# Sabatier: CO2 + 4 H2 <=> CH4 + 2 H2O  (standard values at 298 K)
DH, DS, R = -164.7e3, -172.7, 8.314


def k_eq(T):
    """Equilibrium constant (bar^-2), constant ΔH and ΔS."""
    return math.exp(-(DH - T * DS) / (R * T))


def co2_conversion(T, P, h2, co2, n2):
    """Equilibrium CO2 conversion for the Sabatier reaction alone (ideal gas)."""
    if co2 <= 0 or h2 <= 0:
        return 0.0
    lo, hi = 0.0, min(co2, h2 / 4) * (1 - 1e-12)
    K = k_eq(T)
    for _ in range(100):
        x = (lo + hi) / 2
        N = co2 + h2 + n2 - 2 * x
        q = (x / N) * (2 * x / N) ** 2 / (((co2 - x) / N) * ((h2 - 4 * x) / N) ** 4) / P ** 2
        lo, hi = (x, hi) if q < K else (lo, x)
    return lo / co2


RIG_SPOTS = [
    {"label": "N₂", "x": 148, "y": 1140, "title": "N₂ cylinder", "text": "Inert carrier and dilution gas: 2–200 NL/h."},
    {"label": "CO₂", "x": 288, "y": 1140, "title": "CO₂ cylinder", "text": "Reactant, standing in for DAC-captured CO₂: 2–100 NL/h."},
    {"label": "H₂", "x": 440, "y": 1140, "title": "H₂ cylinder", "text": "Reactant, standing in for green hydrogen: 2–100 NL/h."},
    {"label": "FC", "x": 326, "y": 632, "title": "Mass flow controllers", "text": "One flow controller per gas sets the feed composition precisely."},
    {"label": "TF", "x": 976, "y": 580, "title": "Tube furnace", "text": "Heats the reactor tube to reaction temperature."},
    {"label": "C", "x": 704, "y": 456, "title": "Controller", "text": "Drives the tube furnace."},
    {"label": "R", "x": 974, "y": 975, "title": "Fixed-bed reactor", "text": "The reactor tube inside the furnace (zoomed on the right)."},
    {"label": "Cat", "x": 1500, "y": 596, "title": "Catalyst bed", "text": "The non-commercial catalyst under test: 5 g (0–50 g possible)."},
    {"label": "Zr", "x": 1512, "y": 838, "title": "Zirconia inert beads", "text": "Inert packing above and below the catalyst: preheats the gas and holds the bed in place."},
    {"label": "TH", "x": 1574, "y": 466, "title": "Tape heater", "text": "Extra heating along the bed wall for a flat temperature profile."},
    {"label": "TI", "x": 1700, "y": 520, "title": "Thermocouples TI₁–TI₅", "text": "Five temperature readings along the bed track the hotspot of this exothermic reaction (ΔH ≈ −165 kJ/mol)."},
    {"label": "GD", "x": 744, "y": 916, "title": "Gas detector", "text": "Safety: watches for flammable-gas (H₂) leaks around the rig."},
    {"label": "AE", "x": 1240, "y": 160, "title": "Air extraction", "text": "Fume extraction over the rig; the outlet gas also vents here."},
    {"label": "PI", "x": 1148, "y": 1232, "title": "Pressure indicator + valve", "text": "Reads and sets the reactor pressure at the outlet."},
    {"label": "W", "x": 1318, "y": 1400, "title": "Liquid collection", "text": "Collects the condensed liquid from the product stream before analysis."},
    {"label": "GA", "x": 2128, "y": 1230, "title": "Gas analyser", "text": "Measures the outlet composition: CH₄, CO₂, H₂, giving conversion and selectivity."},
    {"label": "N₂", "x": 2380, "y": 1140, "title": "Secondary N₂", "text": "Dilutes the analyser line: 300–2000 NL/h."},
]


def render():
    st.markdown("#### 1 · Explore the catalyst test rig")
    hotspot_image("rig", "test_rig.png", RIG_SPOTS, height=470)

    st.divider()
    st.markdown("#### 2 · Set the rig: what could the catalyst reach?")
    st.caption("Flows are limited to the rig's real ranges. The result is the "
               "thermodynamic ceiling: the best any catalyst could do at these conditions.")
    c1, c2, c3 = st.columns(3)
    h2 = c1.slider("H₂ (NL/h)", 2, 100, 80)
    co2 = c2.slider("CO₂ (NL/h)", 2, 100, 20)
    n2 = c3.slider("N₂ (NL/h)", 2, 200, 40)
    c4, c5, c6 = st.columns(3)
    T_c = c4.slider("Temperature (°C)", 150, 700, 350, 10)
    P = c5.slider("Pressure (bar)", 1, 30, 1)
    cat = c6.slider("Catalyst (g)", 1, 50, 5)

    ratio = h2 / co2
    X = co2_conversion(T_c + 273.15, P, h2, co2, n2)
    ch4 = X * co2  # NL/h of methane (1 mol CH4 per mol CO2 converted)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("H₂ : CO₂", f"{ratio:.1f} : 1", f"{ratio - 4:+.1f} vs 4:1 stoichiometric",
              delta_color="off")
    m2.metric("Equilibrium CO₂ conversion", f"{X:.0%}")
    m3.metric("CH₄ out (max)", f"{ch4:.1f} NL/h")
    m4.metric("Space velocity", f"{(h2 + co2 + n2) / cat:.0f} NL h⁻¹ g⁻¹")
    if ratio < 4:
        st.warning("Below 4:1 there isn't enough H₂ to convert all the CO₂: hydrogen limits the reaction.")

    Ts = np.arange(150, 801, 10)
    curve = [co2_conversion(t + 273.15, P, h2, co2, n2) for t in Ts]
    curve1 = [co2_conversion(t + 273.15, 1, h2, co2, n2) for t in Ts] if P > 1 else None
    fig = go.Figure()
    if curve1:
        fig.add_trace(go.Scatter(x=Ts, y=curve1, name="at 1 bar",
                                 line=dict(color=GREY, dash="dot")))
    fig.add_trace(go.Scatter(x=Ts, y=curve, name=f"at {P} bar", line=dict(color=GREEN, width=3)))
    fig.add_trace(go.Scatter(x=[T_c], y=[X], mode="markers", name="your setting",
                             marker=dict(size=14, color=GREEN, line=dict(color="white", width=2))))
    fig.update_layout(height=330, margin=dict(l=0, r=0, t=10, b=0),
                      xaxis_title="Temperature (°C)", yaxis_title="CO₂ conversion",
                      yaxis_tickformat=".0%", yaxis_range=[0, 1.02],
                      legend=dict(orientation="h", y=1.1), plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
    st.caption("Why it matters for scale-up: the reaction is strongly exothermic, so conversion "
               "falls as the bed heats up. That is why thermal management, not just the catalyst, "
               "decides the reactor design. Model: Sabatier reaction only, ideal gas, constant ΔH and ΔS.")
