from flask import Blueprint, request, jsonify
from models import db, TherapyResource
from datetime import datetime

resource_routes = Blueprint('resource_routes', __name__)

# ----------------------------------------
# Route: Create a therapy resource
# ----------------------------------------
@resource_routes.route('/', methods=['POST'])
def create_resource():
    data = request.get_json()
    title = data.get('title')
    description = data.get('description')
    category = data.get('category')
    url = data.get('url')

    if not title or not url:
        return jsonify({"error": "Missing required fields"}), 400

    resource = TherapyResource(
        title=title,
        description=description,
        category=category,
        url=url,
        created_at=datetime.utcnow()
    )
    db.session.add(resource)
    db.session.commit()

    return jsonify({"message": "Resource created", "resource_id": resource.resource_id}), 201


# ----------------------------------------
# Route: Get all resources
# ----------------------------------------
@resource_routes.route('/', methods=['GET'])
def get_all_resources():
    resources = TherapyResource.query.all()
    result = [
        {
            "resource_id": r.resource_id,
            "title": r.title,
            "description": r.description,
            "category": r.category,
            "url": r.url,
            "created_at": r.created_at.isoformat()
        } for r in resources
    ]
    return jsonify(result), 200


# ----------------------------------------
# Route: Get single resource by ID
# ----------------------------------------
@resource_routes.route('/<int:resource_id>', methods=['GET'])
def get_resource(resource_id):
    resource = TherapyResource.query.get(resource_id)
    if not resource:
        return jsonify({"error": "Resource not found"}), 404

    return jsonify({
        "resource_id": resource.resource_id,
        "title": resource.title,
        "description": resource.description,
        "category": resource.category,
        "url": resource.url,
        "created_at": resource.created_at.isoformat()
    }), 200


# ----------------------------------------
# Route: Update a resource by ID
# ----------------------------------------
@resource_routes.route('/<int:resource_id>', methods=['PUT'])
def update_resource(resource_id):
    resource = TherapyResource.query.get(resource_id)
    if not resource:
        return jsonify({"error": "Resource not found"}), 404

    data = request.get_json()
    resource.title = data.get('title', resource.title)
    resource.description = data.get('description', resource.description)
    resource.category = data.get('category', resource.category)
    resource.url = data.get('url', resource.url)

    db.session.commit()
    return jsonify({"message": "Resource updated"}), 200


# ----------------------------------------
# Route: Delete a resource by ID
# ----------------------------------------
@resource_routes.route('/<int:resource_id>', methods=['DELETE'])
def delete_resource(resource_id):
    resource = TherapyResource.query.get(resource_id)
    if not resource:
        return jsonify({"error": "Resource not found"}), 404

    db.session.delete(resource)
    db.session.commit()
    return jsonify({"message": "Resource deleted"}), 200
