"""Interactive system-boundary explorer for the returnable cup LCA.
Everything shown comes from Aurora's system-boundary figure."""
import streamlit as st

from widgets import flow_diagram

GREEN, GREY, RED, BLUE = "#1F7A5C", "#8C8C8C", "#C0392B", "#3B6EA5"

SYSTEMS = {
    "Reusable · Marshgate": {
        "steps": [("Cup manufacturing", BLUE), ("Transport and distribution", BLUE),
                  ("Café use", GREEN), ("Washing (16 cups/cycle)", GREEN),
                  ("Transportation", GREEN), ("Incineration (when lost or retired)", RED)],
        "recycles": [(3, 2, "reused n times")],
        "inputs": (3, ["Electricity (renewable)", "Water", "Detergent"]),
        "note": "Each cup is manufactured once, then loops between café use and washing "
                "n times. Washing runs in batches of 16 cups on **renewable electricity**, "
                "water and detergent. A cup is only incinerated when it is lost or retired.",
    },
    "Reusable · Bloomsbury": {
        "steps": [("Cup manufacturing", BLUE), ("Transport and distribution", BLUE),
                  ("Café use", GREEN), ("Washing (16 cups/cycle)", GREEN),
                  ("Transportation", GREEN), ("Incineration (when lost or retired)", RED)],
        "recycles": [(3, 2, "reused n times")],
        "inputs": (3, ["Electricity", "Water", "Detergent"]),
        "note": "Same reuse loop as Marshgate, but the washing electricity is **not specified as "
                "renewable**: the electricity source is what sets the two reusable systems apart.",
    },
    "Single-use (baseline)": {
        "steps": [("Cup production", BLUE), ("Transport and distribution (China to UK)", BLUE),
                  ("Café use (once)", GREY), ("Transportation (North London)", GREY),
                  ("Incineration", RED)],
        "recycles": [],
        "inputs": None,
        "note": "A new cup for every drink: produced, shipped from China to the UK, used "
                "**once**, then transported in North London to incineration.",
    },
}


def render():
    st.markdown("#### System boundaries: reusable vs single-use")
    st.caption("Switch between the three systems compared in the study.")
    name = st.segmented_control("System", list(SYSTEMS), default=list(SYSTEMS)[0],
                                key="cup-system", label_visibility="collapsed") \
        or list(SYSTEMS)[0]
    s = SYSTEMS[name]
    flow_diagram(s["steps"], height=340 if s["inputs"] else 230,
                 recycles=s["recycles"], inputs=s["inputs"])
    st.markdown(s["note"])

    st.markdown("##### What changes between the systems")
    st.markdown(
        "| | Reusable · Marshgate | Reusable · Bloomsbury | Single-use |\n"
        "|---|---|---|---|\n"
        "| Cups made | Once, then reused *n* times | Once, then reused *n* times | One per drink |\n"
        "| Washing | 16 cups/cycle, renewable electricity | 16 cups/cycle, electricity | None |\n"
        "| Extra inputs | Water, detergent | Water, detergent | None |\n"
        "| Supply chain | Transport and distribution | Transport and distribution | China to UK |\n"
        "| End of life | Incineration when lost or retired | Incineration when lost or retired | Incineration after one use |")
    st.caption("The key question an LCA like this answers: after how many uses (n) do the "
               "washing impacts of a reusable cup become smaller than making a new cup each time?")
