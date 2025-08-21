from flask import Blueprint, request, jsonify
from models import db, Notification
from flask_jwt_extended import jwt_required
from datetime import datetime

notification_routes = Blueprint('notification_routes', __name__, url_prefix='/api/notifications')


# ----------------------------------------
# Route: Test notification route
# ----------------------------------------
@notification_routes.route('/test', methods=['GET'])
def test_notification():
    return jsonify({"message": "🔔 Notification route working!"}), 200


# ----------------------------------------
# Route: Create a notification
# ----------------------------------------
@notification_routes.route('', methods=['POST'])
@jwt_required()
def create_notification():
    data = request.get_json()
    user_id = data.get('user_id')
    message = data.get('message')

    if not user_id or not message:
        return jsonify({"error": "User ID and message are required"}), 400

    notification = Notification(
        user_id=user_id,
        message=message,
        is_read=False,
        created_at=datetime.utcnow()
    )
    db.session.add(notification)
    db.session.commit()

    return jsonify({"message": "Notification created", "notification_id": notification.notification_id}), 201


# ----------------------------------------
# Route: Get all notifications for a user
# ----------------------------------------
@notification_routes.route('/<int:user_id>', methods=['GET'])
@jwt_required()
def get_notifications(user_id):
    notifications = Notification.query.filter_by(user_id=user_id).order_by(Notification.created_at.desc()).all()
    results = [
        {
            "notification_id": n.notification_id,
            "user_id": n.user_id,
            "message": n.message,
            "is_read": n.is_read,
            "created_at": n.created_at.isoformat()
        }
        for n in notifications
    ]
    return jsonify(results), 200


# ----------------------------------------
# Route: Mark a notification as read
# ----------------------------------------
@notification_routes.route('/read/<int:notification_id>', methods=['PATCH'])
@jwt_required()
def mark_as_read(notification_id):
    notification = Notification.query.get_or_404(notification_id)
    notification.is_read = True
    db.session.commit()
    return jsonify({"message": "Notification marked as read"}), 200


# ----------------------------------------
# Route: Delete a notification
# ----------------------------------------
@notification_routes.route('/<int:notification_id>', methods=['DELETE'])
@jwt_required()
def delete_notification(notification_id):
    notification = Notification.query.get_or_404(notification_id)
    db.session.delete(notification)
    db.session.commit()
    return jsonify({"message": "Notification deleted"}), 200
