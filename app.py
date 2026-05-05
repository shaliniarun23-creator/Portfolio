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
    initial_sidebar_state="collapsed"
)

# ------------------------------------------------------------
# CSS — BLACK / RED PREMIUM PORTFOLIO STYLE
# ------------------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 0% 0%, rgba(229, 57, 53, 0.18), transparent 30%),
        radial-gradient(circle at 100% 10%, rgba(229, 57, 53, 0.10), transparent 25%),
        linear-gradient(135deg, #060606 0%, #0b0b0d 48%, #101010 100%);
    color: #ffffff;
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

[data-testid="stSidebar"] {
    display: none;
}

.block-container {
    padding-top: 1.2rem;
    padding-bottom: 3rem;
    max-width: 1320px;
}

h1, h2, h3, h4 {
    color: #ffffff !important;
    letter-spacing: -0.035em;
}

p, li, span, div {
    color: #e5e5e5;
}

.hero-shell {
    position: relative;
    overflow: hidden;
    border-radius: 0px;
    min-height: 620px;
    background:
        linear-gradient(90deg, rgba(0,0,0,0.97), rgba(0,0,0,0.84), rgba(0,0,0,0.42)),
        url('https://images.unsplash.com/photo-1497366754035-f200968a6e72?auto=format&fit=crop&w=1800&q=90');
    background-size: cover;
    background-position: center;
    border: 1px solid rgba(255,255,255,0.12);
    box-shadow: 0 35px 100px rgba(0,0,0,0.65);
    margin-bottom: 2rem;
}

.hero-content {
    max-width: 1000px;
    padding: 4.2rem 4rem 3.2rem 4rem;
}

.name-chip {
    display: inline-flex;
    padding: 0.65rem 1.05rem;
    border-radius: 2px;
    background: #E53935;
    color: #ffffff;
    font-size: 0.82rem;
    font-weight: 950;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 1.4rem;
    box-shadow: 0 18px 45px rgba(229,57,53,0.28);
}

.hero-title {
    font-size: clamp(3rem, 6vw, 6.2rem);
    line-height: 0.94;
    font-weight: 950;
    color: #ffffff;
    margin-bottom: 1.35rem;
    max-width: 1120px;
    text-shadow: 0 14px 45px rgba(0,0,0,0.55);
    text-transform: uppercase;
}

.highlight-name {
    color: #E53935;
    background: none;
    -webkit-text-fill-color: #E53935;
    display: inline-block;
}

.hero-subline {
    font-size: 1.08rem;
    line-height: 1.75;
    max-width: 820px;
    color: #d4d4d8;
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
    border-radius: 0px;
    background: rgba(17,17,19,0.82);
    border: 1px solid rgba(255,255,255,0.10);
    border-left: 4px solid #E53935;
}

.hero-mini-card b {
    color: #ffffff;
    font-size: 0.95rem;
    text-transform: uppercase;
    letter-spacing: 0.03em;
}

.hero-mini-card p {
    color: #a1a1aa;
    font-size: 0.86rem;
    margin: 0.35rem 0 0 0;
    line-height: 1.45;
}

.badge {
    display: inline-block;
    padding: 0.48rem 0.85rem;
    margin: 0.24rem 0.28rem 0.24rem 0;
    border-radius: 0px;
    background: rgba(255,255,255,0.06);
    color: #f5f5f5;
    border: 1px solid rgba(255,255,255,0.14);
    font-size: 0.78rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.04em;
}

.badge-pink,
.badge-cyan,
.badge-green {
    background: rgba(229,57,53,0.12);
    color: #ffffff;
    border: 1px solid rgba(229,57,53,0.55);
}

.section-title {
    font-size: 2.35rem;
    font-weight: 950;
    color: #ffffff;
    margin-top: 2.7rem;
    margin-bottom: 0.55rem;
    text-transform: uppercase;
}

.section-title:after {
    content: "";
    display: block;
    width: 72px;
    height: 4px;
    background: #E53935;
    margin-top: 0.65rem;
}

.section-caption {
    color: #a1a1aa;
    font-size: 1rem;
    margin-bottom: 1.35rem;
    line-height: 1.65;
    max-width: 950px;
}

.metric-card {
    position: relative;
    overflow: hidden;
    background: #111113;
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 0px;
    padding: 1.35rem;
    min-height: 150px;
    box-shadow: 0 18px 50px rgba(0, 0, 0, 0.35);
    margin-bottom: 1rem;
}

.metric-card:before {
    content: "";
    position: absolute;
    width: 6px;
    height: 100%;
    left: 0;
    top: 0;
    background: #E53935;
}

.metric-value {
    font-size: 2.25rem;
    font-weight: 950;
    color: #ffffff;
    margin-bottom: 0.38rem;
}

.metric-label {
    font-size: 0.9rem;
    color: #a1a1aa;
    line-height: 1.42;
    position: relative;
    z-index: 1;
}

.focus-card {
    position: relative;
    overflow: hidden;
    min-height: 260px;
    border-radius: 0px;
    border: 1px solid rgba(255,255,255,0.12);
    box-shadow: 0 20px 60px rgba(0,0,0,0.38);
    padding: 1.5rem;
    background-size: cover;
    background-position: center;
    margin-bottom: 1rem;
}

.focus-card:after {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(180deg, rgba(0,0,0,0.20), rgba(0,0,0,0.92));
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
    text-transform: uppercase;
}

.focus-text {
    color: #d4d4d8;
    line-height: 1.6;
    font-size: 0.95rem;
}

.project-card {
    overflow: hidden;
    background: #111113;
    border: 1px solid rgba(255,255,255,0.11);
    border-radius: 0px;
    padding: 0;
    margin-bottom: 1.25rem;
    box-shadow: 0 20px 62px rgba(0, 0, 0, 0.35);
}

.project-img {
    width: 100%;
    height: 250px;
    object-fit: cover;
    border-bottom: 4px solid #E53935;
    opacity: 0.86;
    filter: grayscale(35%) contrast(1.08);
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
    text-transform: uppercase;
}

.project-meta {
    font-size: 0.82rem;
    color: #ff6b6b;
    font-weight: 850;
    margin-bottom: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 0.03em;
}

.project-summary {
    font-size: 0.96rem;
    color: #d4d4d8;
    line-height: 1.6;
    margin-bottom: 0.85rem;
}

.timeline-card {
    position: relative;
    background: #111113;
    padding: 1.2rem 1.35rem 1.2rem 1.5rem;
    border-radius: 0px;
    border: 1px solid rgba(255,255,255,0.12);
    margin-bottom: 1rem;
    box-shadow: 0 16px 45px rgba(0,0,0,0.32);
}

.timeline-card:before {
    content: "";
    position: absolute;
    left: 0;
    top: 0;
    bottom: 0;
    width: 5px;
    background: #E53935;
}

.timeline-title {
    font-size: 1.13rem;
    font-weight: 950;
    color: #ffffff;
    text-transform: uppercase;
}

.timeline-meta {
    color: #ff6b6b;
    font-size: 0.9rem;
    margin-bottom: 0.5rem;
    font-weight: 850;
}

.contact-card {
    background: #111113;
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 0px;
    padding: 1.6rem;
    box-shadow: 0 22px 60px rgba(0,0,0,0.36);
    min-height: 300px;
    border-top: 5px solid #E53935;
}

div[data-testid="stExpander"] {
    background: #111113;
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 0px;
    overflow: hidden;
    margin-bottom: 1rem;
}

div[data-testid="stExpander"] summary {
    color: #ffffff !important;
    font-weight: 900;
    text-transform: uppercase;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: #111113;
    padding: 10px;
    border-radius: 0px;
    border: 1px solid rgba(255,255,255,0.12);
}

.stTabs [data-baseweb="tab"] {
    height: 48px;
    border-radius: 0px;
    padding: 0 18px;
    background: #18181b;
    color: #ffffff;
    font-weight: 850;
    text-transform: uppercase;
}

.stTabs [aria-selected="true"] {
    background: #E53935 !important;
    color: #ffffff !important;
}

.stDataFrame {
    border-radius: 0px;
    overflow: hidden;
}

hr {
    border: none;
    height: 1px;
    background: rgba(255,255,255,0.12);
    margin: 2rem 0;
}

@media (max-width: 900px) {
    .hero-content { padding: 2.2rem; }
    .hero-title { font-size: 3.2rem; }
    .hero-grid { grid-template-columns: 1fr; }
}
</style>
""", unsafe_allow_html=True)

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
        "tier": "Signature Case Study",
        "context": "SingHealth-focused academic consulting project",
        "image": "https://images.unsplash.com/photo-1505751172876-fa1923c5c528?auto=format&fit=crop&w=1400&q=85",
        "summary": "Designed a healthcare digital transformation roadmap focused on interoperability, workflow standardisation, KPI governance, digital adoption and patient journey improvement.",
        "problem": "Hospitals often face fragmented workflows, uneven digital adoption, interoperability gaps and weak KPI visibility across patient-facing and back-office processes.",
        "role": "Conducted research, synthesised expert and patient inputs, assessed workflow adoption gaps and structured the SMART-DX transformation framework.",
        "approach": ["Mapped patient journey and hospital workflow pain points.", "Reviewed digital maturity benchmarks and transformation barriers.", "Synthesised expert interviews, patient inputs and healthcare evidence.", "Developed a SMART-DX framework and 3-year transformation roadmap."],
        "frameworks": ["SMART-DX", "TOWS", "Scenario Analysis", "KPI Governance", "Stakeholder Mapping"],
        "tools": ["Excel", "PowerPoint", "Research synthesis", "Interview analysis"],
        "outputs": ["SMART-DX digital transformation framework.", "3-year roadmap for standardisation, integration and automation.", "KPI-led governance recommendations.", "Patient journey and workflow improvement priorities."],
        "impact": "Shows capability in healthcare strategy, operating model thinking, transformation planning and evidence-based recommendations.",
        "visual": "SMART-DX framework, hospital patient journey map, 3-year transformation roadmap, KPI dashboard mockup."
    },
    {
        "title": "GSK – U.S. Oncology Market Entry & Commercial Strategy",
        "category": "Life Sciences & Pharma Strategy",
        "location": "Dubai",
        "tier": "Signature Case Study",
        "context": "Global strategy project",
        "image": "https://images.unsplash.com/photo-1579154341098-e4e158cc7f55?auto=format&fit=crop&w=1400&q=85",
        "summary": "Analysed U.S. oncology market opportunity, competitive landscape, commercial positioning and investment logic for a new prostate cancer drug context.",
        "problem": "Pharma market entry requires clarity on market attractiveness, competitive differentiation, pricing logic, stakeholder access and investment feasibility.",
        "role": "Worked on market intelligence, competitive benchmarking, financial modelling and commercial strategy framing.",
        "approach": ["Assessed oncology market size and growth context.", "Benchmarked competitor positioning and portfolio overlaps.", "Structured stakeholder ecosystem across HCPs, payers and institutions.", "Built scenario-led financial and launch logic."],
        "frameworks": ["Market Entry Strategy", "Competitor Benchmarking", "Scenario Analysis", "Commercial Strategy"],
        "tools": ["Excel", "PowerPoint", "Secondary research", "Financial modelling"],
        "outputs": ["U.S. oncology market assessment.", "Competitive benchmarking and whitespace logic.", "5-year financial model.", "Pricing and investment recommendation logic."],
        "impact": "Demonstrates life sciences strategy, pharma commercial analysis, evidence synthesis and executive communication.",
        "visual": "Market entry funnel, oncology competitor map, 5-year financial model snapshot, stakeholder access map."
    },
    {
        "title": "FinWise – AI-Powered Financial Literacy Platform",
        "category": "AI, Product & Digital Innovation",
        "location": "UAE",
        "tier": "Signature Case Study",
        "context": "AI-enabled B2B2C education/product strategy",
        "image": "https://images.unsplash.com/photo-1553729459-efe14ef6055d?auto=format&fit=crop&w=1400&q=85",
        "summary": "Designed a scalable AI-enabled financial literacy model for students, parents, schools and CSR partners with structured learning journeys and implementation logic.",
        "problem": "Financial literacy gaps among school-aged learners are driven by curriculum gaps, behavioural gaps, parental engagement gaps and system constraints.",
        "role": "Structured the product concept, stakeholder model, MVP logic, journey maps, service blueprint and scale roadmap.",
        "approach": ["Defined target stakeholders: students, parents, schools and sponsors.", "Mapped learning journeys and behavioural reinforcement logic.", "Structured B2B2C operating model and partner-led rollout.", "Developed TOWS, service blueprint and governance logic."],
        "frameworks": ["TOWS", "Service Blueprint", "Customer Journey", "B2B2C Model", "MVP Design"],
        "tools": ["PowerPoint", "AI tools", "Business model design", "Journey mapping"],
        "outputs": ["AI-enabled MVP structure.", "Student-parent-school journey map.", "Service blueprint.", "3-year scale roadmap."],
        "impact": "Shows product strategy, AI-enabled service design, stakeholder thinking and scalable business model development.",
        "visual": "Stakeholder ecosystem map, learning journey, service blueprint, scale roadmap."
    },
    {
        "title": "Royal Dutch Clinic – Growth Strategy & Operating Model Analysis",
        "category": "Healthcare Strategy & Operations",
        "location": "UAE",
        "tier": "Signature Case Study",
        "context": "Healthcare growth and operating model project",
        "image": "https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d?auto=format&fit=crop&w=1400&q=85",
        "summary": "Assessed growth potential, patient journey, referral pathways, pricing sensitivity and operational bottlenecks for a premium healthcare services context.",
        "problem": "Healthcare service growth can be constrained by unclear patient acquisition pathways, pricing friction, operational bottlenecks and inconsistent service conversion.",
        "role": "Supported market and operational analysis using primary research, benchmarking and patient journey assessment.",
        "approach": ["Analysed patient journey and inquiry-to-appointment funnel.", "Reviewed referral pathways and competitive healthcare landscape.", "Used 100+ primary research responses for demand and pricing insights.", "Recommended service, pricing and operating model improvements."],
        "frameworks": ["Patient Journey Mapping", "Operating Model", "Growth Strategy", "Customer Insight"],
        "tools": ["Excel", "Survey analysis", "PowerPoint", "Benchmarking"],
        "outputs": ["Growth strategy recommendations.", "Patient funnel and service workflow insights.", "Pricing and demand observations.", "Operating model improvement priorities."],
        "impact": "Demonstrates healthcare commercial strategy, customer research and operational problem solving.",
        "visual": "Patient funnel map, service workflow chart, pricing sensitivity view, growth opportunity matrix."
    },
        {
        "title": "LM Instruments – SAP S/4HANA Transformation Strategy",
        "category": "Transformation & Enterprise Systems",
        "location": "Dubai",
        "tier": "Signature Case Study",
        "context": "SAP transformation RFP and commercial model",
        "image": "https://images.unsplash.com/photo-1552664730-d307ca884978?auto=format&fit=crop&w=1400&q=85",
        "summary": "Structured AS-IS / TO-BE workflows, SAP-aligned operating blueprints, data migration logic and commercial proposal for enterprise transformation.",
        "problem": "Enterprise transformation requires clear process design, data readiness, governance, cost logic and implementation sequencing across functions.",
        "role": "Mapped business requirements, process dependencies, data entities and commercial proposal logic.",
        "approach": ["Structured AS-IS and TO-BE workflows across enterprise functions.", "Translated business inputs into SAP-aligned process blueprints.", "Defined data migration and validation logic across critical entities.", "Built commercial model with cost, margin and governance assumptions."],
        "frameworks": ["AS-IS / TO-BE", "RFP Response", "Operating Blueprint", "Governance Model"],
        "tools": ["Excel", "PowerPoint", "Process mapping", "Cost modelling"],
        "outputs": ["5+ enterprise workflow maps.", "SAP-aligned operating blueprint.", "Data validation logic across 6+ entities.", "$3.5M commercial proposal with margin logic."],
        "impact": "Shows transformation consulting, process mapping, delivery governance and commercial modelling capability.",
        "visual": "AS-IS / TO-BE process map, functional workflow grid, governance model, commercial logic card."
    },
    {
        "title": "DP World – Digital Trade & Supply Chain Transformation",
        "category": "Supply Chain & Emerging Technology",
        "location": "Dubai",
        "tier": "Signature Case Study",
        "context": "Emerging technology strategy project",
        "image": "https://images.unsplash.com/photo-1494412574643-ff11b0a5c1c3?auto=format&fit=crop&w=1400&q=85",
        "summary": "Assessed how AI, blockchain, AR/VR and drones can improve trade visibility, logistics efficiency, documentation speed and operational resilience.",
        "problem": "Trade and logistics ecosystems face inefficiencies across documentation, customs, visibility, yard planning and asset monitoring.",
        "role": "Conducted use-case analysis, operating model assessment and technology-to-business-impact mapping.",
        "approach": ["Assessed emerging technology use cases across trade operations.", "Mapped impact across customs, cargo visibility, workforce enablement and asset monitoring.", "Linked automation and digital workflows to operational throughput and documentation improvements.", "Structured recommendations around efficiency, trust and resilience."],
        "frameworks": ["Emerging Tech Strategy", "Use-Case Prioritisation", "Operating Model", "Digital Trade Ecosystem"],
        "tools": ["PowerPoint", "Research synthesis", "Benchmarking", "Process analysis"],
        "outputs": ["Emerging technology use-case map.", "Digital trade ecosystem assessment.", "Operational improvement logic.", "Strategic recommendation deck."],
        "impact": "Demonstrates supply chain transformation, emerging technology strategy and operational efficiency analysis.",
        "visual": "Digital trade ecosystem map, technology use-case grid, documentation cycle improvement visual."
    },
    {
        "title": "Bunk Station – Strategic Turnaround & Investment Roadmap",
        "category": "Business Strategy & Turnaround",
        "location": "Dubai",
        "tier": "Signature Case Study",
        "context": "Live consulting-style F&B turnaround project",
        "image": "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?auto=format&fit=crop&w=1400&q=85",
        "summary": "Developed a strategic turnaround plan by diagnosing market demand, customer segments, branding gaps, operational inefficiency and revenue growth opportunities.",
        "problem": "Bunk Station had strong fundamentals such as best-selling SKUs and a student customer base, but weak visibility, poor ratings, branding gaps and operational inefficiency.",
        "role": "Conducted business diagnosis and recommended an investment-led repositioning strategy instead of maintaining status quo or shutting down.",
        "approach": ["Analysed DIAC student market demand and customer personas.", "Reviewed brand positioning, menu architecture, operations and competitive context.", "Identified bottlenecks around visibility, service speed and revenue conversion.", "Developed a turnaround roadmap covering menu engineering, combo pricing, QR ordering, loyalty programs and KPI tracking."],
        "frameworks": ["Turnaround Strategy", "Customer Persona", "Menu Engineering", "KPI Tracking", "Investment Decision"],
        "tools": ["PowerPoint", "Market analysis", "Primary research", "Financial logic"],
        "outputs": ["Strategic turnaround recommendation.", "Investment-led repositioning plan.", "Menu and combo pricing strategy.", "QR-based ordering and KPI roadmap.", "Revenue growth and operating efficiency logic."],
        "impact": "Shows ability to diagnose a struggling business, make investment recommendations and translate strategy into operational actions.",
        "visual": "Turnaround roadmap, customer persona, menu architecture, investment decision tree, KPI dashboard."
    },
    {
        "title": "TrueLayer – Open Banking Strategy & Ecosystem Assessment",
        "category": "Fintech & Digital Transformation",
        "location": "Dubai",
        "tier": "Signature Case Study",
        "context": "Enterprise Innovation & Digital Transformation case analysis",
        "image": "https://images.unsplash.com/photo-1559526324-593bc073d938?auto=format&fit=crop&w=1400&q=85",
        "summary": "Assessed TrueLayer’s open banking platform by analysing how regulation, APIs and ecosystem partnerships enable fintech innovation and competitive advantage.",
        "problem": "Open banking platforms must balance regulation, trust, API infrastructure, ecosystem partnerships and market readiness to scale effectively.",
        "role": "Conducted a strategic assessment of TrueLayer’s platform model, regulatory context and expansion opportunities.",
        "approach": ["Analysed PSD2, API infrastructure and open banking regulation.", "Evaluated market expansion opportunities using readiness and demand criteria.", "Assessed operating model capabilities such as compliance agility, scalability and ecosystem integration.", "Linked platform strategy to financial services business model innovation."],
        "frameworks": ["Platform Strategy", "Open Banking", "API Ecosystem", "Regulatory Strategy", "Market Expansion"],
        "tools": ["Case analysis", "PowerPoint", "Strategic frameworks", "Secondary research"],
        "outputs": ["Open banking strategy assessment.", "Market expansion prioritisation logic.", "Operating model capability review.", "Ecosystem partnership analysis."],
        "impact": "Shows fintech strategy, digital transformation thinking, platform business model understanding and regulatory-market analysis.",
        "visual": "Open banking ecosystem map, API platform model, market readiness matrix, regulation-to-growth logic."
    },
    {
        "title": "Turfo – Startup Operations & Revenue Growth",
        "category": "Startup, Operations & Revenue",
        "location": "India",
        "tier": "Execution & Operating Systems",
        "context": "Co-founder and operations lead experience | Jan 2024 – Jan 2025",
        "image": "https://images.unsplash.com/photo-1526232761682-d26e03ac148e?auto=format&fit=crop&w=1400&q=85",
        "summary": "Built and operated a multi-sport play area business, driving revenue growth, partnerships, operations, pricing and utilization tracking.",
        "problem": "Early-stage businesses require disciplined execution across customer acquisition, pricing, scheduling, vendor management and daily operations.",
        "role": "Co-founded the venture and handled operations, revenue tracking, partnerships, vendors and customer engagement from Jan 2024 to Jan 2025.",
        "approach": ["Built Excel trackers for bookings, utilization and revenue.", "Optimised pricing and slot utilisation.", "Managed vendors, partners and weekly engagements.", "Coordinated execution across operations and customer touchpoints."],
        "frameworks": ["Revenue Operations", "Utilization Tracking", "Pricing Optimisation", "Stakeholder Management"],
        "tools": ["Excel", "Google Sheets", "Operations tracking", "Customer coordination"],
        "outputs": ["3× revenue growth in 8 months.", "35+ weekly engagements.", "5+ partnerships.", "Structured booking and utilisation trackers."],
        "impact": "Shows ownership, execution discipline, commercial thinking and operational problem solving.",
        "visual": "Revenue growth chart, weekly engagement tracker, operations dashboard mockup."
    },
    {
        "title": "BYJU’S – Academic Delivery, Engagement & Conversion Support",
        "category": "EdTech, Communication & Performance",
        "location": "India",
        "tier": "Execution & Operating Systems",
        "context": "Academic Specialist – Biology",
        "image": "https://images.unsplash.com/photo-1523580846011-d3a5bc25702b?auto=format&fit=crop&w=1400&q=85",
        "summary": "Delivered high-volume live learning sessions, supported learner engagement and contributed to performance-driven conversion outcomes.",
        "problem": "Large-scale EdTech delivery requires consistency, communication quality, learner engagement and data-backed performance improvement.",
        "role": "Delivered live academic sessions, analysed learner performance and supported engagement-led conversion outcomes.",
        "approach": ["Delivered structured live sessions at scale.", "Translated complex biology concepts into clear explanations.", "Used performance insights to improve learner engagement.", "Worked in a target-oriented, high-volume delivery environment."],
        "frameworks": ["Learning Delivery", "Performance Tracking", "Learner Engagement", "Conversion Support"],
        "tools": ["Learning platforms", "Excel", "Communication frameworks", "Performance dashboards"],
        "outputs": ["2,000+ live sessions delivered.", "150+ monthly conversions contributed.", "Top 20% month-on-month performance.", "Awards for TAT and heavy lifting."],
        "impact": "Shows structured communication, performance discipline, stakeholder management and service delivery at scale.",
        "visual": "Delivery volume card, conversion contribution card, learning engagement flow."
    },
    {
        "title": "BYJU’S – Learning Experience Design & High-Retention Sessions",
        "category": "EdTech, CX & Learning Design",
        "location": "India",
        "tier": "Execution & Operating Systems",
        "context": "Learning delivery and student engagement design",
        "image": "https://images.unsplash.com/photo-1519389950473-47ba0277781c?auto=format&fit=crop&w=1400&q=85",
        "summary": "Designed high-energy biology sessions using hooks, storytelling, interactive layers, energy resets, visual reinforcement, gamified challenges and cognitive load management.",
        "problem": "Online learning sessions can lose student attention quickly unless content is structured around engagement, clarity, rhythm and retention.",
        "role": "Converted complex biology topics into layered, interactive and retention-focused learning experiences.",
        "approach": ["Used strong opening questions and recall tasks to activate prior knowledge.", "Structured sessions with curiosity peaks, explanation depth and energy resets.", "Used gamified challenges, rapid polls and predictive prompts to sustain engagement.", "Simplified difficult diagrams through layered visual explanation and side-by-side comparisons."],
        "frameworks": ["Learning Experience Design", "Cognitive Load Management", "Student Journey", "Engagement Design"],
        "tools": ["Live teaching platforms", "Visual explanation", "Polls", "Session planning"],
        "outputs": ["High-retention session structures.", "Interactive biology explanations.", "Gamified engagement formats.", "Improved student participation and attention flow."],
        "impact": "Shows communication design, experience design, audience engagement and complex concept simplification.",
        "visual": "Learning journey map, session energy curve, concept simplification diagram, engagement loop."
    },
    {
        "title": "Clinical Operations – Consultation Flow & Care Coordination",
        "category": "Healthcare Operations",
        "location": "India",
        "tier": "Execution & Operating Systems",
        "context": "Dental clinic and hospital-linked clinical workflow experience",
        "image": "https://images.unsplash.com/photo-1606811971618-4486d14f3f99?auto=format&fit=crop&w=1400&q=85",
        "summary": "Managed patient consultation flow, documentation, follow-ups, staff coordination and external lab/vendor coordination across high-volume clinical workflows.",
        "problem": "Clinical service quality depends on disciplined documentation, timely follow-ups, staff coordination, patient communication and material readiness.",
        "role": "Coordinated consultation workflows, treatment documentation, patient follow-ups and service readiness across clinical and support stakeholders.",
        "approach": ["Managed weekly consultation flow and patient documentation.", "Coordinated with staff and external labs for treatment readiness.", "Supported follow-up communication and continuity of care.", "Strengthened documentation discipline and service coordination."],
        "frameworks": ["Patient Flow", "Clinical Documentation", "Care Coordination", "Service Operations"],
        "tools": ["Clinical records", "Scheduling", "Follow-up tracking", "Stakeholder coordination"],
        "outputs": ["Structured patient documentation.", "Improved follow-up discipline.", "Coordinated staff and lab workflows.", "Supported smoother patient experience."],
        "impact": "Shows healthcare operations grounding, documentation discipline and patient-facing coordination.",
        "visual": "Patient flow map, documentation workflow, follow-up tracker, care coordination model."
    },
    {
        "title": "AI Adoption Research – TPB with Trust Mediation",
        "category": "Research, Analytics & AI Adoption",
        "location": "Academic research",
        "tier": "Research & Analytics",
        "context": "Research Methods / SmartPLS project",
        "image": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1400&q=85",
        "summary": "Developed and analysed an AI adoption research model using the Theory of Planned Behavior with trust as a mediating variable.",
        "problem": "AI adoption is influenced by behavioural, trust, risk, self-efficacy and social expectation factors, requiring structured research modelling.",
        "role": "Designed the research model, reviewed literature, generated/analysed data and interpreted SmartPLS outputs.",
        "approach": ["Applied Theory of Planned Behavior constructs.", "Integrated trust as a mediating variable.", "Reviewed ABDC-rated literature.", "Analysed measurement and structural model outputs."],
        "frameworks": ["Theory of Planned Behavior", "PLS-SEM", "Trust Mediation", "Research Design"],
        "tools": ["SmartPLS", "Excel", "Literature review", "Statistical interpretation"],
        "outputs": ["Research framework.", "Measurement model interpretation.", "Structural model interpretation.", "Academic reflective report."],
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
    "Healthcare & Life Sciences": ["Digital health transformation", "Patient journey mapping", "Clinical workflow understanding", "HCP communication", "Healthcare market research", "Medical / scientific communication"],
    "Strategy & Consulting": ["Market entry strategy", "Operating model design", "TOWS and SWOT", "Scenario analysis", "Stakeholder mapping", "Executive presentation"],
    "Operations & Execution": ["KPI tracking", "Vendor coordination", "Process improvement", "Workflow management", "Documentation governance", "Service delivery"],
    "Analytics & Tools": ["Excel", "Power BI", "Tableau", "SmartPLS", "Python", "Streamlit"],
    "AI & Product": ["AI-enabled MVP design", "User journey mapping", "Business rules", "Service blueprinting", "Prompt structuring", "Product strategy"],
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
]

# ------------------------------------------------------------
# HELPERS
# ------------------------------------------------------------

def render_badges(items, style="badge"):
    st.markdown("".join([f'<span class="{style}">{item}</span>' for item in items]), unsafe_allow_html=True)

def render_metric_card(value, label):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{value}</div>
        <div class="metric-label">{label}</div>
    </div>
    """, unsafe_allow_html=True)

