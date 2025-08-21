from flask import Blueprint, jsonify
from models import db, EmotionLog
import random

recommendation_routes = Blueprint('recommendation_routes', __name__)

# ===============================
# Mock Recommendations Based on Emotion
# ===============================
mock_recommendations = {
    "sad": [
        "Talk to a close friend or family member.",
        "Write down your thoughts in a journal.",
        "Watch something funny or uplifting."
    ],
    "anxious": [
        "Take deep breaths or try meditation.",
        "Go for a short walk outside.",
        "Listen to calming music."
    ],
    "angry": [
        "Do a physical activity like walking or stretching.",
        "Count slowly to 10 and focus on your breath.",
        "Take a break from the situation."
    ],
    "happy": [
        "Celebrate the moment!",
        "Share your joy with someone else.",
        "Keep doing what makes you feel good."
    ],
    "default": [
        "Take care of yourself and take things slow.",
        "Practice mindfulness or gratitude.",
        "Get some rest and stay hydrated."
    ]
}

# ===============================
# Get Recommendation Based on User's Last Emotion
# ===============================
@recommendation_routes.route('/api/recommendations/<int:user_id>', methods=['GET'])
def get_recommendation(user_id):
    """
    Retrieves the latest detected emotion for a user and returns a suitable recommendation.
    If no recent emotion is logged, returns a default recommendation.
    """
    log = EmotionLog.query.filter_by(user_id=user_id).order_by(EmotionLog.created_at.desc()).first()

    if not log or not log.detected_emotion:
        recommendation = random.choice(mock_recommendations['default'])
        return jsonify({
            "message": "No recent emotion detected. Here's a general recommendation:",
            "recommendation": recommendation
        }), 200

    emotion = log.detected_emotion.lower()
    recs = mock_recommendations.get(emotion, mock_recommendations['default'])
    recommendation = random.choice(recs)

    return jsonify({
        "detected_emotion": emotion,
        "recommendation": recommendation
    }), 200
