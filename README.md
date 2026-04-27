# Mostafa Yasser AbouZeid — Portfolio

Personal portfolio website built with Flask. Single-page, dark theme, responsive.

## Stack
- Flask 3 + Jinja2 + Flask-SQLAlchemy
- SQLite (auto-created in `instance/`)
- Vanilla CSS + JS, Inter / JetBrains Mono fonts

## Features
- Hero, About, Education, Experience, Projects, Skills, Certifications, Contact
- Working contact form → saves to SQLite
- Admin page (basic auth) at `/admin/messages` to view submissions
- Downloadable CV at `/cv`
- Responsive (mobile nav, fluid typography)

## Run locally

```bash
# 1. Create a virtual environment
python -m venv .venv

# 2. Activate it
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Windows (Git Bash):
source .venv/Scripts/activate
# macOS / Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) Set environment variables
cp .env.example .env
# Edit .env with a real SECRET_KEY and admin password

# 5. Run
python app.py
```

Open <http://127.0.0.1:5000> in your browser.

Admin page: <http://127.0.0.1:5000/admin/messages>
(default: `admin` / `change-me` — override via `ADMIN_USER` / `ADMIN_PASSWORD` env vars)

## Project structure

```
.
├── app.py                 # Flask app + routes
├── config.py              # Config (env-aware)
├── models.py              # SQLAlchemy ContactMessage model
├── requirements.txt
├── templates/
│   ├── base.html
│   ├── index.html         # Single-page portfolio
│   └── admin_messages.html
├── static/
│   ├── css/style.css
│   ├── js/main.js
│   └── cv/Mostafa_Yasser_AbouZeid_CV.pdf
└── instance/
    └── portfolio.db       # SQLite (auto-created)
```

## Deployment

See [DEPLOY.md](DEPLOY.md) for free deployment options (PythonAnywhere recommended).
