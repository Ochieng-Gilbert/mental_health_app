from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, ResourceRating
from datetime import datetime

rating_routes = Blueprint('rating_routes', __name__)

# ----------------------------------------
# Route: Submit or update a rating
# ----------------------------------------
@rating_routes.route('/', methods=['POST'])
@jwt_required()
def submit_rating():
    data = request.get_json()
    current_user_id = get_jwt_identity()
    resource_id = data.get('resource_id')
    rating = data.get('rating')

    if not all([resource_id, rating]):
        return jsonify({"error": "Missing required fields"}), 400

    try:
        rating = float(rating)
        if not (0 <= rating <= 5):
            return jsonify({"error": "Rating must be between 0 and 5"}), 400
    except ValueError:
        return jsonify({"error": "Invalid rating format"}), 400

    existing_rating = ResourceRating.query.filter_by(user_id=current_user_id, resource_id=resource_id).first()

    if existing_rating:
        existing_rating.rating = rating
        existing_rating.rated_at = datetime.utcnow()
        message = "Rating updated"
    else:
        new_rating = ResourceRating(
            user_id=current_user_id,
            resource_id=resource_id,
            rating=rating,
            rated_at=datetime.utcnow()
        )
        db.session.add(new_rating)
        message = "Rating submitted"

    db.session.commit()
    return jsonify({"message": message}), 200


# ----------------------------------------
# Route: Get all ratings for a resource
# ----------------------------------------
@rating_routes.route('/resource/<int:resource_id>', methods=['GET'])
def get_ratings_for_resource(resource_id):
    ratings = ResourceRating.query.filter_by(resource_id=resource_id).all()
    result = [
        {
            "rating_id": r.rating_id,
            "user_id": r.user_id,
            "resource_id": r.resource_id,
            "rating": r.rating,
            "rated_at": r.rated_at.isoformat()
        } for r in ratings
    ]
    return jsonify(result), 200


# ----------------------------------------
# Route: Get a user's rating for a resource
# ----------------------------------------
@rating_routes.route('/resource/<int:resource_id>/my-rating', methods=['GET'])
@jwt_required()
def get_user_rating_for_resource(resource_id):
    current_user_id = get_jwt_identity()
    rating = ResourceRating.query.filter_by(resource_id=resource_id, user_id=current_user_id).first()
    if not rating:
        return jsonify({"error": "Rating not found"}), 404

    return jsonify({
        "rating_id": rating.rating_id,
        "user_id": rating.user_id,
        "resource_id": rating.resource_id,
        "rating": rating.rating,
        "rated_at": rating.rated_at.isoformat()
    }), 200


# ----------------------------------------
# Route: Delete a user's rating
# ----------------------------------------
@rating_routes.route('/<int:rating_id>', methods=['DELETE'])
@jwt_required()
def delete_rating(rating_id):
    current_user_id = get_jwt_identity()
    rating = ResourceRating.query.get(rating_id)
    if not rating:
        return jsonify({"error": "Rating not found"}), 404
    if rating.user_id != current_user_id:
        return jsonify({"error": "Unauthorized"}), 403

    db.session.delete(rating)
    db.session.commit()
    return jsonify({"message": "Rating deleted"}), 200
