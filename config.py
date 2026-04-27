import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


class Config:
    ENVIRONMENT = os.environ.get("ENVIRONMENT", "development")

    SECRET_KEY = os.environ.get("SECRET_KEY")
    if not SECRET_KEY:
        if ENVIRONMENT == "production":
            raise ValueError("SECRET_KEY environment variable is not set!")
        SECRET_KEY = "dev-change-me-in-production"

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        f"sqlite:///{BASE_DIR / 'instance' / 'portfolio.db'}",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    OWNER = {
        "name": "Mostafa Yasser AbouZeid",
        "tagline": "Computer Engineering Student | Aspiring Data Engineer",
        "email": "my65290@gmail.com",
        "linkedin": "",
        "github": "",
        "location": "Cairo, Egypt",
    }

    ADMIN_USER = os.environ.get("ADMIN_USER", "admin")
    ADMIN_PASSWORD_HASH = os.environ.get("ADMIN_PASSWORD_HASH")
    if not ADMIN_PASSWORD_HASH:
        if ENVIRONMENT == "production":
            raise ValueError("ADMIN_PASSWORD_HASH environment variable is not set!")
        from werkzeug.security import generate_password_hash
        ADMIN_PASSWORD_HASH = generate_password_hash("change-me")
