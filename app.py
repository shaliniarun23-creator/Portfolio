import streamlit as st
from pathlib import Path
import pandas as pd
import plotly.express as px

# ------------------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------------------

st.set_page_config(
    page_title="Dr. Shalini Arun Prakash | Portfolio",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------------------------
# ASSET PATHS
# ------------------------------------------------------------

BASE_DIR = Path(__file__).parent
ASSETS_DIR = BASE_DIR / "assets"
RESUME_PATH = ASSETS_DIR / "resume.pdf"
PROFILE_PHOTO_PATH = ASSETS_DIR / "profile_photo.png"

# ------------------------------------------------------------
# CUSTOM CSS
# ------------------------------------------------------------

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(circle at top left, rgba(56, 189, 248, 0.15), transparent 32%),
            radial-gradient(circle at top right, rgba(20, 184, 166, 0.12), transparent 30%),
            linear-gradient(135deg, #07111f 0%, #0b1728 45%, #101827 100%);
        color: #f8fafc;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2.5rem;
        max-width: 1280px;
    }

    h1, h2, h3, h4 {
        color: #ffffff !important;
        letter-spacing: -0.02em;
    }

    p, li, span, div {
        color: #dbe7f3;
    }

    .hero-card {
        padding: 3.2rem;
        border-radius: 30px;
        background:
            linear-gradient(135deg, rgba(15, 35, 61, 0.96), rgba(7, 17, 31, 0.96));
        border: 1px solid rgba(148, 197, 255, 0.22);
        box-shadow: 0 24px 80px rgba(0, 0, 0, 0.36);
        margin-bottom: 1.5rem;
    }

    .hero-title {
        font-size: 3.1rem;
        font-weight: 850;
        line-height: 1.06;
        color: #ffffff;
        margin-bottom: 0.75rem;
    }

    .hero-subtitle {
        font-size: 1.16rem;
        color: #9be7ff;
        font-weight: 650;
        margin-bottom: 1.25rem;
    }

    .hero-text {
        font-size: 1.03rem;
        line-height: 1.72;
        color: #dbe7f3;
        max-width: 980px;
    }

    .hero-image {
        width: 100%;
        height: 340px;
        object-fit: cover;
        border-radius: 30px;
        border: 1px solid rgba(255,255,255,0.13);
        box-shadow: 0 22px 60px rgba(0,0,0,0.34);
        margin-bottom: 2rem;
        opacity: 0.92;
    }

    .badge {
        display: inline-block;
        padding: 0.44rem 0.78rem;
        margin: 0.22rem 0.25rem 0.22rem 0;
        border-radius: 999px;
        background: rgba(56, 189, 248, 0.12);
        color: #c8f2ff;
        border: 1px solid rgba(56, 189, 248, 0.28);
        font-size: 0.82rem;
        font-weight: 650;
    }

    .badge-gold {
        background: rgba(245, 158, 11, 0.13);
        color: #ffe2a7;
        border: 1px solid rgba(245, 158, 11, 0.30);
    }

    .badge-green {
        background: rgba(16, 185, 129, 0.13);
        color: #afffe0;
        border: 1px solid rgba(16, 185, 129, 0.28);
    }

    .metric-card {
        background: rgba(255, 255, 255, 0.065);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 22px;
        padding: 1.25rem;
        min-height: 138px;
        box-shadow: 0 14px 42px rgba(0, 0, 0, 0.22);
        margin-bottom: 1rem;
    }

    .metric-value {
        font-size: 2rem;
        font-weight: 850;
        color: #ffffff;
        margin-bottom: 0.38rem;
    }

    .metric-label {
        font-size: 0.9rem;
        color: #bfd0e4;
        line-height: 1.38;
    }

    .section-title {
        font-size: 2.05rem;
        font-weight: 850;
        color: #ffffff;
        margin-top: 2.65rem;
        margin-bottom: 0.55rem;
    }

    .section-caption {
        color: #afbed0;
        font-size: 1rem;
        margin-bottom: 1.35rem;
        line-height: 1.55;
    }

    .project-card {
        background: linear-gradient(180deg, rgba(255,255,255,0.078), rgba(255,255,255,0.038));
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 26px;
        padding: 1.35rem;
        margin-bottom: 1rem;
        box-shadow: 0 16px 48px rgba(0, 0, 0, 0.25);
    }

    .project-img {
        width:100%;
        height:225px;
        object-fit:cover;
        border-radius:20px;
        margin-bottom:1rem;
        border:1px solid rgba(255,255,255,0.12);
        opacity: 0.94;
    }

    .project-title {
        font-size: 1.35rem;
        font-weight: 850;
        color: #ffffff;
        margin-bottom: 0.45rem;
    }

    .project-meta {
        font-size: 0.9rem;
        color: #9be7ff;
        font-weight: 650;
        margin-bottom: 0.8rem;
    }

    .project-summary {
        font-size: 0.96rem;
        color: #dbe7f3;
        line-height: 1.6;
        margin-bottom: 0.8rem;
    }

    .timeline-card {
        border-left: 3px solid #38bdf8;
        background: rgba(255,255,255,0.06);
        padding: 1rem 1.2rem;
        border-radius: 0 18px 18px 0;
        margin-bottom: 1rem;
        box-shadow: 0 12px 34px rgba(0,0,0,0.18);
    }

    .timeline-title {
        font-size: 1.1rem;
        font-weight: 850;
        color: #ffffff;
    }

    .timeline-meta {
        color: #9be7ff;
        font-size: 0.9rem;
        margin-bottom: 0.5rem;
        font-weight: 600;
    }

    .warning-box {
        background: rgba(245, 158, 11, 0.11);
        border: 1px solid rgba(245, 158, 11, 0.35);
        padding: 1rem 1.2rem;
        border-radius: 18px;
        color: #ffe4ad;
        margin-bottom: 1rem;
    }

    .focus-card {
        background: rgba(255,255,255,0.062);
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 24px;
        padding: 1.3rem;
        min-height: 178px;
        box-shadow: 0 16px 42px rgba(0,0,0,0.22);
        margin-bottom: 1rem;
    }

    .focus-title {
        font-size: 1.25rem;
        font-weight: 850;
        color: #ffffff;
        margin-bottom: 0.6rem;
    }

    .focus-text {
        color: #dbe7f3;
        line-height: 1.6;
        font-size: 0.95rem;
    }

    .stSelectbox label, .stMultiSelect label, .stRadio label {
        color: #ffffff !important;
        font-weight: 700;
    }

    div[data-testid="stExpander"] {
        background: rgba(255,255,255,0.055);
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 18px;
        overflow: hidden;
        margin-bottom: 1rem;
    }

    div[data-testid="stExpander"] summary {
        color: #ffffff !important;
        font-weight: 850;
    }

    .stDownloadButton button {
        background: linear-gradient(90deg, #38bdf8, #14b8a6);
        color: #03111f;
        border-radius: 999px;
        border: none;
        padding: 0.72rem 1.2rem;
        font-weight: 850;
    }

    .stButton button {
        background: rgba(255,255,255,0.08);
        color: #ffffff;
        border: 1px solid rgba(255,255,255,0.2);
        border-radius: 999px;
        padding: 0.6rem 1rem;
        font-weight: 700;
    }

    hr {
        border: none;
        height: 1px;
        background: rgba(255,255,255,0.12);
        margin: 2rem 0;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ------------------------------------------------------------
# DATA
# ------------------------------------------------------------

metrics = [
    ("5+", "Years across healthcare, EdTech, startup operations and strategy projects"),
    ("2,000+", "Live learning sessions delivered in a high-volume EdTech environment"),
    ("150+", "Monthly conversions contributed through engagement and performance insights"),
    ("3×", "Revenue growth achieved through Turfo operations and commercialization"),
    ("100+", "Primary research responses used in healthcare growth strategy work"),
    ("10+", "Expert / stakeholder interviews across digital health transformation research"),
    ("$10B+", "Oncology market context assessed in GSK U.S. market entry project"),
    ("$3.5M", "Commercial proposal structured for SAP S/4HANA transformation"),
]

projects = [
    {
        "title": "Smart Hospitals – Digital Transformation Strategy",
        "category": "Healthcare & Digital Health",
        "location": "Singapore",
        "context": "SingHealth-focused academic consulting project",
        "image": "https://images.unsplash.com/photo-1576091160550-2173dba999ef?auto=format&fit=crop&w=1200&q=80",
        "summary": "Designed a healthcare digital transformation roadmap focused on interoperability, workflow standardisation, KPI governance, digital adoption and patient journey improvement.",
        "problem": "Hospitals often face fragmented workflows, uneven digital adoption, interoperability gaps and weak KPI visibility across patient-facing and back-office processes.",
        "role": "Conducted research, synthesised expert and patient inputs, assessed workflow adoption gaps and structured the SMART-DX transformation framework.",
        "approach": [
            "Mapped patient journey and hospital workflow pain points.",
            "Reviewed digital maturity benchmarks and transformation barriers.",
            "Synthesised expert interviews, patient inputs and healthcare evidence.",
            "Developed a SMART-DX framework and 3-year transformation roadmap."
        ],
        "frameworks": ["SMART-DX", "TOWS", "Scenario Analysis", "KPI Governance", "Stakeholder Mapping"],
        "tools": ["Excel", "PowerPoint", "Research synthesis", "Interview analysis"],
        "outputs": [
            "SMART-DX digital transformation framework.",
            "3-year roadmap for standardisation, integration and automation.",
            "KPI-led governance recommendations.",
            "Patient journey and workflow improvement priorities."
        ],
        "impact": "Shows capability in healthcare strategy, operating model thinking, transformation planning and evidence-based recommendations.",
        "visual": "SMART-DX framework, hospital patient journey map, 3-year transformation roadmap, KPI dashboard mockup."
    },
    {
        "title": "GSK – U.S. Oncology Market Entry & Commercial Strategy",
        "category": "Life Sciences & Pharma Strategy",
        "location": "Dubai",
        "context": "Global strategy project",
        "image": "https://images.unsplash.com/photo-1582719471384-894fbb16e074?auto=format&fit=crop&w=1200&q=80",
        "summary": "Analysed U.S. oncology market opportunity, competitive landscape, commercial positioning and investment logic for a new prostate cancer drug context.",
        "problem": "Pharma market entry requires clarity on market attractiveness, competitive differentiation, pricing logic, stakeholder access and investment feasibility.",
        "role": "Worked on market intelligence, competitive benchmarking, financial modelling and commercial strategy framing.",
        "approach": [
            "Assessed oncology market size and growth context.",
            "Benchmarked competitor positioning and portfolio overlaps.",
            "Structured stakeholder ecosystem across HCPs, payers and institutions.",
            "Built scenario-led financial and launch logic."
        ],
        "frameworks": ["Market Entry Strategy", "Competitor Benchmarking", "Scenario Analysis", "Commercial Strategy"],
        "tools": ["Excel", "PowerPoint", "Secondary research", "Financial modelling"],
        "outputs": [
            "U.S. oncology market assessment.",
            "Competitive benchmarking and whitespace logic.",
            "5-year financial model.",
            "Pricing and investment recommendation logic."
        ],
        "impact": "Demonstrates life sciences strategy, pharma commercial analysis, evidence synthesis and executive communication.",
        "visual": "Market entry funnel, oncology competitor map, 5-year financial model snapshot, stakeholder access map."
    },
    {
        "title": "FinWise – AI-Powered Financial Literacy Platform",
        "category": "AI, Product & Digital Innovation",
        "location": "UAE",
        "context": "AI-enabled B2B2C education/product strategy",
        "image": "https://images.unsplash.com/photo-1554224155-6726b3ff858f?auto=format&fit=crop&w=1200&q=80",
        "summary": "Designed a scalable AI-enabled financial literacy model for students, parents, schools and CSR partners with structured learning journeys and implementation logic.",
        "problem": "Financial literacy gaps among school-aged learners are driven by curriculum gaps, behavioural gaps, parental engagement gaps and system constraints.",
        "role": "Structured the product concept, stakeholder model, MVP logic, journey maps, service blueprint and scale roadmap.",
        "approach": [
            "Defined target stakeholders: students, parents, schools and sponsors.",
            "Mapped learning journeys and behavioural reinforcement logic.",
            "Structured B2B2C operating model and partner-led rollout.",
            "Developed TOWS, service blueprint and governance logic."
        ],
        "frameworks": ["TOWS", "Service Blueprint", "Customer Journey", "B2B2C Model", "MVP Design"],
        "tools": ["PowerPoint", "AI tools", "Business model design", "Journey mapping"],
        "outputs": [
            "AI-enabled MVP structure.",
            "Student-parent-school journey map.",
            "Service blueprint.",
            "3-year scale roadmap."
        ],
        "impact": "Shows product strategy, AI-enabled service design, stakeholder thinking and scalable business model development.",
        "visual": "Stakeholder ecosystem map, learning journey, service blueprint, scale roadmap."
    },
    {
        "title": "Royal Dutch Clinic – Growth Strategy & Operating Model Analysis",
        "category": "Healthcare Strategy & Operations",
        "location": "UAE",
        "context": "Healthcare growth and operating model project",
        "image": "https://images.unsplash.com/photo-1586773860418-d37222d8fce3?auto=format&fit=crop&w=1200&q=80",
        "summary": "Assessed growth potential, patient journey, referral pathways, pricing sensitivity and operational bottlenecks for a premium healthcare services context.",
        "problem": "Healthcare service growth can be constrained by unclear patient acquisition pathways, pricing friction, operational bottlenecks and inconsistent service conversion.",
        "role": "Supported market and operational analysis using primary research, benchmarking and patient journey assessment.",
        "approach": [
            "Analysed patient journey and inquiry-to-appointment funnel.",
            "Reviewed referral pathways and competitive healthcare landscape.",
            "Used 100+ primary research responses for demand and pricing insights.",
            "Recommended service, pricing and operating model improvements."
        ],
        "frameworks": ["Patient Journey Mapping", "Operating Model", "Growth Strategy", "Customer Insight"],
        "tools": ["Excel", "Survey analysis", "PowerPoint", "Benchmarking"],
        "outputs": [
            "Growth strategy recommendations.",
            "Patient funnel and service workflow insights.",
            "Pricing and demand observations.",
            "Operating model improvement priorities."
        ],
        "impact": "Demonstrates healthcare commercial strategy, customer research and operational problem solving.",
        "visual": "Patient funnel map, service workflow chart, pricing sensitivity view, growth opportunity matrix."
    },
    {
        "title": "LM Instruments – SAP S/4HANA Transformation Strategy",
        "category": "Transformation & Enterprise Systems",
        "location": "Dubai",
        "context": "SAP transformation RFP and commercial model",
        "image": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=1200&q=80",
        "summary": "Structured AS-IS / TO-BE workflows, SAP-aligned operating blueprints, data migration logic and commercial proposal for enterprise transformation.",
        "problem": "Enterprise transformation requires clear process design, data readiness, governance, cost logic and implementation sequencing across functions.",
        "role": "Mapped business requirements, process dependencies, data entities and commercial proposal logic.",
        "approach": [
            "Structured AS-IS and TO-BE workflows across enterprise functions.",
            "Translated business inputs into SAP-aligned process blueprints.",
            "Defined data migration and validation logic across critical entities.",
            "Built commercial model with cost, margin and governance assumptions."
        ],
        "frameworks": ["AS-IS / TO-BE", "RFP Response", "Operating Blueprint", "Governance Model"],
        "tools": ["Excel", "PowerPoint", "Process mapping", "Cost modelling"],
        "outputs": [
            "5+ enterprise workflow maps.",
            "SAP-aligned operating blueprint.",
            "Data validation logic across 6+ entities.",
            "$3.5M commercial proposal with margin logic."
        ],
        "impact": "Shows transformation consulting, process mapping, delivery governance and commercial modelling capability.",
        "visual": "AS-IS / TO-BE process map, functional workflow grid, governance model, commercial logic card."
    },
    {
        "title": "DP World – Digital Trade & Supply Chain Transformation",
        "category": "Supply Chain & Emerging Technology",
        "location": "Dubai",
        "context": "Emerging technology strategy project",
        "image": "https://images.unsplash.com/photo-1494412574643-ff11b0a5c1c3?auto=format&fit=crop&w=1200&q=80",
        "summary": "Assessed how AI, blockchain, AR/VR and drones can improve trade visibility, logistics efficiency, documentation speed and operational resilience.",
        "problem": "Trade and logistics ecosystems face inefficiencies across documentation, customs, visibility, yard planning and asset monitoring.",
        "role": "Conducted use-case analysis, operating model assessment and technology-to-business-impact mapping.",
        "approach": [
            "Assessed emerging technology use cases across trade operations.",
            "Mapped impact across customs, cargo visibility, workforce enablement and asset monitoring.",
            "Linked automation and digital workflows to operational throughput and documentation improvements.",
            "Structured recommendations around efficiency, trust and resilience."
        ],
        "frameworks": ["Emerging Tech Strategy", "Use-Case Prioritisation", "Operating Model", "Digital Trade Ecosystem"],
        "tools": ["PowerPoint", "Research synthesis", "Benchmarking", "Process analysis"],
        "outputs": [
            "Emerging technology use-case map.",
            "Digital trade ecosystem assessment.",
            "Operational improvement logic.",
            "Strategic recommendation deck."
        ],
        "impact": "Demonstrates supply chain transformation, emerging technology strategy and operational efficiency analysis.",
        "visual": "Digital trade ecosystem map, technology use-case grid, documentation cycle improvement visual."
    },
    {
        "title": "Turfo – Startup Operations & Revenue Growth",
        "category": "Startup, Operations & Revenue",
        "location": "India",
        "context": "Co-founder and operations lead experience | Jan 2024 – Jan 2025",
        "image": "https://images.unsplash.com/photo-1518600506278-4e8ef466b810?auto=format&fit=crop&w=1200&q=80",
        "summary": "Built and operated a multi-sport play area business, driving revenue growth, partnerships, operations, pricing and utilization tracking.",
        "problem": "Early-stage businesses require disciplined execution across customer acquisition, pricing, scheduling, vendor management and daily operations.",
        "role": "Co-founded the venture and handled operations, revenue tracking, partnerships, vendors and customer engagement from Jan 2024 to Jan 2025.",
        "approach": [
            "Built Excel trackers for bookings, utilization and revenue.",
            "Optimised pricing and slot utilisation.",
            "Managed vendors, partners and weekly engagements.",
            "Coordinated execution across operations and customer touchpoints."
        ],
        "frameworks": ["Revenue Operations", "Utilization Tracking", "Pricing Optimisation", "Stakeholder Management"],
        "tools": ["Excel", "Google Sheets", "Operations tracking", "Customer coordination"],
        "outputs": [
            "3× revenue growth in 8 months.",
            "35+ weekly engagements.",
            "5+ partnerships.",
            "Structured booking and utilisation trackers."
        ],
        "impact": "Shows ownership, execution discipline, commercial thinking and operational problem solving.",
        "visual": "Revenue growth chart, weekly engagement tracker, operations dashboard mockup."
    },
    {
        "title": "BYJU’S – Academic Delivery, Engagement & Conversion Support",
        "category": "EdTech, Communication & Performance",
        "location": "India",
        "context": "Academic Specialist – Biology",
        "image": "https://images.unsplash.com/photo-1509062522246-3755977927d7?auto=format&fit=crop&w=1200&q=80",
        "summary": "Delivered high-volume live learning sessions, supported learner engagement and contributed to performance-driven conversion outcomes.",
        "problem": "Large-scale EdTech delivery requires consistency, communication quality, learner engagement and data-backed performance improvement.",
        "role": "Delivered live academic sessions, analysed learner performance and supported engagement-led conversion outcomes.",
        "approach": [
            "Delivered structured live sessions at scale.",
            "Translated complex biology concepts into clear explanations.",
            "Used performance insights to improve learner engagement.",
            "Worked in a target-oriented, high-volume delivery environment."
        ],
        "frameworks": ["Learning Delivery", "Performance Tracking", "Learner Engagement", "Conversion Support"],
        "tools": ["Learning platforms", "Excel", "Communication frameworks", "Performance dashboards"],
        "outputs": [
            "2,000+ live sessions delivered.",
            "150+ monthly conversions contributed.",
            "Top 20% month-on-month performance.",
            "Awards for TAT and heavy lifting."
        ],
        "impact": "Shows structured communication, performance discipline, stakeholder management and service delivery at scale.",
        "visual": "Delivery volume card, conversion contribution card, learning engagement flow."
    },
    {
        "title": "AI Adoption Research – TPB with Trust Mediation",
        "category": "Research, Analytics & AI Adoption",
        "location": "Academic research",
        "context": "Research Methods / SmartPLS project",
        "image": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1200&q=80",
        "summary": "Developed and analysed an AI adoption research model using the Theory of Planned Behavior with trust as a mediating variable.",
        "problem": "AI adoption is influenced by behavioural, trust, risk, self-efficacy and social expectation factors, requiring structured research modelling.",
        "role": "Designed the research model, reviewed literature, generated/analysed data and interpreted SmartPLS outputs.",
        "approach": [
            "Applied Theory of Planned Behavior constructs.",
            "Integrated trust as a mediating variable.",
            "Reviewed ABDC-rated literature.",
            "Analysed measurement and structural model outputs."
        ],
        "frameworks": ["Theory of Planned Behavior", "PLS-SEM", "Trust Mediation", "Research Design"],
        "tools": ["SmartPLS", "Excel", "Literature review", "Statistical interpretation"],
        "outputs": [
            "Research framework.",
            "Measurement model interpretation.",
            "Structural model interpretation.",
            "Academic reflective report."
        ],
        "impact": "Shows research design, statistical reasoning, AI adoption knowledge and evidence-based analysis.",
        "visual": "Research model diagram, path model, construct map."
    },
]

experience = [
    {
        "title": "Co-Founder & Operations Lead – Turfo",
        "period": "Jan 2024 – Jan 2025 | India",
        "details": "Managed operations, pricing, partnerships, vendors, utilization tracking and revenue growth for a multi-sport play area. Achieved 3× revenue growth in 8 months and managed 35+ weekly engagements."
    },
    {
        "title": "Academic Specialist – Biology – BYJU’S",
        "period": "Nov 2021 – Apr 2024 | India",
        "details": "Delivered 2,000+ live sessions, supported learner engagement and contributed to 150+ monthly conversions through performance insights in a high-volume EdTech environment."
    },
    {
        "title": "Associate Dentist – Happy Smile Dental Clinic",
        "period": "Oct 2019 – Oct 2021 | Chennai, India",
        "details": "Delivered patient care, managed documentation, explained treatment plans and coordinated clinical workflows with staff and external labs."
    },
    {
        "title": "Global MBA – SP Jain School of Global Management",
        "period": "Feb 2025 – Feb 2026 | Singapore · Dubai · India",
        "details": "Completed global business projects across Singapore, Dubai and India, covering healthcare transformation, pharma strategy, SAP transformation, fintech, AI product strategy and operations."
    },
]

skills = {
    "Healthcare & Life Sciences": [
        "Digital health transformation",
        "Patient journey mapping",
        "Clinical workflow understanding",
        "HCP communication",
        "Healthcare market research",
        "Medical / scientific communication"
    ],
    "Strategy & Consulting": [
        "Market entry strategy",
        "Operating model design",
        "TOWS and SWOT",
        "Scenario analysis",
        "Stakeholder mapping",
        "Executive presentation"
    ],
    "Operations & Execution": [
        "KPI tracking",
        "Vendor coordination",
        "Process improvement",
        "Workflow management",
        "Documentation governance",
        "Service delivery"
    ],
    "Analytics & Tools": [
        "Excel",
        "Power BI",
        "Tableau",
        "SmartPLS",
        "Python",
        "Streamlit"
    ],
    "AI & Product": [
        "AI-enabled MVP design",
        "User journey mapping",
        "Business rules",
        "Service blueprinting",
        "Prompt structuring",
        "Product strategy"
    ],
}

volunteer_experience = [
    {
        "title": "Volunteer – Industry Connect Event",
        "year": "2025",
        "organization": "SP Jain School of Global Management | Dubai, UAE",
        "image": "https://images.unsplash.com/photo-1515187029135-18ee286d815b?auto=format&fit=crop&w=1200&q=80",
        "summary": "Assisted in organizing the session “Coping with Agility and Strategic Decision Making,” connecting students with industry leaders.",
        "skills": ["Industry engagement", "Event coordination", "Stakeholder communication", "Student-industry interface"]
    },
    {
        "title": "Volunteer – Business Conclave: Industry Readiness",
        "year": "2025",
        "organization": "SP Jain School of Global Management | Dubai, UAE",
        "image": "https://images.unsplash.com/photo-1556761175-b413da4baf72?auto=format&fit=crop&w=1200&q=80",
        "summary": "Supported logistics and coordination for a leadership-focused industry readiness conclave themed “Spotlight on Tomorrow’s Leaders.”",
        "skills": ["Logistics coordination", "Leadership event support", "Execution discipline", "Participant management"]
    },
    {
        "title": "Volunteer – OMFS Awareness Marathon",
        "year": "2018",
        "organization": "Oral & Maxillofacial Surgery Awareness Initiative | Chennai, India",
        "image": "https://images.unsplash.com/photo-1530137073520-9c0a8eaa5959?auto=format&fit=crop&w=1200&q=80",
        "summary": "Contributed to oral and maxillofacial health awareness through a large-scale public event supported by multi-institution volunteers.",
        "skills": ["Public health outreach", "Large-scale event support", "Participant guidance", "Healthcare awareness"]
    },
    {
        "title": "Volunteer – Anti-Tobacco Awareness Human Chain",
        "year": "2019",
        "organization": "Cancer Institute, Adyar / Chennai, India",
        "image": "https://images.unsplash.com/photo-1488521787991-ed7bbaae773c?auto=format&fit=crop&w=1200&q=80",
        "summary": "Participated in a public health initiative promoting anti-tobacco awareness and preventive health education.",
        "skills": ["Preventive health awareness", "Community engagement", "Public health communication", "Social impact"]
    },
    {
        "title": "Community Service Leadership",
        "year": "School Leadership",
        "organization": "St. John’s Matriculation Higher Secondary School | Chennai, India",
        "image": "https://images.unsplash.com/photo-1523580846011-d3a5bc25702b?auto=format&fit=crop&w=1200&q=80",
        "summary": "Led community service initiatives and coordinated student participation in social outreach programs.",
        "skills": ["Community service", "Student coordination", "Social outreach", "Leadership"]
    },
]

# ------------------------------------------------------------
# HELPER FUNCTIONS
# ------------------------------------------------------------

def render_badges(items, style="badge"):
    html = ""
    for item in items:
        html += f'<span class="{style}">{item}</span>'
    st.markdown(html, unsafe_allow_html=True)


def render_metric_card(value, label):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_project_card(project):
    image_url = project.get("image", "")

    st.markdown(
        f"""
        <div class="project-card">
            <img src="{image_url}" class="project-img">
            <div class="project-title">{project["title"]}</div>
            <div class="project-meta">{project["category"]} · {project["location"]}</div>
            <div class="project-summary">{project["summary"]}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    render_badges(project["frameworks"][:5])

    with st.expander("Open detailed case study"):
        c1, c2 = st.columns([1, 1])

        with c1:
            st.markdown("#### Context")
            st.write(project["context"])

            st.markdown("#### Problem")
            st.write(project["problem"])

            st.markdown("#### My Role")
            st.write(project["role"])

            st.markdown("#### Approach")
            for item in project["approach"]:
                st.write(f"• {item}")

        with c2:
            st.markdown("#### Key Outputs")
            for item in project["outputs"]:
                st.write(f"• {item}")

            st.markdown("#### Tools")
            render_badges(project["tools"], "badge-green")

            st.markdown("#### Business / Career Relevance")
            st.write(project["impact"])

        st.markdown("#### Suggested Portfolio Visuals")
        st.info(project["visual"])


def render_volunteer_card(item):
    st.markdown(
        f"""
        <div class="project-card">
            <img src="{item["image"]}" class="project-img">
            <div class="project-title">{item["title"]}</div>
            <div class="project-meta">{item["year"]} · {item["organization"]}</div>
            <div class="project-summary">{item["summary"]}</div>
        </div>
        """,
        unsafe_allow_html=True
    )
    render_badges(item["skills"], "badge-green")


def make_project_category_chart():
    df = pd.DataFrame(projects)
    category_counts = df["category"].value_counts().reset_index()
    category_counts.columns = ["Category", "Count"]

    fig = px.bar(
        category_counts,
        x="Category",
        y="Count",
        text="Count",
        title="Portfolio Coverage by Capability Area"
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#dbe7f3",
        title_font_color="#ffffff",
        xaxis_tickangle=-30,
        height=430,
        margin=dict(l=20, r=20, t=60, b=90)
    )

    fig.update_traces(textposition="outside")
    return fig


def make_career_journey_chart():
    stages = pd.DataFrame({
        "Stage": [
            "Clinical Healthcare",
            "EdTech Delivery",
            "Startup Operations",
            "Global MBA",
            "Strategy / Digital Health"
        ],
        "Order": [1, 2, 3, 4, 5],
        "Y": [1, 1, 1, 1, 1],
        "Focus": [
            "Patient care and clinical workflows",
            "Communication and performance delivery",
            "Revenue, operations and execution",
            "Business strategy and global exposure",
            "Healthcare, consulting and transformation"
        ]
    })

    fig = px.line(
        stages,
        x="Order",
        y="Y",
        text="Stage",
        hover_name="Stage",
        hover_data={
            "Focus": True,
            "Order": False,
            "Y": False
        },
        markers=True,
        title="Career Journey Narrative"
    )

    fig.update_traces(
        textposition="top center",
        marker_size=14,
        line_width=4
    )

    fig.update_yaxes(visible=False)
    fig.update_xaxes(visible=False)

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#dbe7f3",
        title_font_color="#ffffff",
        showlegend=False,
        height=350,
        margin=dict(l=20, r=20, t=70, b=20)
    )

    return fig


# ------------------------------------------------------------
# SIDEBAR
# ------------------------------------------------------------

with st.sidebar:
    st.markdown("## Portfolio Navigation")
    page = st.radio(
        "Go to",
        [
            "Home",
            "Projects",
            "Experience",
            "Skills",
            "Achievements",
            "Volunteer Work",
            "Evidence Vault",
            "Contact"
        ]
    )

    st.markdown("---")
    st.markdown("### Profile")
    st.write("Dr. Shalini Arun Prakash")
    st.write("BDS + Global MBA")
    st.write("Healthcare Strategy · Digital Health · Operations")

    st.markdown("---")
    st.markdown("### Quick Filters")
    selected_categories = st.multiselect(
        "Project categories",
        sorted(list(set([p["category"] for p in projects]))),
        default=[]
    )

# ------------------------------------------------------------
# HOME PAGE
# ------------------------------------------------------------

if page == "Home":
    st.markdown(
        """
        <div class="hero-card">
            <div class="hero-title">Dr. Shalini Arun Prakash</div>
            <div class="hero-subtitle">Healthcare Strategy · Digital Health · Life Sciences · Operations · AI-Enabled Business Projects</div>
            <div class="hero-text">
                BDS + Global MBA professional with experience across clinical healthcare, EdTech, startup operations,
                healthcare transformation, life sciences strategy, enterprise transformation and AI-enabled product design.
                This portfolio brings together selected achievements, consulting-style projects, research work, execution experience
                and evidence of business impact.
            </div>
            <br>
            <span class="badge">BDS</span>
            <span class="badge">Global MBA</span>
            <span class="badge">Healthcare Strategy</span>
            <span class="badge">Digital Transformation</span>
            <span class="badge badge-gold">Startup Operations</span>
            <span class="badge badge-green">AI + Analytics</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <img class="hero-image"
        src="https://images.unsplash.com/photo-1551836022-d5d88e9218df?auto=format&fit=crop&w=1600&q=80">
        """,
        unsafe_allow_html=True
    )

    cols = st.columns(4)
    for i, (value, label) in enumerate(metrics[:4]):
        with cols[i]:
            render_metric_card(value, label)

    cols = st.columns(4)
    for i, (value, label) in enumerate(metrics[4:]):
        with cols[i]:
            render_metric_card(value, label)

    st.markdown('<div class="section-title">Career Journey</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">A structured view of the transition from clinical practice to strategy, operations and digital health.</div>',
        unsafe_allow_html=True
    )
    st.plotly_chart(make_career_journey_chart(), use_container_width=True)

    st.markdown('<div class="section-title">Featured Portfolio Areas</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">The portfolio is organised around proof of capability, not just job titles.</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            """
            <div class="focus-card">
                <div class="focus-title">Healthcare & Digital Health</div>
                <div class="focus-text">
                Smart Hospitals, Royal Dutch Clinic, clinical workflows, patient journey, interoperability and KPI governance.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with c2:
        st.markdown(
            """
            <div class="focus-card">
                <div class="focus-title">Life Sciences & Strategy</div>
                <div class="focus-text">
                GSK oncology market entry, commercial strategy, competitor benchmarking, stakeholder ecosystem and financial modelling.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with c3:
        st.markdown(
            """
            <div class="focus-card">
                <div class="focus-title">Transformation, AI & Operations</div>
                <div class="focus-text">
                SAP S/4HANA, DP World digital trade, FinWise AI MVP, Turfo operations and data-backed execution.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown('<div class="section-title">Portfolio Coverage</div>', unsafe_allow_html=True)
    st.plotly_chart(make_project_category_chart(), use_container_width=True)

# ------------------------------------------------------------
# PROJECTS PAGE
# ------------------------------------------------------------

elif page == "Projects":
    st.markdown('<div class="section-title">Project Library</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Detailed case studies covering healthcare, pharma, transformation, AI, product, operations and analytics.</div>',
        unsafe_allow_html=True
    )

    filtered_projects = projects
    if selected_categories:
        filtered_projects = [p for p in projects if p["category"] in selected_categories]

    search_term = st.text_input("Search projects by keyword", placeholder="Example: healthcare, SAP, AI, oncology, operations")

    if search_term:
        search_lower = search_term.lower()
        filtered_projects = [
            p for p in filtered_projects
            if search_lower in p["title"].lower()
            or search_lower in p["summary"].lower()
            or search_lower in p["category"].lower()
            or search_lower in p["context"].lower()
            or search_lower in " ".join(p["frameworks"]).lower()
            or search_lower in " ".join(p["tools"]).lower()
        ]

    st.write(f"Showing {len(filtered_projects)} project(s).")

    for project in filtered_projects:
        render_project_card(project)
        st.markdown("<br>", unsafe_allow_html=True)

# ------------------------------------------------------------
# EXPERIENCE PAGE
# ------------------------------------------------------------

elif page == "Experience":
    st.markdown('<div class="section-title">Experience Timeline</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Professional and academic experience mapped into a coherent career story.</div>',
        unsafe_allow_html=True
    )

    for item in experience:
        st.markdown(
            f"""
            <div class="timeline-card">
                <div class="timeline-title">{item["title"]}</div>
                <div class="timeline-meta">{item["period"]}</div>
                <div>{item["details"]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown('<div class="section-title">Experience Themes</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("### What this proves")
        st.write("• Ability to operate in performance-driven environments.")
        st.write("• Experience across clinical, education, startup and consulting contexts.")
        st.write("• Strong execution and stakeholder coordination.")
        st.write("• Ability to translate complex information into structured communication.")

    with c2:
        st.markdown("### How it connects to professional focus")
        st.write("• Healthcare strategy and digital transformation.")
        st.write("• Medical affairs / scientific communication adjacent work.")
        st.write("• Founder’s office and operations execution.")
        st.write("• Consulting, analyst and project management capability.")

# ------------------------------------------------------------
# SKILLS PAGE
# ------------------------------------------------------------

elif page == "Skills":
    st.markdown('<div class="section-title">Skills & Capability Map</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Skills are grouped by capability area to make the portfolio easy to scan.</div>',
        unsafe_allow_html=True
    )

    for category, items in skills.items():
        st.markdown(f"### {category}")
        render_badges(items)
        st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="section-title">Capability-to-Project Mapping</div>', unsafe_allow_html=True)

    mapping_data = []
    for p in projects:
        mapping_data.append({
            "Project": p["title"],
            "Category": p["category"],
            "Frameworks": ", ".join(p["frameworks"]),
            "Tools": ", ".join(p["tools"])
        })

    st.dataframe(pd.DataFrame(mapping_data), use_container_width=True, hide_index=True)

# ------------------------------------------------------------
# ACHIEVEMENTS PAGE
# ------------------------------------------------------------

elif page == "Achievements":
    st.markdown('<div class="section-title">Achievements & Proof Points</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Quantified achievements across professional, academic, research and execution contexts.</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Quantified Professional Highlights")

    achievement_cols = st.columns(3)
    achievement_items = [
        ("3×", "Revenue growth at Turfo in 8 months"),
        ("35+", "Weekly engagements managed through Turfo"),
        ("2,000+", "Live sessions delivered at BYJU’S"),
        ("150+", "Monthly conversions contributed through performance insights"),
        ("Top 20%", "Consistent month-on-month performance at BYJU’S"),
        ("100+", "Primary research responses for healthcare strategy work"),
        ("10+", "Expert / stakeholder interviews for smart hospital research"),
        ("$3.5M", "SAP transformation commercial proposal"),
        ("40%", "Commercial margin logic structured in LM Instruments project"),
    ]

    for idx, (value, label) in enumerate(achievement_items):
        with achievement_cols[idx % 3]:
            render_metric_card(value, label)

# ------------------------------------------------------------
# VOLUNTEER WORK PAGE
# ------------------------------------------------------------

elif page == "Volunteer Work":
    st.markdown('<div class="section-title">Volunteer Experience & Community Engagement</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Public health, student leadership, industry engagement and community outreach experience.</div>',
        unsafe_allow_html=True
    )

    vcols = st.columns(2)

    for idx, item in enumerate(volunteer_experience):
        with vcols[idx % 2]:
            render_volunteer_card(item)
            st.markdown("<br>", unsafe_allow_html=True)

# ------------------------------------------------------------
# EVIDENCE VAULT PAGE
# ------------------------------------------------------------

elif page == "Evidence Vault":
    st.markdown('<div class="section-title">Evidence Vault</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Public-safe proof of work. Sensitive project details should be sanitised before publishing.</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="warning-box">
        Important: Do not upload confidential full reports, client-sensitive slides, internal financial assumptions,
        or raw project documents publicly. Use sanitized screenshots, framework visuals and summaries instead.
        </div>
        """,
        unsafe_allow_html=True
    )

    evidence_items = [
        {
            "title": "Smart Hospitals",
            "safe_evidence": "SMART-DX framework visual, patient journey map, KPI governance summary, sanitized roadmap."
        },
        {
            "title": "GSK Oncology",
            "safe_evidence": "Market entry framework, competitor map without sensitive assumptions, commercial strategy summary."
        },
        {
            "title": "FinWise",
            "safe_evidence": "Stakeholder ecosystem, student-parent-school journey, service blueprint, scale roadmap."
        },
        {
            "title": "Royal Dutch Clinic",
            "safe_evidence": "Patient journey summary, operating model framework, anonymised research insights."
        },
        {
            "title": "LM Instruments",
            "safe_evidence": "AS-IS / TO-BE framework, transformation governance map, sanitized commercial logic."
        },
        {
            "title": "DP World",
            "safe_evidence": "Emerging technology use-case matrix and digital trade ecosystem map."
        },
        {
            "title": "Turfo",
            "safe_evidence": "Revenue growth chart, booking tracker screenshot after removing private customer/vendor details."
        },
    ]

    for item in evidence_items:
        with st.expander(item["title"]):
            st.write(item["safe_evidence"])

    st.markdown("### Optional Upload Area")
    st.write("Use this locally while preparing screenshots. Do not upload private documents to a public app.")
    uploaded_file = st.file_uploader("Upload a sanitized image or PDF for preview", type=["png", "jpg", "jpeg", "pdf"])

    if uploaded_file is not None:
        st.success(f"Uploaded: {uploaded_file.name}")
        if uploaded_file.type.startswith("image"):
            st.image(uploaded_file, use_container_width=True)
        else:
            st.info("PDF uploaded. For public deployment, ensure it is sanitized.")

# ------------------------------------------------------------
# CONTACT PAGE
# ------------------------------------------------------------

elif page == "Contact":
    st.markdown('<div class="section-title">Contact</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Professional contact and portfolio access details.</div>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns([1.2, 1])

    with c1:
        st.markdown("### Dr. Shalini Arun Prakash")
        st.write("Healthcare Strategy · Digital Health · Life Sciences · Operations")
        st.write("Location: Chennai, India")
        st.write("Email: shaliniarun23@gmail.com")
        st.write("LinkedIn: linkedin.com/in/shaliniarun")

        st.markdown("### Professional Focus Areas")
        render_badges([
            "Healthcare Strategy",
            "Digital Health Transformation",
            "Life Sciences Strategy",
            "Operations Excellence",
            "AI-Enabled Business Models",
            "Enterprise Transformation",
            "Market Research",
            "Stakeholder Management"
        ])

    with c2:
        st.markdown("### Download Resume")

        if RESUME_PATH.exists():
            with open(RESUME_PATH, "rb") as file:
                st.download_button(
                    label="Download Resume PDF",
                    data=file,
                    file_name="Dr_Shalini_Arun_Prakash_Resume.pdf",
                    mime="application/pdf"
                )
        else:
            st.warning(
                "Resume file not found. Add your resume as assets/resume.pdf in your GitHub repository."
            )

        st.markdown("### Portfolio Use")
        st.write("Share this link in:")
        st.write("• LinkedIn profile featured section")
        st.write("• Resume header")
        st.write("• Job applications")
        st.write("• Referral messages")
        st.write("• Recruiter follow-ups")

# ------------------------------------------------------------
# FOOTER
# ------------------------------------------------------------

st.markdown("---")
st.markdown(
    """
    <div style="text-align:center; color:#9aaabe; font-size:0.86rem;">
        Built as a public-safe professional portfolio. Detailed reports and confidential documents available only on request.
    </div>
    """,
    unsafe_allow_html=True
)
