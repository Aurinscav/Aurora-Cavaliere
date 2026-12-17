"""All portfolio content lives here. Edit this file to update the site."""

PROFILE = {
    "name": "Aurora Cavaliere",
    "title": "Chemical & Sustainable Process Engineer",
    "location": "London, UK",
    "work_rights": "UK Global Talent Visa · EU citizen",
    "email": "aurora.cavaliere96@gmail.com",
    "linkedin": "https://www.linkedin.com/in/eng-aurora-cavaliere",
    "tagline": (
        "I develop innovative technological solutions: designing and scaling up "
        "low-carbon processes, from kinetic models and Aspen simulations to pilot "
        "plants, HAZOPs and life cycle assessment."
    ),
    "summary": [
        "Chemical and Sustainable Engineer with ~4 years in process engineering "
        "consulting and research: computational modelling, experimental process "
        "design and catalyst optimisation.",
        "Certified Safety Manager experienced in HAZOP analyses, risk assessment "
        "and compliance with industrial safety standards.",
        "Focused on low-carbon technologies, LCA and circular economy, helping "
        "organisations set and reach their sustainability targets.",
    ],
}

HIGHLIGHTS = [
    ("£1.3M", "NOSTOS project led"),
    ("£357K", "EPSRC plasma initiative"),
    ("5", "Consulting clients"),
    ("3", "PhD students mentored"),
]

# type: "Consulting", "Research", "Industry", "Teaching", "Education"
EXPERIENCE = [
    {
        "id": "sng",
        "role": "Process Engineering Consultant",
        "org": "Scottish Natural Gas (SNG)",
        "place": "UK",
        "start": "2026-10-01", "end": None,
        "type": "Consulting",
        "bullets": [
            "Technology development for e-methane production from the pyrolysis of plastic waste",
            "Process concept based on stackable fluidised beds",
        ],
    },
    {
        "id": "cup-lca",
        "role": "LCA Expert",
        "org": "Gather & Gather",
        "place": "UK",
        "start": "2026-09-01", "end": None,
        "type": "Consulting",
        "bullets": [
            "Life cycle assessment of a returnable plastic cup for Gather & Gather",
        ],
    },
    {
        "id": "ucl-york",
        "role": "Process Engineer Consultant / Researcher",
        "org": "University College London / University of York",
        "place": "London, UK",
        "start": "2025-08-01", "end": None,
        "type": "Research",
        "bullets": [
            "Technical advisor and technology assessments for Plasma Fresh, Vertical Future, "
            "EcoNomad and Heaton Farms, within an EPSRC-funded initiative of £357K",
            "Coordinating with farmers and policymakers (NFU, FSA) on a pilot-scale "
            "plasma-fluidised bed reactor powered by renewable energy",
            "Technical reports, risk assessments and safety analyses supporting "
            "commercialisation and scale-up",
        ],
    },
    {
        "id": "rivan",
        "role": "Process Engineering Consultant",
        "org": "Rivan Industries Ltd",
        "place": "London, UK",
        "start": "2024-08-01", "end": "2025-10-31",
        "type": "Consulting",
        "bullets": [
            "Led design and scale-up of a methanation reactor producing synthetic fuel "
            "from solar energy, DAC-captured CO₂ and water (Aspen, Python)",
            "Developed and experimentally validated a kinetic model predicting reactor "
            "performance from lab to industrial scale",
            "Assisted commissioning and start-up for safe, efficient initial runs",
        ],
    },
    {
        "id": "carborefine",
        "role": "Process Engineering Consultant",
        "org": "CarboRefine",
        "place": "Untervaz, Switzerland",
        "start": "2025-05-01", "end": "2025-07-31",
        "type": "Consulting",
        "bullets": [
            "Developed the P&ID and led scale-up of a novel pyrolysis plant (Aspen)",
            "Led HAZOP analysis and safety meetings",
            "Authored recommendations for safe and efficient operation",
        ],
    },
    {
        "id": "nostos",
        "role": "Lead Research Assistant",
        "org": "UCL / Imperial College London",
        "place": "London, UK",
        "start": "2024-03-01", "end": "2025-04-30",
        "type": "Research",
        "bullets": [
            "Lead researcher on NOSTOS (£1.3M) with Sabic, Catal and Wood",
            "Designed and optimised adsorption reactors experimentally and "
            "computationally (Aspen, MATLAB)",
            "LCA and techno-economic assessments (GaBi, Excel)",
            "Supervised and mentored three PhD students",
        ],
    },
    {
        "id": "naples-ta",
        "role": "Teaching Assistant, Sustainable Engineering",
        "org": "University of Naples Federico II",
        "place": "Naples, Italy",
        "start": "2023-11-01", "end": "2023-12-31",
        "type": "Teaching",
        "bullets": ["Delivered lectures on LCA and sustainability",
                    "Supported MSc students in project design"],
    },
    {
        "id": "zero-petroleum",
        "role": "Process Engineering Consultant",
        "org": "Zero Petroleum Ltd",
        "place": "London, UK",
        "start": "2023-05-01", "end": "2023-08-31",
        "type": "Consulting",
        "bullets": [
            "Investigated iron-based catalysts for the reverse water-gas shift reaction",
            "GC-TCD, GC-FID and TGA analyses for catalyst evaluation",
        ],
    },
    {
        "id": "eni-versalis",
        "role": "Intern Engineer",
        "org": "ENI Versalis",
        "place": "Ravenna, Italy",
        "start": "2022-01-01", "end": "2022-03-31",
        "type": "Industry",
        "bullets": [
            "Optimised styrene distillation through column redesign and safety improvements",
            "CAPEX/OPEX evaluations and polymerisation control strategies",
        ],
    },
    {
        "id": "hera",
        "role": "Intern Engineer",
        "org": "Hera",
        "place": "Bologna, Italy",
        "start": "2020-10-01", "end": "2020-12-31",
        "type": "Industry",
        "bullets": ["Circular economy initiatives and process efficiency improvements",
                    "Sustainable waste management strategies"],
    },
    {
        "id": "msc",
        "role": "M.Sc. Sustainable (Chemical) Engineering · 107/110",
        "org": "University of Naples Federico II",
        "place": "Naples, Italy (Erasmus at UCL, Jan–Oct 2023)",
        "start": "2020-09-01", "end": "2024-02-29",
        "type": "Education",
        "bullets": [],
    },
]