def render_project_card(project):
    st.markdown(f"""
    <div class="project-card">
        <img src="{project["image"]}" class="project-img">
        <div class="project-body">
            <div class="project-title">{project["title"]}</div>
            <div class="project-meta">{project["tier"]} · {project["category"]} · {project["location"]}</div>
            <div class="project-summary">{project["summary"]}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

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
    st.markdown(f"""
    <div class="project-card">
        <img src="{item["image"]}" class="project-img">
        <div class="project-body">
            <div class="project-title">{item["title"]}</div>
            <div class="project-meta">{item["year"]} · {item["organization"]}</div>
            <div class="project-summary">{item["summary"]}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    render_badges(item["skills"], "badge-green")

def make_project_category_chart():
    df = pd.DataFrame(projects)
    category_counts = df["category"].value_counts().reset_index()
    category_counts.columns = ["Category", "Count"]
    fig = px.bar(category_counts, x="Category", y="Count", text="Count", color="Category", title="Portfolio Coverage by Capability Area")
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#d4d4d8",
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
        "Stage": ["Clinical Healthcare", "EdTech Delivery", "Startup Operations", "Global MBA", "Strategy / Digital Health"],
        "Order": [1, 2, 3, 4, 5],
        "Y": [1, 1, 1, 1, 1],
        "Focus": ["Patient care and clinical workflows", "Communication and performance delivery", "Revenue, operations and execution", "Business strategy and global exposure", "Healthcare, consulting and transformation"]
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
    fig.update_traces(textposition="top center", marker_size=16, line_width=5)
    fig.update_yaxes(visible=False)
    fig.update_xaxes(visible=False)
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#d4d4d8",
        title_font_color="#ffffff",
        showlegend=False,
        height=355,
        margin=dict(l=20, r=20, t=70, b=20)
    )
    return fig

