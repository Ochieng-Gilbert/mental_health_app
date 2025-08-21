from flask import Blueprint, request, jsonify
from models import db, ChatSession, Message
from datetime import datetime

chat_routes = Blueprint('chat_routes', __name__)

# ===============================
# Start a New Chat Session
# ===============================
@chat_routes.route('/api/chat/start', methods=['POST'])
def create_chat_session():
    data = request.get_json()
    user_id = data.get('user_id')

    if not user_id:
        return jsonify({'error': 'user_id is required'}), 400

    try:
        chat_session = ChatSession(user_id=user_id, start_time=datetime.utcnow())
        db.session.add(chat_session)
        db.session.commit()

        return jsonify({
            'message': 'Chat session created',
            'session_id': chat_session.session_id
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# ===============================
# End a Chat Session
# ===============================
@chat_routes.route('/api/chat/end/<int:session_id>', methods=['PATCH'])
def end_chat_session(session_id):
    session = ChatSession.query.get(session_id)
    if not session:
        return jsonify({'error': 'Session not found'}), 404

    try:
        session.end_time = datetime.utcnow()
        db.session.commit()
        return jsonify({'message': 'Chat session ended'}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# ===============================
# Get All Chat Sessions
# ===============================
@chat_routes.route('/api/chat/sessions', methods=['GET'])
def get_chat_sessions():
    try:
        sessions = ChatSession.query.all()
        result = [{
            'session_id': s.session_id,
            'user_id': s.user_id,
            'start_time': s.start_time,
            'end_time': s.end_time
        } for s in sessions]

        return jsonify(result), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ===============================
# Delete a Chat Session
# ===============================
@chat_routes.route('/api/chat/<int:session_id>', methods=['DELETE'])
def delete_chat_session(session_id):
    session = ChatSession.query.get(session_id)
    if not session:
        return jsonify({'error': 'Session not found'}), 404

    try:
        db.session.delete(session)
        db.session.commit()
        return jsonify({'message': 'Chat session deleted'}), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# ===============================
# Add a Message to Chat Session
# ===============================
@chat_routes.route('/api/chat/<int:session_id>/messages', methods=['POST'])
def add_message(session_id):
    data = request.get_json()
    sender = data.get('sender')
    message_text = data.get('message_text') or data.get('content')

    if not sender or not message_text:
        return jsonify({'error': 'sender and message_text/content are required'}), 400

    try:
        message = Message(
            session_id=session_id,
            sender=sender,
            content=message_text,
            timestamp=datetime.utcnow()
        )
        db.session.add(message)
        db.session.commit()
        return jsonify({'message': 'Message added successfully'}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
