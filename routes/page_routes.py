from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models import EmotionLog, Feedback, TherapyResource

page_routes = Blueprint('page_routes', __name__)

# ==============================
# Home Page
# ==============================
@page_routes.route('/')
def home():
    """Display the home page"""
    return render_template('home.html')

# ==============================
# Resources Page
# ==============================
@page_routes.route('/resources')
def resources_page():
    """Display therapy resources page"""
    resources = TherapyResource.query.all()
    return render_template('resources.html', resources=resources)

# ==============================
# Feedback Page
# ==============================
@page_routes.route('/feedback')
def feedback_page():
    """Display feedback page"""
    feedback_list = Feedback.query.all()
    return render_template('feedback.html', feedback_list=feedback_list)

# ==============================
# Dashboard Page
# ==============================
@page_routes.route('/dashboard')
@login_required
def dashboard():
    """Enhanced user dashboard with stats and insights"""
    # Get user's mood logs
    mood_logs = EmotionLog.query.filter_by(user_id=current_user.user_id) \
        .order_by(EmotionLog.created_at.desc()).limit(5).all()

    # Calculate stats
    mood_count = EmotionLog.query.filter_by(user_id=current_user.user_id).count()
    positive_days = EmotionLog.query.filter(
        EmotionLog.user_id == current_user.user_id,
        EmotionLog.emotion.in_(['happy', 'excited', 'calm'])
    ).count()

    # Calculate streak (simplified)
    streak_days = min(mood_count, 7)

    # Weekly goal (simplified)
    weekly_goal = min(int((mood_count / 7) * 100), 100) if mood_count > 0 else 0

    return render_template(
        'enhanced_dashboard.html',
        recent_logs=mood_logs,
        mood_count=mood_count,
        positive_days=positive_days,
        streak_days=streak_days,
        weekly_goal=weekly_goal
    )
