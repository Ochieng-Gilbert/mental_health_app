# routes/auth_routes.py
from flask import Blueprint, request, jsonify, render_template
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User
from datetime import timedelta

auth_routes = Blueprint('auth_routes', __name__)

# ===============================
# Page Routes (GET) for templates
# ===============================
@auth_routes.route('/register', methods=['GET'])
def register_page():
    return render_template("auth/register.html")

@auth_routes.route('/login', methods=['GET'])
def login_page():
    return render_template("auth/login.html")


# ===============================
# API Routes (Now prefixed with /api/auth)
# ===============================
@auth_routes.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()

    username = data.get('username', '').strip()
    email = data.get('user_email', '').strip().lower()
    password = data.get('password', '')

    if not username or not email or not password:
        return jsonify({"message": "Username, email, and password are required"}), 400

    # Check if email already exists
    if User.query.filter_by(user_email=email).first():
        return jsonify({"message": "Email already registered"}), 400

    # Check if username already exists
    if User.query.filter_by(username=username).first():
        return jsonify({"message": "Username already taken"}), 400

    # Create and save user
    new_user = User(username=username, user_email=email)
    new_user.set_password(password)

    try:
        db.session.add(new_user)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({
            "message": "An error occurred while saving the user.",
            "error": str(e)
        }), 500

    # Auto-login after registration (generate token)
    access_token = create_access_token(
        identity=str(new_user.user_id),
        expires_delta=timedelta(days=1)
    )

    return jsonify({
        "message": "User registered successfully",
        "access_token": access_token,
        "user_id": new_user.user_id,
        "username": new_user.username,
        "user_email": new_user.user_email
    }), 201


@auth_routes.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()

    email = data.get('user_email', '').strip().lower()
    password = data.get('password', '')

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
        "username": user.username,
        "user_email": user.user_email
    }), 200


# ===============================
# Protected Route - Get Current User
# ===============================
@auth_routes.route('/api/users/me', methods=['GET'])
@jwt_required()
def get_current_user():
    user_id = get_jwt_identity()  # Extract user_id from JWT
    user = User.query.get(user_id)

    if not user:
        return jsonify({"message": "User not found"}), 404

    return jsonify({
        "user_id": user.user_id,
        "username": user.username,
        "user_email": user.user_email
    }), 200
