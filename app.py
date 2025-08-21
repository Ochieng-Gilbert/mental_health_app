from flask import Flask, render_template, request, redirect, url_for, flash
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate
from flask_cors import CORS
import os

# === Local Imports ===
from config import Config
from models import db, User, Feedback, EmotionLog
from routes.auth_routes import auth_routes
from routes.user_routes import user_routes
from routes.chat_routes import chat_routes
from routes.page_routes import page_routes  # ✅ frontend pages

# ========================
# Flask App Initialization
# ========================
app = Flask(__name__)
app.config.from_object(Config)

# === Extensions ===
db.init_app(app)
migrate = Migrate(app, db)
jwt = JWTManager(app)
CORS(app)

# ========================
# CLI Commands
# ========================
@app.cli.command("create-db")
def create_db():
    """Create database tables."""
    with app.app_context():
        db.create_all()
        print("✅ Database tables created!")

# ========================
# Register Blueprints
# ========================
# Frontend routes
app.register_blueprint(page_routes)

# API routes (all under /api/*)
app.register_blueprint(auth_routes, url_prefix="/api/auth")
app.register_blueprint(user_routes, url_prefix="/api/users")
app.register_blueprint(chat_routes, url_prefix="/api/chat")

# ========================
# Frontend Routes
# ========================
@app.route('/')
@app.route('/index')
def home():
    """Render the home page."""
    return render_template('index.html')

@app.route('/feedback', methods=['GET'])
def feedback_page():
    """Render feedback form page."""
    return render_template('feedback.html')

@app.route('/register', methods=['GET'])
def register_page():
    """Render the registration page (frontend)."""
    return render_template('register.html')

@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    """Handle form submission for feedback."""
    user_id = request.form.get("user_id")
    feedback_text = request.form.get("feedback")

    if not feedback_text:
        flash("⚠️ Feedback message cannot be empty!", "warning")
        return redirect(url_for('feedback_page'))

    try:
        new_feedback = Feedback(user_id=user_id, message=feedback_text)
        db.session.add(new_feedback)
        db.session.commit()
        flash("✅ Feedback submitted successfully!", "success")
    except Exception as e:
        db.session.rollback()
        flash(f"❌ Error submitting feedback: {str(e)}", "danger")

    return redirect(url_for('feedback_page'))

# ========================
# Error Handlers
# ========================
@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404

@app.errorhandler(500)
def server_error(e):
    return render_template("500.html"), 500

# ========================
# Utility Routes
# ========================
@app.route('/favicon.ico')
def favicon():
    return '', 204

# ========================
# Run the App
# ========================
if __name__ == "__main__":
    try:
        with app.app_context():
            db.create_all()  # ✅ Ensure tables exist at startup

        import webbrowser
        from threading import Timer

        def open_browser():
            webbrowser.open_new("http://127.0.0.1:5000/")

        Timer(1, open_browser).start()

        app.run(
            debug=True,
            host="0.0.0.0",
            port=int(os.environ.get("PORT", 5000))
        )
    except Exception as e:
        print(f"❌ Error starting the app: {e}")
