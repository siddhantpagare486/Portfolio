import streamlit as st
import streamlit.components.v1 as components

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Siddhant Mahendra Pagare | Data Analyst & AI Automation Engineer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- CUSTOM DARK-MODE STYLING & ANIMATIONS ---
st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        html {
            scroll-behavior: smooth;
        }

        .stApp {
            background-color: #0b1120;
            color: #e2e8f0;
        }

        /* Hide default Streamlit chrome */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}

        /* Typography & Animated Gradient Shimmer */
        .gradient-text {
            background: linear-gradient(90deg, #818cf8, #22d3ee, #c084fc, #818cf8);
            background-size: 250% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 800;
            animation: shimmerText 5s linear infinite;
        }

        @keyframes shimmerText {
            to { background-position: 250% center; }
        }

        .section-title {
            font-size: 1.85rem;
            font-weight: 700;
            color: #f8fafc;
            margin-top: 2.5rem;
            margin-bottom: 1.2rem;
            border-left: 4px solid #38bdf8;
            padding-left: 0.75rem;
        }

        /* Cards */
        .card {
            background: #111827;
            border: 1px solid #1e293b;
            border-radius: 14px;
            padding: 1.4rem;
            margin-bottom: 1.1rem;
            transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
        }

        .card:hover {
            border-color: #38bdf8;
            transform: translateY(-5px);
            box-shadow: 0 12px 28px -8px rgba(56, 189, 248, 0.22);
        }

        .cert-card {
            background: #111827;
            border: 1px solid #1e293b;
            border-radius: 12px;
            padding: 1.15rem 1.25rem;
            margin-bottom: 0.9rem;
            display: block;
            text-decoration: none !important;
            transition: all 0.2s ease;
        }

        .cert-card:hover {
            border-color: #818cf8;
            background: #162033;
            transform: translateY(-3px);
            box-shadow: 0 10px 24px -8px rgba(129, 140, 248, 0.28);
        }

        .cert-title {
            color: #f8fafc;
            font-weight: 600;
            font-size: 1rem;
            margin-bottom: 0.25rem;
        }

        .cert-issuer {
            color: #94a3b8;
            font-size: 0.85rem;
        }

        .cert-link-hint {
            color: #38bdf8;
            font-size: 0.82rem;
            font-weight: 500;
            margin-top: 0.45rem;
            display: inline-block;
        }

        /* Skill & Tech Badges */
        .badge {
            display: inline-block;
            background: rgba(56, 189, 248, 0.12);
            color: #38bdf8;
            border: 1px solid rgba(56, 189, 248, 0.3);
            padding: 0.25rem 0.65rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 500;
            margin: 0.2rem 0.25rem 0.2rem 0;
            transition: transform 0.2s ease, background 0.2s ease, box-shadow 0.2s ease, opacity 0.35s ease;
        }

        .badge:hover {
            transform: translateY(-3px) scale(1.06);
            background: rgba(56, 189, 248, 0.24);
            box-shadow: 0 4px 12px rgba(56, 189, 248, 0.25);
        }

        .badge-indigo {
            background: rgba(129, 140, 248, 0.14);
            color: #a5b4fc;
            border: 1px solid rgba(129, 140, 248, 0.35);
        }

        /* Buttons */
        .btn-link {
            display: inline-block;
            background: #1e293b;
            color: #f8fafc !important;
            border: 1px solid #334155;
            padding: 0.48rem 0.95rem;
            border-radius: 8px;
            text-decoration: none !important;
            font-size: 0.85rem;
            font-weight: 500;
            margin-right: 0.5rem;
            margin-top: 0.6rem;
            transition: all 0.2s ease;
        }

        .btn-link:hover {
            background: #38bdf8;
            color: #0b1120 !important;
            border-color: #38bdf8;
        }

        .btn-primary {
            background: linear-gradient(90deg, #6366f1, #06b6d4);
            color: #ffffff !important;
            border: none;
            padding: 0.6rem 1.25rem;
            border-radius: 8px;
            text-decoration: none !important;
            font-size: 0.92rem;
            font-weight: 600;
            display: inline-block;
            margin-right: 0.6rem;
            margin-top: 0.5rem;
        }

        .btn-primary:hover {
            opacity: 0.92;
        }

        /* Timeline & Pulsing Dots */
        .timeline-item {
            border-left: 2px solid #334155;
            padding-left: 1.25rem;
            margin-left: 0.5rem;
            padding-bottom: 1.4rem;
            position: relative;
        }

        @keyframes dotPulse {
            0%, 100% { box-shadow: 0 0 0 0 rgba(56, 189, 248, 0.65); }
            50% { box-shadow: 0 0 0 7px rgba(56, 189, 248, 0); }
        }

        .timeline-dot {
            width: 12px;
            height: 12px;
            background: #38bdf8;
            border-radius: 50%;
            position: absolute;
            left: -7px;
            top: 4px;
            animation: dotPulse 2.4s infinite;
        }

        .muted {
            color: #94a3b8;
            font-size: 0.9rem;
        }

        /* Hero entrance animation */
        @keyframes fadeUpIn {
            from { opacity: 0; transform: translateY(24px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .hero-animate {
            animation: fadeUpIn 0.8s ease-out forwards;
        }

        /* --- ONE-TIME SCROLL REVEAL STATES --- */
        .anim-ready {
            transition: opacity 0.65s cubic-bezier(0.22, 1, 0.36, 1),
                        transform 0.65s cubic-bezier(0.22, 1, 0.36, 1),
                        border-color 0.2s ease,
                        box-shadow 0.2s ease !important;
        }

        .anim-fade-up {
            opacity: 0;
            transform: translateY(32px);
        }

        .anim-zoom {
            opacity: 0;
            transform: scale(0.84);
        }

        .anim-slide-right {
            opacity: 0;
            transform: translateX(36px);
        }

        .anim-slide-left {
            opacity: 0;
            transform: translateX(-32px);
        }

        .anim-flip-up {
            opacity: 0;
            transform: perspective(900px) rotateX(12deg) translateY(38px);
        }

        .badge-hidden {
            opacity: 0;
            transform: scale(0.6) translateY(10px);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- HERO SECTION ---
st.markdown(
    """
    <div class="hero-animate" style="padding: 2.5rem 0 1.5rem 0;">
        <p style="color:#38bdf8; font-weight:600; letter-spacing:1.2px; text-transform:uppercase; font-size:0.85rem; margin-bottom:0.4rem;">
            Portfolio
        </p>
        <h1 style="font-size: 3rem; line-height: 1.15; margin: 0 0 0.6rem 0; color: #f8fafc;">
            Hi, I'm <span class="gradient-text">Siddhant Mahendra Pagare</span>
        </h1>
        <h3 style="font-size: 1.35rem; font-weight: 500; color: #cbd5e1; margin: 0 0 1rem 0;">
            Data Analyst &amp; AI Automation Engineer | M.Tech, NIT Calicut
        </h3>
        <p style="max-width: 760px; color: #94a3b8; font-size: 1.02rem; line-height: 1.65;">
            Transforming raw operational, financial, and job-market datasets into interactive dashboards,
            predictive ML models, and automated GenAI workflows using Python, SQL, Power BI, and n8n.
        </p>
        <div style="margin-top: 1.2rem;">
            <a class="btn-primary" href="#featured-projects">View Projects</a>
            <a class="btn-link" href="#certifications">Certifications</a>
            <a class="btn-link" href="#get-in-touch">Get in Touch</a>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Quick Stats
c1, c2, c3, c4 = st.columns(4)
stats = [
    ("M.Tech", "NIT Calicut (2024)"),
    ("6+", "End-to-End Industry Projects"),
    ("100K+", "Row Data Records Modelled"),
    ("200+", "Students Mentored (TA)"),
]
for col, (val, label) in zip([c1, c2, c3, c4], stats):
    with col:
        st.markdown(
            f"""
            <div class="card" style="text-align:center; padding: 1rem;">
                <div style="font-size:1.6rem; font-weight:800; color:#38bdf8;">{val}</div>
                <div class="muted" style="font-size:0.85rem;">{label}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# --- ABOUT & CERTIFICATIONS ---
st.markdown('<div id="certifications" class="section-title">About &amp; Certifications</div>', unsafe_allow_html=True)

about_col, cert_col = st.columns([1, 1.35], gap="large")

with about_col:
    st.markdown(
        """
        <div class="card">
            <h4 style="color:#f8fafc; margin-top:0;">About Me</h4>
            <p style="color:#cbd5e1; line-height:1.7; font-size:0.95rem;">
                I am an M.Tech graduate in Electronics &amp; Communication Engineering from
                <strong>NIT Calicut</strong> with hands-on experience in data analytics, business intelligence,
                machine learning, and AI workflow automation.
            </p>
            <p style="color:#cbd5e1; line-height:1.7; font-size:0.95rem;">
                From building executive Power BI dashboards and statistical EDA pipelines to orchestrating
                real-time logistics reporting and LLM-powered screening systems in n8n and Streamlit,
                I focus on turning complex data into clear, automated decisions.
            </p>
            <p class="muted" style="margin-bottom:0;">📍 Pune, Maharashtra, India</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with cert_col:
    certifications = [
        (
            "Advanced Certification in Data Analytics & Gen AI Engineering",
            "FutureSkills Prime • Sep 2026",
            "https://fsp-assessment-certificates.s3.ap-southeast-1.amazonaws.com/%27/s3/buckets/fsp-assessment-certificates%27/Siddhant%2BMahendra%2BPagare_166340194.pdf",
        ),
        (
            "Data Analytics and Business Intelligence",
            "AlmaBetter • Mar 2026",
            "https://verified.sertifier.com/en/verify/44329719478180/?ref=email",
        ),
        (
            "Full Stack Data Science and Artificial Intelligence",
            "AlmaBetter",
            "https://media.almagrow.in/p/certs/certificates/dev/05fcb9c4-fbf5-4d59-a4a4-448a8cd42043.pdf?Expires=1799400552&KeyName=media1&Signature=AciToxEKaA0HXWOuJwvFp4giyJo=",
        ),
        (
            "Applied Professional Certification in ML Engineering",
            "AlmaBetter",
            "https://media.almagrow.in/p/certs/certificates/dev/7539e32f-148e-4575-add8-985b1c6fa586.pdf?Expires=1799400552&KeyName=media1&Signature=mLRwsy_7kjtguD2NkwwLcam5C4M=",
        ),
        (
            "Applied Professional Certification in Data Science & Agentic AI",
            "AlmaBetter",
            "https://media.almagrow.in/p/certs/certificates/dev/05ba989e-be36-4740-8412-228895a424d1.pdf?Expires=1799400552&KeyName=media1&Signature=4kZM6v8oLJBGtBM-JY3-cYNnotI=",
        ),
    ]

    for title, issuer, url in certifications:
        st.markdown(
            f"""
            <a class="cert-card" href="{url}" target="_blank">
                <div class="cert-title">🏅 {title}</div>
                <div class="cert-issuer">{issuer}</div>
                <span class="cert-link-hint">View Certificate ↗</span>
            </a>
            """,
            unsafe_allow_html=True,
        )

# --- TECHNICAL SKILLS ---
st.markdown('<div class="section-title">Technical Skills</div>', unsafe_allow_html=True)

s1, s2, s3 = st.columns(3)
skill_groups = [
    (
        "Programming, Data & ML",
        ["Python", "Pandas", "NumPy", "Matplotlib", "Seaborn", "NLTK", "Scikit-Learn", "SQL", "PostgreSQL", "MySQL", "SQLite", "Hypothesis Testing"],
    ),
    (
        "BI & Spreadsheets",
        ["Power BI", "DAX", "Power Query M", "Tableau", "Advanced Excel", "Pivot Tables", "XLOOKUP / VLOOKUP", "INDEX/MATCH", "VBA"],
    ),
    (
        "AI & Workflow Automation",
        ["n8n (Self-Hosted)", "Google Gemini API", "LangChain", "RAG", "Streamlit", "Prompt Engineering", "Google Colab", "Agentic AI"],
    ),
]

for col, (group_name, items) in zip([s1, s2, s3], skill_groups):
    badges_html = "".join([f'<span class="badge">{item}</span>' for item in items])
    with col:
        st.markdown(
            f"""
            <div class="card" style="min-height: 190px;">
                <h4 style="color:#f8fafc; margin-top:0; margin-bottom:0.85rem;">{group_name}</h4>
                <div>{badges_html}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# --- FEATURED PROJECTS ---
st.markdown('<div id="featured-projects" class="section-title">Featured Projects</div>', unsafe_allow_html=True)

projects = [
    {
        "title": "Salary Analysis & Prediction (Glassdoor Job Data)",
        "category": "AI & ML",
        "description": (
            "End-to-end salary analysis and machine learning prediction on Glassdoor job listings to identify key "
            "compensation drivers such as tech skills, company sector, and company size. Covers salary parsing, "
            "NLP preprocessing on job descriptions, EDA, and hypothesis testing (confirming Python skills correlate "
            "significantly with higher salaries while company ratings do not). Evaluated Linear Regression, Decision "
            "Tree, and Random Forest using RMSE, MAE, and R²—with Random Forest achieving the top R² score of 0.58."
        ),
        "skills": ["Python", "Google Colab", "NLP", "Hypothesis Testing", "Random Forest", "Decision Tree", "Linear Regression"],
        "links": [
            ("🎥 Project Walkthrough", "https://drive.google.com/file/d/16I5r9jaMNjvLTtyCs-P-rDODJ6cY0nLe/view?usp=sharing"),
        ],
    },
    {
        "title": "Manufacturing: Integrated Operations Analysis & Automation",
        "category": "AI & n8n",
        "description": (
            "Built an integrated operations analytics and automated reporting pipeline combining SQL, Excel, Power BI, "
            "and n8n workflows to deliver daily logistics reports and automate shipment issue analysis."
        ),
        "skills": ["SQL", "Excel", "Power BI", "n8n Automation"],
        "links": [
            ("💻 GitHub: Daily Logistics Report", "https://github.com/siddhantpagare486/Daily-Logistic-Report-n8n-"),
            ("💻 GitHub: Shipment Issue Analyzer", "https://github.com/siddhantpagare486/n8n-Shipment-Issue-Analyzer"),
        ],
    },
    {
        "title": "Operations: Shipment Insights & Performance Dashboard",
        "category": "Power BI",
        "description": (
            "Interactive Power BI dashboard tracking 1,000+ shipments to monitor on-time delivery KPIs, carrier "
            "performance, cost efficiency, and operational bottlenecks."
        ),
        "skills": ["Power BI", "DAX", "Power Query M", "Data Modeling"],
        "links": [
            ("📊 Project Presentation (PPT)", "https://docs.google.com/presentation/d/1fHVOWUyM9BpIU-XKTEH9EZ8DHLc1Qr_0/edit?usp=sharing&ouid=116022685105936121122&rtpof=true&sd=true"),
        ],
    },
    {
        "title": "Financial Insights Interactive Dashboard",
        "category": "Power BI",
        "description": (
            "Interactive executive Power BI dashboard built for financial performance monitoring, featuring "
            "dynamic DAX KPIs, clean data modeling, drill-through views, and intuitive visual hierarchy."
        ),
        "skills": ["Power BI", "DAX", "Power Query M", "Data Modeling", "UI/UX Dashboard Design"],
        "links": [
            ("🎥 Project Walkthrough", "https://drive.google.com/file/d/1jSjXm6Zwd_eU8SC4bnQsjFKM28lZ25T3/view?usp=sharing"),
        ],
    },
    {
        "title": "Finance: Credit Risk Analysis (Paisabazaar EDA)",
        "category": "Python EDA",
        "description": (
            "Comprehensive Exploratory Data Analysis in Python across 1,000+ customer financial records to uncover "
            "credit score drivers, default risk indicators, and actionable lending segments."
        ),
        "skills": ["Python", "Pandas", "NumPy", "Matplotlib", "Seaborn"],
        "links": [
            ("🎥 Project Walkthrough", "https://drive.google.com/file/d/1zrbYSwOXLXJmbjVgkOHwcxTtsL2qMO2q/view?usp=sharing"),
        ],
    },
    {
        "title": "AI Document Orchestrator (Resume Screening Workflow)",
        "category": "AI & n8n",
        "description": (
            "Automated AI resume-screening workflow integrating Python, Streamlit, Google Gemini 1.5 Flash, and "
            "n8n webhooks to parse resumes, evaluate candidate fit against job descriptions, and route results."
        ),
        "skills": ["Python", "Streamlit", "Gemini 1.5 Flash", "n8n Webhooks", "Prompt Engineering"],
        "links": [
            ("🎥 Project Walkthrough", "https://drive.google.com/file/d/1EQqdzYKUIaFYHSvil-J4MkWf0InP7HMw/view?usp=sharing"),
            ("💻 GitHub Profile", "https://github.com/siddhantpagare486"),
        ],
    },
]

selected_category = st.radio(
    "Filter projects by category:",
    ["All", "AI & ML", "AI & n8n", "Power BI", "Python EDA"],
    horizontal=True,
    label_visibility="collapsed",
)

filtered_projects = (
    projects if selected_category == "All" else [p for p in projects if p["category"] == selected_category]
)

for idx in range(0, len(filtered_projects), 2):
    cols = st.columns(2, gap="medium")
    for col, proj in zip(cols, filtered_projects[idx : idx + 2]):
        skills_html = "".join([f'<span class="badge badge-indigo">{s}</span>' for s in proj["skills"]])
        links_html = "".join(
            [f'<a class="btn-link" href="{url}" target="_blank">{label}</a>' for label, url in proj["links"]]
        )
        with col:
            st.markdown(
                f"""
                <div class="card" style="min-height: 290px; display:flex; flex-direction:column; justify-content:space-between;">
                    <div>
                        <span class="badge" style="margin-bottom:0.6rem;">{proj["category"]}</span>
                        <h4 style="color:#f8fafc; margin: 0.2rem 0 0.6rem 0;">{proj["title"]}</h4>
                        <p style="color:#cbd5e1; font-size:0.92rem; line-height:1.6;">{proj["description"]}</p>
                    </div>
                    <div>
                        <div style="margin-top:0.5rem;">{skills_html}</div>
                        <div style="margin-top:0.4rem;">{links_html}</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

# --- EXPERIENCE & EDUCATION ---
st.markdown('<div class="section-title">Experience &amp; Education</div>', unsafe_allow_html=True)

exp_col, edu_col = st.columns(2, gap="large")

with exp_col:
    st.markdown(
        """
        <div class="card">
            <h4 style="color:#38bdf8; margin-top:0; margin-bottom:1.1rem;">Experience</h4>
            <div class="timeline-item">
                <div class="timeline-dot"></div>
                <strong style="color:#f8fafc;">Data Analyst Trainee — AlmaBetter</strong>
                <div class="muted">March 2025 – Present</div>
                <p style="color:#cbd5e1; font-size:0.9rem; margin-top:0.4rem;">
                    Built production-grade analytics dashboards, Python EDA &amp; ML models, SQL reporting pipelines,
                    and n8n + GenAI automation workflows across finance, operations, and HR domains.
                </p>
            </div>
            <div class="timeline-item" style="padding-bottom:0;">
                <div class="timeline-dot"></div>
                <strong style="color:#f8fafc;">Teaching Assistant — NIT Calicut</strong>
                <div class="muted">August 2022 – August 2024</div>
                <p style="color:#cbd5e1; font-size:0.9rem; margin-top:0.4rem; margin-bottom:0;">
                    Coordinated academic projects, prepared assessments, graded exams, and managed academic records
                    for 200+ engineering students.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with edu_col:
    st.markdown(
        """
        <div class="card">
            <h4 style="color:#38bdf8; margin-top:0; margin-bottom:1.1rem;">Education</h4>
            <div class="timeline-item">
                <div class="timeline-dot"></div>
                <strong style="color:#f8fafc;">M.Tech — Electronics &amp; Communication Engineering</strong>
                <div class="muted">National Institute of Technology (NIT), Calicut • 2024</div>
            </div>
            <div class="timeline-item" style="padding-bottom:0;">
                <div class="timeline-dot"></div>
                <strong style="color:#f8fafc;">B.E. — Electronics &amp; Telecommunication</strong>
                <div class="muted">Pravara Rural Engineering College (SPPU) • 2020</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# --- GET IN TOUCH ---
st.markdown('<div id="get-in-touch" class="section-title">Get in Touch</div>', unsafe_allow_html=True)

contact_info_col, contact_form_col = st.columns([1, 1.3], gap="large")

with contact_info_col:
    st.markdown(
        """
        <div class="card">
            <h4 style="color:#f8fafc; margin-top:0;">Let's Connect</h4>
            <p style="color:#cbd5e1; font-size:0.95rem; line-height:1.65;">
                Feel free to reach out for collaborations, analytics projects, or opportunities.
            </p>
            <p class="muted">📍 Pune, Maharashtra, India</p>
            <p class="muted">✉️ siddhantpagare913@gmail.com</p>
            <div style="margin-top: 1rem;">
                <a class="btn-link" href="https://www.linkedin.com/in/siddhant-pagare-68b85822a/" target="_blank">🔗 LinkedIn Profile</a>
                <a class="btn-link" href="https://github.com/siddhantpagare486" target="_blank">💻 GitHub</a>
                <a class="btn-primary" href="https://mail.google.com/mail/?view=cm&fs=1&to=siddhantpagare913@gmail.com" target="_blank">✉️ Email Me (Gmail)</a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with contact_form_col:
    st.markdown(
        """
        <div class="card">
            <h4 style="color:#f8fafc; margin-top:0; margin-bottom:1rem;">Send a Message</h4>
            <form action="https://formsubmit.co/siddhantpagare913@gmail.com" method="POST" target="_blank">
                <input type="hidden" name="_subject" value="New Portfolio Message!">
                <input type="hidden" name="_captcha" value="false">
                <label style="color:#cbd5e1; font-size:0.88rem; display:block; margin-bottom:0.3rem;">Your Name</label>
                <input type="text" name="name" placeholder="Jane Doe" required
                    style="width:100%; padding:0.65rem; margin-bottom:0.9rem; background:#0b1120; color:#f8fafc; border:1px solid #334155; border-radius:8px; box-sizing:border-box;">
                <label style="color:#cbd5e1; font-size:0.88rem; display:block; margin-bottom:0.3rem;">Your Email</label>
                <input type="email" name="email" placeholder="jane@example.com" required
                    style="width:100%; padding:0.65rem; margin-bottom:0.9rem; background:#0b1120; color:#f8fafc; border:1px solid #334155; border-radius:8px; box-sizing:border-box;">
                <label style="color:#cbd5e1; font-size:0.88rem; display:block; margin-bottom:0.3rem;">Message</label>
                <textarea name="message" rows="4" placeholder="Write your message here..." required
                    style="width:100%; padding:0.65rem; margin-bottom:1rem; background:#0b1120; color:#f8fafc; border:1px solid #334155; border-radius:8px; box-sizing:border-box; font-family:Inter, sans-serif;"></textarea>
                <button type="submit"
                    style="width:100%; padding:0.7rem; background:linear-gradient(90deg, #6366f1, #06b6d4); color:#ffffff; border:none; border-radius:8px; font-weight:600; font-size:0.95rem; cursor:pointer;">
                    Send Message
                </button>
            </form>
        </div>
        """,
        unsafe_allow_html=True,
    )

# --- FOOTER ---
st.markdown(
    """
    <div style="text-align:center; color:#64748b; font-size:0.85rem; margin-top:3rem; padding:1.5rem 0; border-top:1px solid #1e293b;">
        © 2027 Siddhant Mahendra Pagare • Built with Python &amp; Streamlit
    </div>
    """,
    unsafe_allow_html=True,
)

# --- SECTION-SPECIFIC ONE-TIME SCROLL ANIMATIONS ---
components.html(
    """
    <script>
        setTimeout(() => {
            const parentDoc = window.parent.document;

            function setupReveal(selector, hiddenClass, staggerMs = 80) {
                const elements = parentDoc.querySelectorAll(selector);
                const observer = new IntersectionObserver((entries) => {
                    entries.forEach((entry) => {
                        if (entry.isIntersecting) {
                            const el = entry.target;
                            el.classList.remove(hiddenClass);

                            // Stagger individual badges inside Technical Skills cards
                            const badges = el.querySelectorAll('.badge-hidden');
                            badges.forEach((b, idx) => {
                                setTimeout(() => b.classList.remove('badge-hidden'), 120 + idx * 45);
                            });

                            // Clean up animation lock so hover effects stay snappy
                            setTimeout(() => {
                                el.style.transitionDelay = '0ms';
                                el.classList.remove('anim-ready');
                            }, 850);

                            observer.unobserve(el); // Play only once
                        }
                    });
                }, { threshold: 0.12, rootMargin: '0px 0px -25px 0px' });

                elements.forEach((el, index) => {
                    const rect = el.getBoundingClientRect();
                    if (rect.top > window.parent.innerHeight * 0.92) {
                        el.classList.add('anim-ready', hiddenClass);
                        el.style.transitionDelay = `${(index % 4) * staggerMs}ms`;

                        // Pre-hide badges inside skill cards
                        if (el.style.minHeight === '190px') {
                            el.querySelectorAll('.badge').forEach((b) => b.classList.add('badge-hidden'));
                        }
                        observer.observe(el);
                    }
                });
            }

            // Apply a distinct animation to each block type
            setupReveal('.section-title', 'anim-slide-left', 0);
            setupReveal('.card[style*="text-align:center"]', 'anim-zoom', 90);
            setupReveal('.cert-card', 'anim-slide-right', 80);
            setupReveal('.card[style*="min-height: 190px"]', 'anim-fade-up', 100);
            setupReveal('.card[style*="min-height: 290px"]', 'anim-flip-up', 110);
            setupReveal('.timeline-item', 'anim-slide-left', 100);
            setupReveal('.card:not([style*="text-align:center"]):not([style*="min-height"])', 'anim-fade-up', 80);
        }, 150);
    </script>
    """,
    height=0,
)
