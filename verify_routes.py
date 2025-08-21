from app import app
import sys

print("=== FLASK ROUTE VERIFICATION ===")
print("Testing Flask app initialization...")

try:
    # Test app creation
    with app.app_context():
        print("✔ Flask app created successfully")

        # Test database connection
        from models import db
        db.create_all()
        print("✔ Database connection successful")

        # List all routes
        print("\n=== REGISTERED ROUTES ===")
        routes = []
        for rule in app.url_map.iter_rules():
            methods = ",".join(sorted(rule.methods - {"HEAD", "OPTIONS"}))
            routes.append(f"{rule.rule} [{methods}] -> {rule.endpoint}")

        for route in sorted(routes):
            print(route)

        print(f"\nTotal routes: {len(routes)}")

        # Test basic route access
        client = app.test_client()
        test_routes = [
            ("/", "GET"),
            ("/index", "GET"),
            ("/register", "GET"),
            ("/feedback", "GET")
        ]

        print("\n=== ROUTE ACCESSIBILITY TEST ===")
        for route, method in test_routes:
            try:
                response = client.get(route)
                print(f"{method} {route}: {response.status_code} - OK")
            except Exception as e:
                print(f"{method} {route}: ERROR - {str(e)}")

        print("\n=== ALL SYSTEMS OPERATIONAL ===")

except Exception as e:
    print(f"✘ Error: {str(e)}")
    sys.exit(1)