def render_home():
    st.markdown("""
    <div class="hero-shell">
        <div class="hero-content">
            <div class="name-chip">Shalini Arun Prakash · BDS + Global MBA</div>
            <div class="hero-title">
                Building <span class="highlight-name">healthcare strategy</span><br>
                with execution, data and impact.
            </div>
            <div class="hero-subline">
                A premium portfolio spanning digital health transformation, life sciences strategy,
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
                    <b>Clinical Foundation</b>
                    <p>BDS background with patient care, documentation and healthcare workflow exposure.</p>
                </div>
                <div class="hero-mini-card">
                    <b>Business Execution</b>
                    <p>Startup operations, EdTech performance delivery and stakeholder coordination.</p>
                </div>
                <div class="hero-mini-card">
                    <b>Strategy Projects</b>
                    <p>Healthcare, pharma, SAP, digital trade, AI product and research-led projects.</p>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(4)
    for i, (value, label) in enumerate(metrics[:4]):
        with cols[i]:
            render_metric_card(value, label)

    cols = st.columns(4)
    for i, (value, label) in enumerate(metrics[4:]):
        with cols[i]:
            render_metric_card(value, label)

    st.markdown('<div class="section-title">Signature Capability Areas</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-caption">Identity first, capability proof next, detailed case studies after that.</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""
        <div class="focus-card" style="background-image:url('https://images.unsplash.com/photo-1505751172876-fa1923c5c528?auto=format&fit=crop&w=1200&q=85');">
            <div class="focus-inner">
                <div class="focus-title">Healthcare & Digital Health</div>
                <div class="focus-text">Smart Hospitals, patient journeys, clinical workflows, interoperability and KPI governance.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="focus-card" style="background-image:url('https://images.unsplash.com/photo-1579154341098-e4e158cc7f55?auto=format&fit=crop&w=1200&q=85');">
            <div class="focus-inner">
                <div class="focus-title">Life Sciences & Strategy</div>
                <div class="focus-text">Oncology market entry, commercial strategy, competitive benchmarking and financial modelling.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="focus-card" style="background-image:url('https://images.unsplash.com/photo-1552664730-d307ca884978?auto=format&fit=crop&w=1200&q=85');">
            <div class="focus-inner">
                <div class="focus-title">Transformation & Operations</div>
                <div class="focus-text">SAP transformation, digital trade, startup growth, workflow design and execution discipline.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Career Journey</div>', unsafe_allow_html=True)
    st.plotly_chart(make_career_journey_chart(), use_container_width=True)

    st.markdown('<div class="section-title">Portfolio Coverage</div>', unsafe_allow_html=True)
    st.plotly_chart(make_project_category_chart(), use_container_width=True)

def render_projects():
    st.markdown('<div class="section-title">Project Library</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-caption">A detailed case-study library across healthcare, pharma, AI, transformation, operations, fintech, turnaround and analytics.</div>', unsafe_allow_html=True)

    tier_filter = st.multiselect("Filter by project tier", sorted(set([p["tier"] for p in projects])), default=[])
    category_filter = st.multiselect("Filter by category", sorted(set([p["category"] for p in projects])), default=[])
    search_term = st.text_input("Search projects", placeholder="Try: healthcare, SAP, AI, oncology, fintech, turnaround, operations")

    filtered = projects
    if tier_filter:
        filtered = [p for p in filtered if p["tier"] in tier_filter]
    if category_filter:
        filtered = [p for p in filtered if p["category"] in category_filter]
    if search_term:
        s = search_term.lower()
        filtered = [
            p for p in filtered
            if s in p["title"].lower()
            or s in p["summary"].lower()
            or s in p["category"].lower()
            or s in p["context"].lower()
            or s in " ".join(p["frameworks"]).lower()
        ]

    st.write(f"Showing {len(filtered)} project(s).")

    for i in range(0, len(filtered), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            if i + j < len(filtered):
                with col:
                    render_project_card(filtered[i + j])

def render_experience():
    st.markdown('<div class="section-title">Experience Timeline</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-caption">A coherent professional story across healthcare, EdTech, entrepreneurship and global MBA project work.</div>', unsafe_allow_html=True)

    for item in experience:
        st.markdown(f"""
        <div class="timeline-card">
            <div class="timeline-title">{item["title"]}</div>
            <div class="timeline-meta">{item["period"]}</div>
            <div>{item["details"]}</div>
        </div>
        """, unsafe_allow_html=True)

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

def render_skills():
    st.markdown('<div class="section-title">Skills & Capability Map</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-caption">Grouped by capability area so recruiters can immediately understand where the portfolio fits.</div>', unsafe_allow_html=True)

    for category, items in skills.items():
        st.markdown(f"### {category}")
        render_badges(items, "badge-cyan")
        st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="section-title">Capability-to-Project Mapping</div>', unsafe_allow_html=True)
    mapping_data = []
    for p in projects:
        mapping_data.append({
            "Project": p["title"],
            "Tier": p["tier"],
            "Category": p["category"],
            "Frameworks": ", ".join(p["frameworks"]),
            "Tools": ", ".join(p["tools"])
        })
    st.dataframe(pd.DataFrame(mapping_data), use_container_width=True, hide_index=True)

def render_achievements():
    st.markdown('<div class="section-title">Achievements & Proof Points</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-caption">Quantified achievements across professional, academic, research and execution contexts.</div>', unsafe_allow_html=True)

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
        ("14+", "Portfolio projects across healthcare, strategy, operations, fintech, AI and analytics"),
        ("5+", "Volunteer and leadership experiences across public health and industry events"),
        ("3", "Core domains: healthcare, business strategy and execution")
    ]

    for i in range(0, len(achievement_items), 3):
        cols = st.columns(3)
        for j, col in enumerate(cols):
            if i + j < len(achievement_items):
                with col:
                    render_metric_card(achievement_items[i + j][0], achievement_items[i + j][1])

def render_volunteer():
    st.markdown('<div class="section-title">Volunteer Experience & Community Engagement</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-caption">Public health, student leadership, industry engagement and community outreach work.</div>', unsafe_allow_html=True)

    for i in range(0, len(volunteer_experience), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            if i + j < len(volunteer_experience):
                with col:
                    render_volunteer_card(volunteer_experience[i + j])

def render_contact():
    st.markdown('<div class="section-title">Contact</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-caption">Professional contact and portfolio access details.</div>', unsafe_allow_html=True)

    c1, c2 = st.columns([1.2, 1])

    with c1:
        st.markdown("""
        <div class="contact-card">
            <h3>Shalini Arun Prakash</h3>
            <p><b>Focus:</b> Healthcare Strategy · Digital Health · Life Sciences · Operations</p>
            <p><b>Location:</b> India</p>
            <p><b>Email:</b> shaliniarun23@gmail.com</p>
            <p><b>LinkedIn:</b> linkedin.com/in/shaliniarun</p>
            <br>
            <p><b>Professional Focus Areas</b></p>
        </div>
        """, unsafe_allow_html=True)
        render_badges(["Healthcare Strategy", "Digital Health Transformation", "Life Sciences Strategy", "Operations Excellence", "AI-Enabled Business Models", "Enterprise Transformation", "Market Research", "Stakeholder Management"], "badge-green")

    with c2:
        st.markdown("""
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
        """, unsafe_allow_html=True)

# ------------------------------------------------------------
# TOP NAVIGATION USING TABS
# ------------------------------------------------------------

st.markdown("""
<div style="padding: 0.9rem 0 1.2rem 0;">
    <div style="font-size: 1.65rem; font-weight: 950; color: #ffffff; text-transform: uppercase;">Shalini Arun Prakash</div>
    <div style="color:#a1a1aa; margin-top:0.25rem;">Healthcare Strategy · Digital Health · Life Sciences · Operations · AI-enabled Business Projects</div>
</div>
""", unsafe_allow_html=True)

tab_home, tab_projects, tab_experience, tab_skills, tab_achievements, tab_volunteer, tab_contact = st.tabs(
    ["Home", "Projects", "Experience", "Skills", "Achievements", "Volunteer Work", "Contact"]
)

with tab_home:
    render_home()

with tab_projects:
    render_projects()

with tab_experience:
    render_experience()

with tab_skills:
    render_skills()

with tab_achievements:
    render_achievements()

with tab_volunteer:
    render_volunteer()

with tab_contact:
    render_contact()

st.markdown("---")
st.markdown(
    """
    <div style="text-align:center; color:#a1a1aa; font-size:0.86rem;">
        Designed as a public-safe professional portfolio. Detailed reports and confidential documents available only on request.
    </div>
    """,
    unsafe_allow_html=True
)
