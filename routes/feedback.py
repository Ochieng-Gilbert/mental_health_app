# routes/feedback_routes.py

from flask import Blueprint, request, jsonify
from models import db, Feedback
from datetime import datetime
from flask_jwt_extended import jwt_required, get_jwt_identity

feedback_routes = Blueprint('feedback_routes', __name__)

# ===============================
# ✅ Create Feedback
# ===============================
@feedback_routes.route('/', methods=['POST'])
@jwt_required()
def create_feedback():
    try:
        user_id = get_jwt_identity()
        data = request.get_json(silent=True)

        if not data or not data.get('message'):
            return jsonify({"error": "Feedback message is required"}), 400

        feedback = Feedback(
            user_id=user_id,
            message=data['message'],
            submitted_at=datetime.utcnow()
        )
        db.session.add(feedback)
        db.session.commit()

        return jsonify({
            "message": "Feedback submitted successfully",
            "feedback_id": feedback.feedback_id
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": f"Failed to submit feedback: {str(e)}"}), 500


# ===============================
# ✅ Get All Feedback (Admin Use)
# ===============================
@feedback_routes.route('/all', methods=['GET'])
@jwt_required()
def get_all_feedback():
    try:
        feedbacks = Feedback.query.order_by(Feedback.submitted_at.desc()).all()
        result = [
            {
                "feedback_id": f.feedback_id,
                "user_id": f.user_id,
                "message": f.message,
                "submitted_at": f.submitted_at.isoformat()
            }
            for f in feedbacks
        ]
        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": f"Error retrieving feedback: {str(e)}"}), 500


# ===============================
# ✅ Get Logged-in User's Feedback
# ===============================
@feedback_routes.route('/my', methods=['GET'])
@jwt_required()
def get_my_feedback():
    try:
        user_id = get_jwt_identity()
        feedbacks = Feedback.query.filter_by(user_id=user_id).order_by(Feedback.submitted_at.desc()).all()
        result = [
            {
                "feedback_id": f.feedback_id,
                "message": f.message,
                "submitted_at": f.submitted_at.isoformat()
            }
            for f in feedbacks
        ]
        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": f"Error retrieving your feedback: {str(e)}"}), 500
