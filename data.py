education = [
    {
        "school": "Nile University",
        "degree": "B.Sc. in Computer Engineering",
        "period": "Senior Year — Expected Graduation 2027",
        "details": (
            "Relevant coursework: Databases, Data Analysis, Operating Systems, "
            "Computer Architecture, Computer Networks, Data Structures, "
            "Software Engineering, Programming (Python, C, C++)."
        ),
    },
]

experience = [
    {
        "role": "Software Engineering Intern",
        "company": "ENPPI — Engineering for the Petroleum & Process Industries",
        "period": "Summer 2025",
        "summary": "One-month internship in a major oil & gas engineering company.",
        "highlights": [
            "Gained hands-on exposure to the full software engineering lifecycle in a large industrial enterprise.",
            "Studied real-world software use cases supporting engineering and operational workflows in the oil sector.",
            "Bridged academic theory and professional practice by observing how enterprise software is planned, built, deployed, and maintained in production.",
        ],
    },
]

projects = [
    {
        "title": "Human Behavioral Digital Twin",
        "subtitle": "Graduation Project — 2025–2026",
        "tagline": "Edge-deployed elderly-monitoring system with a personalized behavioral digital twin.",
        "highlights": [
            "Offline, privacy-preserving home-monitoring system that detects falls and prolonged inactivity in real time — no internet required.",
            "AI pipeline on NVIDIA Jetson Orin NX: RTSP camera streams → YOLOv8-nano person detection → MediaPipe Holistic (33 landmarks) → feature extraction → Bidirectional LSTM behavioral twin → anomaly scoring.",
            "Two-phase system: 14-day passive learning of the resident's routine, then active monitoring that flags deviations from the personal baseline.",
            "Multi-modal sensors (Wyze Cam v3, PIR, DHT22, magnetic door contacts), SQLite event log, and a SIM800L GSM module for SMS alerts during outages.",
            "FastAPI dashboard for live monitoring; targets: fall-detection F1 > 0.88, end-to-end alert latency < 2s, per-frame inference < 100ms.",
        ],
        "tech": [
            "Python", "PyTorch", "YOLOv8", "MediaPipe",
            "SQLite", "MQTT", "FastAPI", "GStreamer", "Jetson Orin NX",
        ],
        "featured": True,
        "repo": "",
        "demo": "",
    },
    {
        "title": "Diabetes Prediction & Analysis",
        "subtitle": "Academic Project",
        "tagline": "End-to-end data analysis and machine-learning pipeline.",
        "highlights": [
            "Full exploratory data analysis of a sugar-diabetes dataset: cleaning, feature distributions, correlations, risk-factor visualization.",
            "Engineered features and trained classification models to predict diabetes likelihood, evaluated with accuracy, precision, recall, and F1-score.",
        ],
        "tech": ["Python", "Pandas", "NumPy", "Matplotlib", "Seaborn", "Scikit-learn"],
        "featured": False,
        "repo": "",
        "demo": "",
    },
    {
        "title": "E-Commerce Database Design",
        "subtitle": "Databases Course Project",
        "tagline": "Full relational database for an e-commerce platform.",
        "highlights": [
            "Designed ER diagram, normalized schema (3NF), and table definitions for customers, products, orders, payments, and inventory.",
            "Implemented the schema in SQL and wrote complex queries, joins, views, and stored procedures for realistic use cases (order history, sales reports, stock tracking).",
        ],
        "tech": ["SQL", "MySQL", "ER Modeling"],
        "featured": False,
        "repo": "",
        "demo": "",
    },
]

skills = [
    {
        "category": "Programming",
        "items": ["Python", "SQL", "C", "C++"],
    },
    {
        "category": "Data & Databases",
        "items": [
            "Relational design", "ER modeling", "Normalization (3NF)",
            "Complex SQL", "Data cleaning", "EDA",
        ],
    },
    {
        "category": "Data Analysis & ML",
        "items": ["Pandas", "NumPy", "Matplotlib", "Seaborn", "Scikit-learn", "Classification"],
    },
    {
        "category": "Computer Engineering",
        "items": [
            "Operating systems", "Computer architecture",
            "Computer networks", "Data structures & algorithms",
        ],
    },
    {
        "category": "Software Engineering",
        "items": ["SDLC", "Design patterns", "Modular design", "Git / GitHub"],
    },
    {
        "category": "AI Tools",
        "items": ["Responsible use of modern AI assistants as a multiplier"],
    },
]

certifications = [
    {"title": "Introduction to Data Engineering", "issuer": "IBM / Coursera", "url": ""},
    {"title": "Python for Data Science, AI & Development", "issuer": "IBM / Coursera", "url": ""},
    {"title": "Python Project for Data Engineering", "issuer": "IBM / Coursera", "url": ""},
]

summary = (
    "Senior Computer Engineering student at Nile University seeking a data "
    "engineering internship. Strong foundation in Python, SQL, and database "
    "design, complemented by coursework in data analysis, operating systems, "
    "computer architecture, and computer networks. Experienced in the full "
    "software development lifecycle and design patterns through both academic "
    "projects and a professional internship. I leverage AI tools to accelerate "
    "learning and output without substituting for genuine problem-solving."
)
