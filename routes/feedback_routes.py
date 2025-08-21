from flask import Blueprint, request, jsonify
from models import db, Feedback

feedback_routes = Blueprint("feedback_routes", __name__)

# ============================
# Create Feedback
# ============================
@feedback_routes.route("/feedback", methods=["POST"])
def create_feedback():
    data = request.get_json()

    if not data or "user_id" not in data or "message" not in data:
        return jsonify({"error": "Missing user_id or message"}), 400

    try:
        feedback = Feedback(
            user_id=data["user_id"],
            message=data["message"]
        )
        db.session.add(feedback)
        db.session.commit()

        return jsonify({
            "message": "Feedback submitted successfully",
            "feedback_id": feedback.feedback_id
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500


# ============================
# Get All Feedback
# ============================
@feedback_routes.route("/feedback", methods=["GET"])
def get_all_feedback():
    feedbacks = Feedback.query.all()

    return jsonify([
        {
            "feedback_id": fb.feedback_id,
            "user_id": fb.user_id,
            "message": fb.message,
            "submitted_at": fb.submitted_at
        } for fb in feedbacks
    ]), 200


# ============================
# Get Feedback by User ID
# ============================
@feedback_routes.route("/feedback/user/<int:user_id>", methods=["GET"])
def get_feedback_by_user(user_id):
    feedbacks = Feedback.query.filter_by(user_id=user_id).all()

    return jsonify([
        {
            "feedback_id": fb.feedback_id,
            "user_id": fb.user_id,
            "message": fb.message,
            "submitted_at": fb.submitted_at
        } for fb in feedbacks
    ]), 200


# ============================
# Delete Feedback
# ============================
@feedback_routes.route("/feedback/<int:feedback_id>", methods=["DELETE"])
def delete_feedback(feedback_id):
    feedback = Feedback.query.get_or_404(feedback_id)

    try:
        db.session.delete(feedback)
        db.session.commit()
        return jsonify({"message": "Feedback deleted successfully"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
