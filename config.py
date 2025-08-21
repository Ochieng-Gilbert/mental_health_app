import os
import re


class Config:
    """
    Base configuration class for the Flask application.
    Contains default settings for all environments.
    """

    # =========================
    # Database Configuration
    # =========================
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:12345678@localhost:5432/mental_health_db"
    )

    # Normalize Heroku-style 'postgres://' to 'postgresql://'
    if SQLALCHEMY_DATABASE_URI.startswith("postgres://"):
        SQLALCHEMY_DATABASE_URI = re.sub(
            r"^postgres://",
            "postgresql://",
            SQLALCHEMY_DATABASE_URI
        )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # =========================
    # Security Keys
    # =========================
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "Ochieng.6251")
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "fallback-secret-key")

    # =========================
    # CORS Configuration
    # =========================
    # Default allows all origins — override in production
    CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*")

    # =========================
    # Other Settings
    # =========================
    DEBUG = os.getenv("FLASK_DEBUG", "1") == "1"
    TESTING = False


class DevelopmentConfig(Config):
    """Settings for local development."""
    DEBUG = True
    TESTING = True


class ProductionConfig(Config):
    """Settings for production deployment."""
    DEBUG = False
    TESTING = False
    # In production, restrict CORS and require secure cookies
    SESSION_COOKIE_SECURE = True
    REMEMBER_COOKIE_SECURE = True
