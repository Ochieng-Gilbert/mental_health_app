from flask import Blueprint, request, jsonify
from models import db, User, EmotionLog, MoodJournal, MoodAttachment, MoodTemplate, Feedback, DailyCheckIn, Notification, ChatSession, Message

crud_routes = Blueprint('crud_routes', __name__)

# =========================
# Users CRUD
# =========================
@crud_routes.route('/users', methods=['POST'])
def create_user():
    data = request.json
    new_user = User(
        username=data['username'],
        user_email=data['user_email'],
        password_hash=data['password_hash']
    )
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'message': 'User created successfully!'}), 201

@crud_routes.route('/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([{'user_id': user.user_id, 'username': user.username} for user in users]), 200

@crud_routes.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.json
    user = User.query.get(user_id)
    if user:
        user.username = data.get('username', user.username)
        user.user_email = data.get('user_email', user.user_email)
        db.session.commit()
        return jsonify({'message': 'User updated successfully!'}), 200
    return jsonify({'message': 'User not found!'}), 404

@crud_routes.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get(user_id)
    if user:
        db.session.delete(user)
        db.session.commit()
        return jsonify({'message': 'User deleted successfully!'}), 200
    return jsonify({'message': 'User not found!'}), 404

# =========================
# Emotion Logs CRUD
# =========================
@crud_routes.route('/emotion_logs', methods=['POST'])
def create_emotion_log():
    data = request.json
    new_log = EmotionLog(
        user_id=data['user_id'],
        emotion=data['emotion'],
        intensity=data['intensity'],
        notes=data.get('notes', '')
    )
    db.session.add(new_log)
    db.session.commit()
    return jsonify({'message': 'Emotion log created successfully!'}), 201

@crud_routes.route('/emotion_logs', methods=['GET'])
def get_emotion_logs():
    logs = EmotionLog.query.all()
    return jsonify([{'id': log.id, 'emotion': log.emotion} for log in logs]), 200

@crud_routes.route('/emotion_logs/<int:log_id>', methods=['PUT'])
def update_emotion_log(log_id):
    data = request.json
    log = EmotionLog.query.get(log_id)
    if log:
        log.emotion = data.get('emotion', log.emotion)
        log.intensity = data.get('intensity', log.intensity)
        db.session.commit()
        return jsonify({'message': 'Emotion log updated successfully!'}), 200
    return jsonify({'message': 'Emotion log not found!'}), 404

@crud_routes.route('/emotion_logs/<int:log_id>', methods=['DELETE'])
def delete_emotion_log(log_id):
    log = EmotionLog.query.get(log_id)
    if log:
        db.session.delete(log)
        db.session.commit()
        return jsonify({'message': 'Emotion log deleted successfully!'}), 200
    return jsonify({'message': 'Emotion log not found!'}), 404

# Repeat similar CRUD routes for MoodJournal, MoodAttachment, MoodTemplate, Feedback, DailyCheckIn, Notification, ChatSession, and Message
