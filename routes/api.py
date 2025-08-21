from flask import Blueprint

# Import individual route groups
from .user_routes import user_routes
from .emotion_routes import emotion_routes
from .daily_checkin_routes import daily_checkin_routes
from .mood_journal_routes import mood_journal_routes
from .feedback import feedback_routes
from .chat import chat_routes
from .recommendation_routes import recommendation_routes
from .auth_routes import auth_routes
from .notification_routes import notification_routes
from .resource_routes import resource_routes
from .rating_routes import rating_routes  # ✅ NEW

# Create a parent blueprint
api = Blueprint('api', __name__)

# Register each group of routes with a shared prefix
api.register_blueprint(auth_routes, url_prefix='/api/auth')
api.register_blueprint(user_routes, url_prefix='/api/users')
api.register_blueprint(emotion_routes, url_prefix='/api/emotions')
api.register_blueprint(daily_checkin_routes, url_prefix='/api/daily-checkins')
api.register_blueprint(mood_journal_routes, url_prefix='/api')  # mood journal has /api/mood-journal inside
api.register_blueprint(feedback_routes, url_prefix='/api/feedback')
api.register_blueprint(chat_routes, url_prefix='/api/chat-sessions')
api.register_blueprint(recommendation_routes, url_prefix='/api/recommendations')
api.register_blueprint(notification_routes, url_prefix='/api/notifications')
api.register_blueprint(resource_routes, url_prefix='/api/resources')
api.register_blueprint(rating_routes, url_prefix='/api/ratings')  # ✅ REGISTERED
