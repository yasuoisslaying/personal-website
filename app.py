import os
import re
import hmac
from functools import wraps
from pathlib import Path

from flask import (
    Flask,
    Response,
    flash,
    redirect,
    render_template,
    request,
    send_from_directory,
    url_for,
)

from config import Config, BASE_DIR
from models import ContactMessage, db
from sqlalchemy.exc import SQLAlchemyError
from data import education, experience, projects, skills, certifications, summary
from flask_wtf.csrf import CSRFProtect
from dotenv import load_dotenv
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_talisman import Talisman
from flask_migrate import Migrate
from werkzeug.security import check_password_hash
from forms import ContactForm

load_dotenv()

csrf = CSRFProtect()
limiter = Limiter(key_func=get_remote_address)


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)

    (BASE_DIR / "instance").mkdir(exist_ok=True)

    db.init_app(app)
    csrf.init_app(app)
    limiter.init_app(app)
    
    # Initialize Migrations
    Migrate(app, db)
    
    # Security headers (only force HTTPS in production to avoid breaking local dev)
    is_prod = app.config.get("ENVIRONMENT") == "production"
    Talisman(app, force_https=is_prod, content_security_policy=None)

    register_routes(app)
    return app


def register_routes(app: Flask) -> None:
    owner = app.config["OWNER"]

    @app.route("/", methods=["GET", "POST"])
    def index():
        form = ContactForm()
        return render_template(
            "index.html",
            owner=owner,
            summary=summary,
            education=education,
            experience=experience,
            projects=projects,
            skills=skills,
            certifications=certifications,
            form=form,
        )

    @app.route("/contact", methods=["POST"])
    @limiter.limit("5 per minute")
    def contact():
        form = ContactForm()
        if form.validate_on_submit():
            try:
                msg = ContactMessage(
                    name=form.name.data.strip(), 
                    email=form.email.data.strip(), 
                    subject=form.subject.data.strip() if form.subject.data else None, 
                    message=form.message.data.strip(),
                )
                db.session.add(msg)
                db.session.commit()
                flash("Thanks — your message has been received. I'll get back to you soon.", "success")
            except SQLAlchemyError:
                db.session.rollback()
                flash("An error occurred while saving your message. Please try again later.", "error")
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    flash(f"{error}", "error")

        return redirect(url_for("index") + "#contact")

    @app.route("/cv")
    def download_cv():
        return send_from_directory(
            BASE_DIR / "static" / "cv",
            "Mostafa_Yasser_AbouZeid_CV.pdf",
            as_attachment=True,
        )

    def check_admin(auth) -> bool:
        if not auth or not auth.username or not auth.password:
            return False
        return (
            hmac.compare_digest(auth.username, app.config["ADMIN_USER"])
            and check_password_hash(app.config["ADMIN_PASSWORD_HASH"], auth.password)
        )

    def requires_auth(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            auth = request.authorization
            if not check_admin(auth):
                return Response(
                    "Authentication required",
                    401,
                    {"WWW-Authenticate": 'Basic realm="Admin"'},
                )
            return f(*args, **kwargs)
        return decorated

    @app.route("/admin/messages")
    @limiter.limit("10 per minute")
    @requires_auth
    def admin_messages():
        messages = ContactMessage.query.order_by(ContactMessage.created_at.desc()).all()
        return render_template("admin_messages.html", messages=messages, owner=owner)


if __name__ == "__main__":
    app = create_app()
    debug_mode = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(debug=debug_mode, host="127.0.0.1", port=5000)