# Featured projects: tags drive the interactive filter
PROJECTS = [
    {
        "name": "E-methane from plastic waste",
        "client": "Scottish Natural Gas (SNG)",
        "tags": ["Scale-up", "Low-carbon fuels"],
        "tools": ["Fluidised beds", "Pyrolysis"],
        "problem": "Turn plastic waste into e-methane with a new pyrolysis-based technology.",
        "work": "Developing the process concept around stackable fluidised beds.",
    },
    {
        "name": "DAC-to-fuel methanation reactor",
        "client": "Rivan Industries",
        "tags": ["Scale-up", "Modelling", "Low-carbon fuels", "Commissioning"],
        "tools": ["Aspen Plus", "Python"],
        "problem": "Turn DAC-captured CO₂, water and solar power into synthetic fuel at industrial scale.",
        "work": "Designed and scaled the methanation reactor; built a kinetic model and validated it experimentally across scales; supported commissioning and start-up.",
    },
    {
        "name": "NOSTOS adsorption reactors",
        "client": "UCL / Imperial · Sabic, Catal, Wood",
        "tags": ["Modelling", "LCA", "Techno-economics", "Leadership"],
        "tools": ["Aspen Plus", "MATLAB", "GaBi", "Excel"],
        "problem": "Design and optimise adsorption reactors within a £1.3M industry–academia project.",
        "work": "Led experimental and computational reactor design, LCA and TEA, data analysis and reporting; mentored three PhD students.",
    },
    {
        "name": "Pyrolysis plant scale-up",
        "client": "CarboRefine",
        "tags": ["Scale-up", "Safety / HAZOP", "Low-carbon fuels"],
        "tools": ["Aspen Plus"],
        "problem": "Scale a novel pyrolysis process safely and efficiently.",
        "work": "Developed the P&ID, improved operating conditions, led the HAZOP and safety meetings.",
    },
    {
        "name": "Plasma-fluidised bed pilot",
        "client": "UCL / York · EPSRC £357K",
        "tags": ["Scale-up", "Safety / HAZOP", "Stakeholders"],
        "tools": ["Risk assessment", "Technical reporting"],
        "problem": "Bring a renewable-powered plasma-fluidised bed reactor to pilot scale for agriculture.",
        "work": "Technical advice to four companies; work with NFU and FSA on design and optimisation; risk and safety analyses for commercialisation.",
    },
    {
        "name": "RWGS catalyst screening",
        "client": "Zero Petroleum",
        "tags": ["Catalysis", "Low-carbon fuels", "Lab analysis"],
        "tools": ["GC-TCD", "GC-FID", "TGA"],
        "problem": "Select iron-based catalysts for the reverse water-gas shift step in synthetic fuel production.",
        "work": "Ran catalyst evaluation and recommended catalyst selection and process optimisation.",
    },
    {
        "name": "Styrene distillation redesign",
        "client": "ENI Versalis",
        "tags": ["Safety / HAZOP", "Techno-economics"],
        "tools": ["CAPEX/OPEX"],
        "problem": "Improve a styrene distillation column's performance and safety.",
        "work": "Column redesign, safety improvements, cost evaluations and polymerisation control strategies.",
    },
]

SKILLS = {
    "Software": ["Aspen Plus", "GaBi", "MATLAB", "Python", "Easetech", "TRNSYS"],
    "Process engineering": ["Mass & energy balances", "P&ID / PFD", "Scale-up design",
                            "Kinetic modelling", "Commissioning support"],
    "Safety": ["HAZOP (lead)", "Risk assessment", "Certified Safety Manager"],
    "Sustainability": ["Life cycle assessment", "Techno-economic assessment",
                       "Carbon footprint", "CAPEX / OPEX", "Circular economy"],
    "Languages": ["Italian (native)", "English (fluent)", "Spanish (intermediate)",
                  "German (beginner)"],
}

CERTIFICATIONS = [
    ("LCA Modelling of Solid Waste Systems", "Technical University of Denmark", "May 2026"),
    ("Competitive Strategy", "Illinois Institute of Technology", "Feb 2025"),
    ("100 Days of Code: Python Pro Bootcamp", "Udemy", "Jul 2024"),
    ("Aspen Plus Process Simulation", "Udemy", "Mar 2024"),
]
