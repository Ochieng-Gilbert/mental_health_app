from werkzeug.security import generate_password_hash
from models import db, User

def register_user(name, email, password):
    """Handles user registration for both API and HTML forms."""
    
    # Check if email already exists
    existing_user = User.query.filter_by(user_email=email).first()
    if existing_user:
        return {"error": "Email already registered"}, 400

    # Hash password
    hashed_password = generate_password_hash(password)

    # Create new user
    new_user = User(
        user_name=name,
        user_email=email,
        password_hash=hashed_password
    )
    db.session.add(new_user)
    db.session.commit()

    return {"message": "User registered successfully"}, 201
