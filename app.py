import streamlit as st
import pandas as pd
import plotly.express as px

# ------------------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------------------

st.set_page_config(
    page_title="Shalini Arun Prakash | Portfolio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------------------------
# CSS
# ------------------------------------------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 0% 0%, rgba(255, 119, 168, 0.20), transparent 26%),
            radial-gradient(circle at 100% 4%, rgba(56, 189, 248, 0.22), transparent 28%),
            radial-gradient(circle at 80% 100%, rgba(167, 139, 250, 0.18), transparent 32%),
            linear-gradient(135deg, #070816 0%, #10172a 48%, #0b1120 100%);
        color: #f8fafc;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .block-container {
        padding-top: 1.3rem;
        padding-bottom: 3rem;
        max-width: 1320px;
    }

    section[data-testid="stSidebar"] {
        background: rgba(7, 10, 25, 0.96);
        border-right: 1px solid rgba(255,255,255,0.10);
    }

    section[data-testid="stSidebar"] * {
        color: #e5e7eb !important;
    }

    h1, h2, h3, h4 {
        color: #ffffff !important;
        letter-spacing: -0.035em;
    }

    p, li, span, div {
        color: #dbeafe;
    }

    .top-nav {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1.4rem;
        padding: 0.85rem 1rem;
        border-radius: 999px;
        background: rgba(255,255,255,0.07);
        border: 1px solid rgba(255,255,255,0.12);
        backdrop-filter: blur(16px);
        box-shadow: 0 18px 55px rgba(0,0,0,0.22);
    }

    .brand-mark {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        font-weight: 900;
        color: #ffffff;
        font-size: 1rem;
    }

    .brand-dot {
        width: 12px;
        height: 12px;
        border-radius: 50%;
        background: linear-gradient(135deg, #67e8f9, #f9a8d4, #fde68a);
        box-shadow: 0 0 22px rgba(103,232,249,0.75);
    }

    .nav-pill {
        display: inline-block;
        padding: 0.45rem 0.8rem;
        margin-left: 0.3rem;
        border-radius: 999px;
        color: #cbd5e1;
        font-size: 0.82rem;
        font-weight: 700;
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.08);
    }

    .hero-shell {
        position: relative;
        overflow: hidden;
        border-radius: 36px;
        min-height: 650px;
        background:
            linear-gradient(90deg, rgba(5, 8, 22, 0.96), rgba(5, 8, 22, 0.80), rgba(5, 8, 22, 0.40)),
            url('https://images.unsplash.com/photo-1497366754035-f200968a6e72?auto=format&fit=crop&w=1800&q=90');
        background-size: cover;
        background-position: center;
        border: 1px solid rgba(255,255,255,0.16);
        box-shadow: 0 30px 95px rgba(0,0,0,0.45);
        margin-bottom: 2rem;
    }

    .hero-content {
        position: relative;
        z-index: 1;
        max-width: 980px;
        padding: 4rem 4rem 3.2rem 4rem;
    }

    .name-chip {
        display: inline-flex;
        align-items: center;
        gap: 0.65rem;
        padding: 0.65rem 1.05rem;
        border-radius: 999px;
        background: linear-gradient(90deg, rgba(103,232,249,0.95), rgba(249,168,212,0.95), rgba(253,230,138,0.95));
        color: #07111f;
        font-size: 0.9rem;
        font-weight: 950;
        letter-spacing: 0.045em;
        text-transform: uppercase;
        margin-bottom: 1.4rem;
        box-shadow: 0 16px 45px rgba(103,232,249,0.16);
    }

    .hero-title {
        font-size: clamp(3rem, 6.6vw, 6.8rem);
        line-height: 0.94;
        font-weight: 950;
        color: #ffffff;
        margin-bottom: 1.35rem;
        max-width: 1120px;
        text-shadow: 0 12px 45px rgba(0,0,0,0.42);
    }

    .highlight-name {
        background: linear-gradient(90deg, #67e8f9, #f9a8d4, #fde68a);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        display: inline-block;
    }

    .hero-subline {
        font-size: 1.18rem;
        line-height: 1.7;
        max-width: 780px;
        color: #e0f2fe;
        margin-bottom: 1.6rem;
    }

    .hero-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 1rem;
        margin-top: 2rem;
        max-width: 1000px;
    }

    .hero-mini-card {
        padding: 1rem;
        border-radius: 22px;
        background: rgba(255,255,255,0.09);
        border: 1px solid rgba(255,255,255,0.13);
        backdrop-filter: blur(14px);
    }

    .hero-mini-card b {
        color: #ffffff;
        font-size: 0.95rem;
    }

    .hero-mini-card p {
        color: #cbd5e1;
        font-size: 0.86rem;
        margin: 0.35rem 0 0 0;
        line-height: 1.45;
    }

    .badge {
        display: inline-block;
        padding: 0.48rem 0.85rem;
        margin: 0.24rem 0.28rem 0.24rem 0;
        border-radius: 999px;
        background: rgba(255,255,255,0.10);
        color: #eff6ff;
        border: 1px solid rgba(255,255,255,0.16);
        font-size: 0.82rem;
        font-weight: 750;
        backdrop-filter: blur(10px);
    }

    .badge-pink {
        background: rgba(244, 114, 182, 0.15);
        color: #fbcfe8;
        border: 1px solid rgba(244, 114, 182, 0.34);
    }

    .badge-cyan {
        background: rgba(34, 211, 238, 0.14);
        color: #cffafe;
        border: 1px solid rgba(34, 211, 238, 0.34);
    }

    .badge-green {
        background: rgba(52, 211, 153, 0.14);
        color: #bbf7d0;
        border: 1px solid rgba(52, 211, 153, 0.34);
    }

    .section-title {
        font-size: 2.35rem;
        font-weight: 950;
        color: #ffffff;
        margin-top: 2.7rem;
        margin-bottom: 0.55rem;
    }

    .section-caption {
        color: #bfdbfe;
        font-size: 1rem;
        margin-bottom: 1.35rem;
        line-height: 1.65;
        max-width: 920px;
    }

    .metric-card {
        position: relative;
        overflow: hidden;
        background: linear-gradient(145deg, rgba(255,255,255,0.12), rgba(255,255,255,0.045));
        border: 1px solid rgba(255,255,255,0.13);
        border-radius: 28px;
        padding: 1.35rem;
        min-height: 150px;
        box-shadow: 0 18px 50px rgba(0, 0, 0, 0.25);
        margin-bottom: 1rem;
    }

    .metric-card:before {
        content: "";
        position: absolute;
        width: 130px;
        height: 130px;
        right: -40px;
        top: -40px;
        background: radial-gradient(circle, rgba(249,168,212,0.35), transparent 70%);
    }

    .metric-value {
        font-size: 2.25rem;
        font-weight: 950;
        color: #ffffff;
        margin-bottom: 0.38rem;
    }

    .metric-label {
        font-size: 0.9rem;
        color: #cbd5e1;
        line-height: 1.42;
        position: relative;
        z-index: 1;
    }

    .focus-card {
        position: relative;
        overflow: hidden;
        min-height: 260px;
        border-radius: 32px;
        border: 1px solid rgba(255,255,255,0.16);
        box-shadow: 0 20px 60px rgba(0,0,0,0.32);
        padding: 1.5rem;
        background-size: cover;
        background-position: center;
        margin-bottom: 1rem;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .focus-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 26px 75px rgba(0,0,0,0.38);
    }

    .focus-card:after {
        content: "";
        position: absolute;
        inset: 0;
        background: linear-gradient(180deg, rgba(2,6,23,0.12), rgba(2,6,23,0.90));
        z-index: 0;
    }

    .focus-inner {
        position: relative;
        z-index: 1;
        margin-top: 7rem;
    }

    .focus-title {
        font-size: 1.42rem;
        font-weight: 950;
        color: #ffffff;
        margin-bottom: 0.55rem;
    }

    .focus-text {
        color: #dbeafe;
        line-height: 1.6;
        font-size: 0.95rem;
    }

    .project-card {
        overflow: hidden;
        background: linear-gradient(145deg, rgba(255,255,255,0.11), rgba(255,255,255,0.042));
        border: 1px solid rgba(255,255,255,0.14);
        border-radius: 32px;
        padding: 0;
        margin-bottom: 1.25rem;
        box-shadow: 0 20px 62px rgba(0, 0, 0, 0.28);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .project-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 26px 80px rgba(0, 0, 0, 0.36);
    }

    .project-img {
        width: 100%;
        height: 250px;
        object-fit: cover;
        border-bottom: 1px solid rgba(255,255,255,0.12);
        opacity: 0.95;
    }

    .project-body {
        padding: 1.35rem 1.45rem 1.5rem 1.45rem;
    }

    .project-title {
        font-size: 1.35rem;
        line-height: 1.18;
        font-weight: 950;
        color: #ffffff;
        margin-bottom: 0.45rem;
    }

    .project-meta {
        font-size: 0.86rem;
        color: #67e8f9;
        font-weight: 800;
        margin-bottom: 0.85rem;
    }

    .project-summary {
        font-size: 0.96rem;
        color: #dbeafe;
        line-height: 1.6;
        margin-bottom: 0.85rem;
    }

    .timeline-card {
        position: relative;
        background: linear-gradient(145deg, rgba(255,255,255,0.105), rgba(255,255,255,0.04));
        padding: 1.2rem 1.35rem 1.2rem 1.5rem;
        border-radius: 26px;
        border: 1px solid rgba(255,255,255,0.13);
        margin-bottom: 1rem;
        box-shadow: 0 16px 45px rgba(0,0,0,0.22);
    }

    .timeline-card:before {
        content: "";
        position: absolute;
        left: 0;
        top: 18px;
        bottom: 18px;
        width: 5px;
        border-radius: 999px;
        background: linear-gradient(180deg, #67e8f9, #f472b6, #facc15);
    }

    .timeline-title {
        font-size: 1.13rem;
        font-weight: 950;
        color: #ffffff;
    }

    .timeline-meta {
        color: #a7f3d0;
        font-size: 0.9rem;
        margin-bottom: 0.5rem;
        font-weight: 750;
    }

    .contact-card {
        background: linear-gradient(145deg, rgba(255,255,255,0.12), rgba(255,255,255,0.045));
        border: 1px solid rgba(255,255,255,0.14);
        border-radius: 30px;
        padding: 1.6rem;
        box-shadow: 0 22px 60px rgba(0,0,0,0.30);
        min-height: 300px;
    }

    .stSelectbox label, .stMultiSelect label, .stRadio label, .stTextInput label {
        color: #ffffff !important;
        font-weight: 800;
    }

    div[data-testid="stExpander"] {
        background: rgba(255,255,255,0.07);
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 22px;
        overflow: hidden;
        margin-bottom: 1rem;
    }

    div[data-testid="stExpander"] summary {
        color: #ffffff !important;
        font-weight: 900;
    }

    .stDataFrame {
        border-radius: 24px;
        overflow: hidden;
    }

    hr {
        border: none;
        height: 1px;
        background: rgba(255,255,255,0.12);
        margin: 2rem 0;
    }

    @media (max-width: 900px) {
        .hero-content {
            padding: 2.2rem;
        }

        .hero-title {
            font-size: 3.2rem;
        }

        .hero-grid {
            grid-template-columns: 1fr;
        }

        .nav-pill {
            display: none;
        }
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
        "image": "https://images.unsplash.com/photo-1505751172876-fa1923c5c528?auto=format&fit=crop&w=1400&q=85",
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
        "image": "https://images.unsplash.com/photo-1579154341098-e4e158cc7f55?auto=format&fit=crop&w=1400&q=85",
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
        "image": "https://images.unsplash.com/photo-1553729459-efe14ef6055d?auto=format&fit=crop&w=1400&q=85",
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
        "image": "https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d?auto=format&fit=crop&w=1400&q=85",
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
        "image": "https://images.unsplash.com/photo-1552664730-d307ca884978?auto=format&fit=crop&w=1400&q=85",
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
        "image": "https://images.unsplash.com/photo-1494412574643-ff11b0a5c1c3?auto=format&fit=crop&w=1400&q=85",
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
        "image": "https://images.unsplash.com/photo-1526232761682-d26e03ac148e?auto=format&fit=crop&w=1400&q=85",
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
        "image": "https://images.unsplash.com/photo-1523580846011-d3a5bc25702b?auto=format&fit=crop&w=1400&q=85",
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
        "image": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1400&q=85",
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
        "image": "https://images.unsplash.com/photo-1515169067865-5387ec356754?auto=format&fit=crop&w=1400&q=85",
        "summary": "Assisted in organizing the session “Coping with Agility and Strategic Decision Making,” connecting students with industry leaders.",
        "skills": ["Industry engagement", "Event coordination", "Stakeholder communication", "Student-industry interface"]
    },
    {
        "title": "Volunteer – Business Conclave: Industry Readiness",
        "year": "2025",
        "organization": "SP Jain School of Global Management | Dubai, UAE",
        "image": "https://images.unsplash.com/photo-1517048676732-d65bc937f952?auto=format&fit=crop&w=1400&q=85",
        "summary": "Supported logistics and coordination for a leadership-focused industry readiness conclave themed “Spotlight on Tomorrow’s Leaders.”",
        "skills": ["Logistics coordination", "Leadership event support", "Execution discipline", "Participant management"]
    },
    {
        "title": "Volunteer – OMFS Awareness Marathon",
        "year": "2018",
        "organization": "Oral & Maxillofacial Surgery Awareness Initiative | Chennai, India",
        "image": "https://images.unsplash.com/photo-1552674605-db6ffd4facb5?auto=format&fit=crop&w=1400&q=85",
        "summary": "Contributed to oral and maxillofacial health awareness through a large-scale public event supported by multi-institution volunteers.",
        "skills": ["Public health outreach", "Large-scale event support", "Participant guidance", "Healthcare awareness"]
    },
    {
        "title": "Volunteer – Anti-Tobacco Awareness Human Chain",
        "year": "2019",
        "organization": "Cancer Institute, Adyar / Chennai, India",
        "image": "https://images.unsplash.com/photo-1469571486292-0ba58a3f068b?auto=format&fit=crop&w=1400&q=85",
        "summary": "Participated in a public health initiative promoting anti-tobacco awareness and preventive health education.",
        "skills": ["Preventive health awareness", "Community engagement", "Public health communication", "Social impact"]
    },
    {
        "title": "Community Service Leadership",
        "year": "School Leadership",
        "organization": "St. John’s Matriculation Higher Secondary School | Chennai, India",
        "image": "https://images.unsplash.com/photo-1529156069898-49953e39b3ac?auto=format&fit=crop&w=1400&q=85",
        "summary": "Led community service initiatives and coordinated student participation in social outreach programs.",
        "skills": ["Community service", "Student coordination", "Social outreach", "Leadership"]
    },
]

# ------------------------------------------------------------
# HELPERS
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
    st.markdown(
        f"""
        <div class="project-card">
            <img src="{project["image"]}" class="project-img">
            <div class="project-body">
                <div class="project-title">{project["title"]}</div>
                <div class="project-meta">{project["category"]} · {project["location"]}</div>
                <div class="project-summary">{project["summary"]}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    render_badges(project["frameworks"][:5], "badge-cyan")

    with st.expander("Explore case study"):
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

            st.markdown("#### Career Relevance")
            st.write(project["impact"])

        st.markdown("#### Suggested Portfolio Visuals")
        st.info(project["visual"])


def render_volunteer_card(item):
    st.markdown(
        f"""
        <div class="project-card">
            <img src="{item["image"]}" class="project-img">
            <div class="project-body">
                <div class="project-title">{item["title"]}</div>
                <div class="project-meta">{item["year"]} · {item["organization"]}</div>
                <div class="project-summary">{item["summary"]}</div>
            </div>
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
        title="Portfolio Coverage by Capability Area",
        color="Category",
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#dbeafe",
        title_font_color="#ffffff",
        xaxis_tickangle=-30,
        height=450,
        showlegend=False,
        margin=dict(l=20, r=20, t=60, b=110)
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
        hover_data={"Focus": True, "Order": False, "Y": False},
        markers=True,
        title="Career Journey Narrative"
    )

    fig.update_traces(
        textposition="top center",
        marker_size=16,
        line_width=5
    )

    fig.update_yaxes(visible=False)
    fig.update_xaxes(visible=False)

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#dbeafe",
        title_font_color="#ffffff",
        showlegend=False,
        height=355,
        margin=dict(l=20, r=20, t=70, b=20)
    )

    return fig


