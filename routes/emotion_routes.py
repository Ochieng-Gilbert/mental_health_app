from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, EmotionLog
from datetime import datetime

emotion_routes = Blueprint("emotion_routes", __name__)

# ✅ POST: Log a new emotion
@emotion_routes.route("/log", methods=["POST"])
@jwt_required()
def log_emotion():
    """
    Logs a new emotion for the authenticated user.
    Expects JSON with 'emotion_text' (or 'content') and 'detected_emotion'.
    """
    try:
        data = request.get_json()
        user_id = get_jwt_identity()

        emotion_text = data.get("emotion_text") or data.get("content")
        detected_emotion = data.get("detected_emotion")

        if not emotion_text or not detected_emotion:
            return jsonify({
                "error": "emotion_text (or content) and detected_emotion are required"
            }), 400

        new_log = EmotionLog(
            user_id=user_id,
            emotion_text=emotion_text,
            detected_emotion=detected_emotion,
            created_at=datetime.utcnow()
        )

        db.session.add(new_log)
        db.session.commit()

        return jsonify({
            "message": "Emotion logged successfully",
            "log": {
                "emotion_id": new_log.emotion_id,
                "emotion_text": new_log.emotion_text,
                "detected_emotion": new_log.detected_emotion,
                "created_at": new_log.created_at.strftime("%Y-%m-%d %H:%M:%S")
            }
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500


# ✅ GET: Retrieve all emotion logs for the current user
@emotion_routes.route("/logs", methods=["GET"])
@jwt_required()
def get_user_emotions():
    """
    Returns all emotion logs for the authenticated user, newest first.
    """
    try:
        user_id = get_jwt_identity()
        emotions = EmotionLog.query.filter_by(user_id=user_id)\
            .order_by(EmotionLog.created_at.desc()).all()

        result = [
            {
                "emotion_id": e.emotion_id,
                "user_id": e.user_id,
                "emotion_text": e.emotion_text,
                "detected_emotion": e.detected_emotion,
                "created_at": e.created_at.strftime("%Y-%m-%d %H:%M:%S")
            }
            for e in emotions
        ]

        return jsonify({"logs": result}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ✅ PATCH: Update a specific emotion log
@emotion_routes.route("/update/<int:emotion_id>", methods=["PATCH"])
@jwt_required()
def update_emotion(emotion_id):
    """
    Updates an emotion log belonging to the authenticated user.
    Accepts 'emotion_text' and/or 'detected_emotion'.
    """
    try:
        user_id = get_jwt_identity()
        data = request.get_json()

        emotion = EmotionLog.query.filter_by(
            emotion_id=emotion_id,
            user_id=user_id
        ).first()

        if not emotion:
            return jsonify({"error": "Emotion log not found"}), 404

        if "emotion_text" in data:
            emotion.emotion_text = data["emotion_text"]
        if "detected_emotion" in data:
            emotion.detected_emotion = data["detected_emotion"]

        db.session.commit()

        return jsonify({
            "message": "Emotion log updated successfully",
            "log": {
                "emotion_id": emotion.emotion_id,
                "emotion_text": emotion.emotion_text,
                "detected_emotion": emotion.detected_emotion,
                "created_at": emotion.created_at.strftime("%Y-%m-%d %H:%M:%S")
            }
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500


# ✅ DELETE: Remove a specific emotion log
@emotion_routes.route("/delete/<int:emotion_id>", methods=["DELETE"])
@jwt_required()
def delete_emotion(emotion_id):
    """
    Deletes an emotion log belonging to the authenticated user.
    """
    try:
        user_id = get_jwt_identity()

        emotion = EmotionLog.query.filter_by(
            emotion_id=emotion_id,
            user_id=user_id
        ).first()

        if not emotion:
            return jsonify({"error": "Emotion log not found"}), 404

        db.session.delete(emotion)
        db.session.commit()

        return jsonify({"message": "Emotion log deleted successfully"}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
