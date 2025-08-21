from app import app, db
from models import User
from werkzeug.security import check_password_hash

with app.app_context():
    print("DB URI:", app.config.get('SQLALCHEMY_DATABASE_URI'))

    # Get the most recent user
    if hasattr(User, 'id'):
        u = User.query.order_by(User.id.desc()).first()
    else:
        u = User.query.first()

    if not u:
        print("No users found in the database.")
    else:
        print("User object repr:", repr(u))
        print("user.__dict__:", {k: v for k, v in u.__dict__.items() if not k.startswith('_')})

        for field in ('email', 'user_email', 'user_id', 'id', 'password', 'user_password', 'user_name', 'name'):
            if hasattr(u, field):
                print(f"{field} ->", getattr(u, field))

        stored_pwd = None
        for pwd_field in ('password', 'user_password'):
            if hasattr(u, pwd_field):
                stored_pwd = getattr(u, pwd_field)
                break

        if stored_pwd:
            print("Stored password (preview):", str(stored_pwd)[:120])
            plain = input("Enter the plain password you registered with: ")
            try:
                ok = check_password_hash(stored_pwd, plain)
                print("check_password_hash result:", ok)
            except Exception as e:
                print("Error checking hash:", e)
        else:
            print("Could not find a password field on the User model.")
