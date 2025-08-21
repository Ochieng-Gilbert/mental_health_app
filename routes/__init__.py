from flask import Blueprint

# === Import blueprints ===
from .auth_routes import auth_routes
from .user_routes import user_routes
from .chat import chat_routes   # ✅ corrected to match chat.py
from .feedback_routes import feedback_routes

# === Parent API blueprint ===
api = Blueprint("api", __name__)

# Register blueprints with prefixes
api.register_blueprint(auth_routes, url_prefix="/auth")
api.register_blueprint(user_routes, url_prefix="/users")
api.register_blueprint(chat_routes, url_prefix="/chat")
api.register_blueprint(feedback_routes, url_prefix="/feedback")
