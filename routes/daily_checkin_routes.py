from flask import Blueprint, request, jsonify
from models import db, DailyCheckIn
from datetime import datetime
from flask_jwt_extended import jwt_required

daily_checkin_routes = Blueprint('daily_checkin_routes', __name__, url_prefix='/api/daily-checkin')

# ----------------------------------------
# Route: Test route
# ----------------------------------------
@daily_checkin_routes.route('/test', methods=['GET'])
def test_checkin():
    return jsonify({"message": "📆 Daily check-in route working!"}), 200


# ----------------------------------------
# Route: Create a new daily check-in
# ----------------------------------------
@daily_checkin_routes.route('', methods=['POST'])
@jwt_required()
def create_checkin():
    data = request.get_json()
    mood = data.get('mood') or data.get('emotion')
    user_id = data.get('user_id')

    if not user_id or not mood:
        return jsonify({"error": "User ID and mood are required"}), 400

    checkin = DailyCheckIn(
        user_id=user_id,
        mood=mood,
        notes=data.get('notes', ''),
        checkin_date=datetime.utcnow().date()
    )
    db.session.add(checkin)
    db.session.commit()

    return jsonify({
        "message": "Daily check-in created",
        "checkin_id": checkin.checkin_id
    }), 201


# ----------------------------------------
# Route: Get all check-ins for a user
# ----------------------------------------
@daily_checkin_routes.route('/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user_checkins(user_id):
    checkins = DailyCheckIn.query.filter_by(user_id=user_id).all()
    results = [
        {
            "checkin_id": c.checkin_id,
            "user_id": c.user_id,
            "mood": c.mood,
            "notes": c.notes,
            "checkin_date": c.checkin_date.isoformat()
        }
        for c in checkins
    ]
    return jsonify(results), 200


# ----------------------------------------
# Route: Update a check-in
# ----------------------------------------
@daily_checkin_routes.route('/<int:checkin_id>', methods=['PUT'])
@jwt_required()
def update_checkin(checkin_id):
    checkin = DailyCheckIn.query.get_or_404(checkin_id)
    data = request.get_json()

    mood = data.get('mood') or data.get('emotion')
    if mood:
        checkin.mood = mood

    if 'notes' in data:
        checkin.notes = data['notes']

    db.session.commit()
    return jsonify({"message": "Daily check-in updated"}), 200


# ----------------------------------------
# Route: Delete a check-in
# ----------------------------------------
@daily_checkin_routes.route('/<int:checkin_id>', methods=['DELETE'])
@jwt_required()
def delete_checkin(checkin_id):
    checkin = DailyCheckIn.query.get_or_404(checkin_id)
    db.session.delete(checkin)
    db.session.commit()
    return jsonify({"message": "Daily check-in deleted"}), 200
