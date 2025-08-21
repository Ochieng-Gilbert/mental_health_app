from flask import Blueprint, request, jsonify
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

from werkzeug.security import check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from models import db, User
from datetime import timedelta

user_routes = Blueprint("user_routes", __name__)

# ================================
#   API: Dashboard
# ================================
@user_routes.route("/dashboard", methods=["GET"])
def api_dashboard():
    """Returns the dashboard page."""
    return jsonify({"message": "Welcome to the dashboard!"}), 200

# ================================
#   API: Register User
# ================================
@user_routes.route("/register", methods=["POST"])
def api_register_user():
    """Registers a new user."""
    data = request.get_json() or {}

    username = data.get("name", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not username or not email or not password:
        return jsonify({"message": "Name, email, and password are required"}), 400

    # Check if email already exists
    if User.query.filter_by(user_email=email).first():
        return jsonify({"message": "Email already registered"}), 400

    # Check if username already exists
    if User.query.filter_by(username=username).first():
        return jsonify({"message": "Username already taken"}), 400

    # Create and save user
    new_user = User(username=username, user_email=email)
    new_user.set_password(password)

    logger.info("Received registration request.")
    try:
        db.session.add(new_user)
        db.session.commit()
        logger.info("User saved successfully.")
    except Exception as e:
        db.session.rollback()
        return jsonify({
            "message": "An error occurred while saving the user.",
            "error": str(e)
        }), 500

    return jsonify({
        "message": "User registered successfully",
        "user_id": new_user.user_id
    }), 201

# ================================
#   API: Login User
# ================================
@user_routes.route("/login", methods=["POST"])
def api_login_user():
    """Logs in a user."""
    data = request.get_json() or {}
    
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")
    
    if not email or not password:
        return jsonify({"message": "Email and password are required"}), 400
    
    user = User.query.filter_by(user_email=email).first()
    
    if not user or not user.check_password(password):
        return jsonify({"message": "Invalid email or password"}), 401
    
    # Create access token
    access_token = create_access_token(
        identity=str(user.user_id),
        expires_delta=timedelta(days=1)
    )
    
    return jsonify({
        "message": "Login successful",
        "access_token": access_token,
        "user_id": user.user_id,
        "user_name": user.username,
        "user_email": user.user_email
    }), 200
