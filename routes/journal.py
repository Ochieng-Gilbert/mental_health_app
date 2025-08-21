from flask import Blueprint, jsonify

journal_routes = Blueprint('journal_routes', __name__)

@journal_routes.route('/journal/test', methods=['GET'])
def test_journal():
    return jsonify({"message": "📓 Journal route working!"})