# ------------------------------------------------------------
# SIDEBAR
# ------------------------------------------------------------

with st.sidebar:
    st.markdown("## ✨ Portfolio")
    page = st.radio(
        "Navigate",
        [
            "Home",
            "Projects",
            "Experience",
            "Skills",
            "Achievements",
            "Volunteer Work",
            "Contact"
        ]
    )

    st.markdown("---")
    st.markdown("### Shalini Arun Prakash")
    st.write("BDS + Global MBA")
    st.write("Healthcare Strategy · Digital Health · Operations")

    st.markdown("---")
    selected_categories = st.multiselect(
        "Filter projects",
        sorted(list(set([p["category"] for p in projects]))),
        default=[]
    )

# ------------------------------------------------------------
# HOME
# ------------------------------------------------------------

if page == "Home":
    st.markdown(
        """
        <div class="top-nav">
            <div class="brand-mark">
                <span class="brand-dot"></span>
                <span>Shalini Arun Prakash</span>
            </div>
            <div>
                <span class="nav-pill">Healthcare</span>
                <span class="nav-pill">Strategy</span>
                <span class="nav-pill">Operations</span>
                <span class="nav-pill">AI</span>
            </div>
        </div>

        <div class="hero-shell">
            <div class="hero-content">
                <div class="name-chip">Shalini Arun Prakash · BDS + Global MBA</div>

                <div class="hero-title">
                    Building <span class="highlight-name">healthcare, strategy</span><br>
                    and operations stories with evidence.
                </div>

                <div class="hero-subline">
                    A vibrant portfolio spanning digital health transformation, life sciences strategy,
                    EdTech delivery, startup operations, AI-enabled product thinking, enterprise transformation
                    and research-backed business problem solving.
                </div>

                <span class="badge badge-cyan">Digital Health</span>
                <span class="badge badge-pink">Life Sciences Strategy</span>
                <span class="badge badge-green">Startup Execution</span>
                <span class="badge">AI + Analytics</span>
                <span class="badge">Operations</span>

                <div class="hero-grid">
                    <div class="hero-mini-card">
                        <b>Clinical foundation</b>
                        <p>BDS background with patient care, documentation and healthcare workflow exposure.</p>
                    </div>
                    <div class="hero-mini-card">
                        <b>Business execution</b>
                        <p>Startup operations, EdTech performance delivery and stakeholder coordination.</p>
                    </div>
                    <div class="hero-mini-card">
                        <b>Strategy projects</b>
                        <p>Healthcare, pharma, SAP, digital trade, AI product and research-led projects.</p>
                    </div>
                </div>
            </div>
        </div>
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

    st.markdown('<div class="section-title">Signature Capability Areas</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Designed like a website portfolio: identity first, capability proof next, detailed case studies after that.</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            """
            <div class="focus-card" style="background-image:url('https://images.unsplash.com/photo-1505751172876-fa1923c5c528?auto=format&fit=crop&w=1200&q=85');">
                <div class="focus-inner">
                    <div class="focus-title">Healthcare & Digital Health</div>
                    <div class="focus-text">Smart Hospitals, patient journeys, clinical workflows, interoperability and KPI governance.</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with c2:
        st.markdown(
            """
            <div class="focus-card" style="background-image:url('https://images.unsplash.com/photo-1579154341098-e4e158cc7f55?auto=format&fit=crop&w=1200&q=85');">
                <div class="focus-inner">
                    <div class="focus-title">Life Sciences & Strategy</div>
                    <div class="focus-text">Oncology market entry, commercial strategy, competitive benchmarking and financial modelling.</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with c3:
        st.markdown(
            """
            <div class="focus-card" style="background-image:url('https://images.unsplash.com/photo-1552664730-d307ca884978?auto=format&fit=crop&w=1200&q=85');">
                <div class="focus-inner">
                    <div class="focus-title">Transformation & Operations</div>
                    <div class="focus-text">SAP transformation, digital trade, startup growth, workflow design and execution discipline.</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown('<div class="section-title">Career Journey</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">A structured story from clinical healthcare to strategy, operations, digital health and AI-enabled business work.</div>',
        unsafe_allow_html=True
    )
    st.plotly_chart(make_career_journey_chart(), use_container_width=True)

    st.markdown('<div class="section-title">Portfolio Coverage</div>', unsafe_allow_html=True)
    st.plotly_chart(make_project_category_chart(), use_container_width=True)

# ------------------------------------------------------------
# PROJECTS
# ------------------------------------------------------------

elif page == "Projects":
    st.markdown('<div class="section-title">Project Library</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">A detailed case-study library across healthcare, pharma, AI, transformation, operations and analytics.</div>',
        unsafe_allow_html=True
    )

    filtered_projects = projects
    if selected_categories:
        filtered_projects = [p for p in projects if p["category"] in selected_categories]

    search_term = st.text_input("Search projects", placeholder="Try: healthcare, SAP, AI, oncology, operations")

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

    for i in range(0, len(filtered_projects), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            if i + j < len(filtered_projects):
                with col:
                    render_project_card(filtered_projects[i + j])

# ------------------------------------------------------------
# EXPERIENCE
# ------------------------------------------------------------

elif page == "Experience":
    st.markdown('<div class="section-title">Experience Timeline</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">A coherent professional story across healthcare, EdTech, entrepreneurship and global MBA project work.</div>',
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
        st.write("• Life sciences and scientific communication-adjacent work.")
        st.write("• Founder’s office and operations execution.")
        st.write("• Consulting, analyst and project management capability.")

# ------------------------------------------------------------
# SKILLS
# ------------------------------------------------------------

elif page == "Skills":
    st.markdown('<div class="section-title">Skills & Capability Map</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Grouped by capability area so recruiters can immediately understand where the portfolio fits.</div>',
        unsafe_allow_html=True
    )

    for category, items in skills.items():
        st.markdown(f"### {category}")
        render_badges(items, "badge-cyan")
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
# ACHIEVEMENTS
# ------------------------------------------------------------

elif page == "Achievements":
    st.markdown('<div class="section-title">Achievements & Proof Points</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Quantified achievements across professional, academic, research and execution contexts.</div>',
        unsafe_allow_html=True
    )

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

    for i in range(0, len(achievement_items), 3):
        cols = st.columns(3)
        for j, col in enumerate(cols):
            if i + j < len(achievement_items):
                with col:
                    render_metric_card(achievement_items[i + j][0], achievement_items[i + j][1])

# ------------------------------------------------------------
# VOLUNTEER WORK
# ------------------------------------------------------------

elif page == "Volunteer Work":
    st.markdown('<div class="section-title">Volunteer Experience & Community Engagement</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Public health, student leadership, industry engagement and community outreach work.</div>',
        unsafe_allow_html=True
    )

    for i in range(0, len(volunteer_experience), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            if i + j < len(volunteer_experience):
                with col:
                    render_volunteer_card(volunteer_experience[i + j])

# ------------------------------------------------------------
# CONTACT
# ------------------------------------------------------------

elif page == "Contact":
    st.markdown('<div class="section-title">Contact</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-caption">Professional contact and portfolio access details.</div>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns([1.2, 1])

    with c1:
        st.markdown(
            """
            <div class="contact-card">
                <h3>Shalini Arun Prakash</h3>
                <p><b>Focus:</b> Healthcare Strategy · Digital Health · Life Sciences · Operations</p>
                <p><b>Location:</b> India</p>
                <p><b>Email:</b> shaliniarun23@gmail.com</p>
                <p><b>LinkedIn:</b> linkedin.com/in/shaliniarun</p>
                <br>
                <p><b>Professional Focus Areas</b></p>
            </div>
            """,
            unsafe_allow_html=True
        )
        render_badges([
            "Healthcare Strategy",
            "Digital Health Transformation",
            "Life Sciences Strategy",
            "Operations Excellence",
            "AI-Enabled Business Models",
            "Enterprise Transformation",
            "Market Research",
            "Stakeholder Management"
        ], "badge-green")

    with c2:
        st.markdown(
            """
            <div class="contact-card">
                <h3>Portfolio Use</h3>
                <p>This portfolio can be shared in LinkedIn, resume headers, referrals, recruiter follow-ups and job applications.</p>
                <p>Detailed project files and confidential reports are available only on request.</p>
                <br>
                <p><b>Best viewed as:</b></p>
                <p>• Project evidence portfolio</p>
                <p>• Career story dashboard</p>
                <p>• Strategy and healthcare proof-of-work profile</p>
            </div>
            """,
            unsafe_allow_html=True
        )

# ------------------------------------------------------------
# FOOTER
# ------------------------------------------------------------

st.markdown("---")
st.markdown(
    """
    <div style="text-align:center; color:#bfdbfe; font-size:0.86rem;">
        Designed as a public-safe professional portfolio. Detailed reports and confidential documents available only on request.
    </div>
    """,
    unsafe_allow_html=True
)
