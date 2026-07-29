"""
MindBridge AI — Flask application entry point.
All configuration is loaded from the .env file via python-dotenv.
"""

from __future__ import annotations

import os
import logging
from datetime import timedelta

from dotenv import load_dotenv

# Load .env before anything else
load_dotenv()

from flask import Flask
from flask_session import Session

from routes.main import main_bp
from routes.chat import chat_bp
from routes.wellness import wellness_bp
from routes.profile import profile_bp
from routes.admin import admin_bp

# ──────────────────────────────────────────────────────────────────────────────
# Logging
# ──────────────────────────────────────────────────────────────────────────────

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
)
logger = logging.getLogger(__name__)


# ──────────────────────────────────────────────────────────────────────────────
# Application factory
# ──────────────────────────────────────────────────────────────────────────────

def create_app() -> Flask:
    app = Flask(__name__, template_folder="templates", static_folder="static")

    # ── Core config ──────────────────────────────────────────────────────────
    app.config["SECRET_KEY"] = os.environ.get(
        "FLASK_SECRET_KEY", "change-me-in-production"
    )
    app.config["SESSION_TYPE"] = "filesystem"
    app.config["SESSION_PERMANENT"] = True
    app.config["SESSION_FILE_DIR"] = os.path.join(os.path.dirname(__file__), ".flask_sessions")
    app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(
        minutes=int(os.environ.get("SESSION_LIFETIME_MINUTES", 120))
    )
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    os.makedirs(app.config["SESSION_FILE_DIR"], exist_ok=True)

    # ── Flask-Session ─────────────────────────────────────────────────────────
    Session(app)

    # ── Blueprints ────────────────────────────────────────────────────────────
    app.register_blueprint(main_bp)
    app.register_blueprint(chat_bp, url_prefix="/chat")
    app.register_blueprint(wellness_bp, url_prefix="/wellness")
    app.register_blueprint(profile_bp, url_prefix="/profile")
    app.register_blueprint(admin_bp, url_prefix="/admin")

    logger.info(
        "MindBridge AI started. watsonx model: %s",
        os.environ.get("IBM_WATSONX_URL", "not set"),
    )
    return app


app = create_app()

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=os.environ.get("FLASK_DEBUG", "False").lower() == "true",
    )
