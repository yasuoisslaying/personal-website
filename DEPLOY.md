# Free Deployment Guide

## Option A — PythonAnywhere (recommended for portfolios)

**Why:** truly free, no cold starts, built for Flask. URL will be `yourname.pythonanywhere.com`.

### Steps
1. Sign up at <https://www.pythonanywhere.com> (Beginner = free).
2. **Dashboard → Files** — upload the whole project as a zip, or `git clone` from a Bash console.
3. **Dashboard → Consoles → Bash** — create a virtualenv:
   ```bash
   cd ~/portfolio
   python3.11 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
4. **Dashboard → Web → Add a new web app** → **Manual configuration** → Python 3.11.
5. In the web app config:
   - **Source code:** `/home/<your-user>/portfolio`
   - **Working directory:** `/home/<your-user>/portfolio`
   - **Virtualenv:** `/home/<your-user>/portfolio/.venv`
   - **WSGI configuration file** — open it and replace contents with:
     ```python
     import sys
     path = "/home/<your-user>/portfolio"
     if path not in sys.path:
         sys.path.insert(0, path)

     import os
     os.environ["ENVIRONMENT"] = "production"
     os.environ["SECRET_KEY"] = "paste-a-long-random-string-here"
     os.environ["ADMIN_USER"] = "admin"
     os.environ["ADMIN_PASSWORD_HASH"] = "paste-your-generated-hash-here"

     from app import create_app
     application = create_app()
     ```
6. Under **Static files**, add a mapping:
   - URL: `/static/`
   - Directory: `/home/<your-user>/portfolio/static/`
7. Click the green **Reload** button. Visit `https://<your-user>.pythonanywhere.com`.

> Note: SQLite at `instance/portfolio.db` works out of the box.

---

## Option B — Render

**Why:** modern UX, GitHub auto-deploy, custom domain. **Caveat:** free tier sleeps after 15 min idle (≈40s cold start).

### Steps
1. Push the repo to GitHub.
2. Sign up at <https://render.com>.
3. **New → Web Service** → connect the GitHub repo.
4. Settings:
   - **Runtime:** Python 3
   - **Build command:** `pip install -r requirements.txt`
   - **Start command:** `gunicorn "app:create_app()"`
   - **Environment variables:** add `ENVIRONMENT=production`, `SECRET_KEY`, `ADMIN_USER`, `ADMIN_PASSWORD_HASH`
5. Deploy. URL: `https://<your-app>.onrender.com`.

> **WARNING**: SQLite on Render's free tier is ephemeral — your database will be wiped out every time Render restarts the container or you deploy new code. Do NOT use Render with SQLite if you care about keeping your contact messages. Use a free PostgreSQL database instead (like Render's Postgres, Neon, or Supabase), or stick to PythonAnywhere.

---

## Option C — Fly.io

**Why:** no sleep, fast, custom domain, good free allowance. **Caveat:** needs a credit card and a Dockerfile.

1. Install `flyctl`: <https://fly.io/docs/hands-on/install-flyctl/>
2. `fly launch` in the project directory — accept the auto-generated Dockerfile.
3. `fly secrets set SECRET_KEY=... ADMIN_PASSWORD_HASH=...`
4. `fly deploy`

---

## Recommendation
For your case (student portfolio, low traffic, recruiter-facing), use **PythonAnywhere**. The custom-domain limitation matters less than the lack of cold starts.
