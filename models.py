from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

# =========================
# Users Table
# =========================
class User(db.Model):
    __tablename__ = 'users'

    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False, unique=True)
    user_email = db.Column(db.String(120), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    feedback = db.relationship('Feedback', backref='user', lazy=True)
    emotion_logs = db.relationship('EmotionLog', backref='user', lazy=True)
    mood_journals = db.relationship('MoodJournal', backref='user', lazy=True)
    daily_checkins = db.relationship('DailyCheckIn', backref='user', lazy=True)
    notifications = db.relationship('Notification', backref='user', lazy=True)
    chat_sessions = db.relationship('ChatSession', backref='user', lazy=True)

    # Password helpers
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<User {self.username}>"


# =========================
# Emotion Logs
# =========================
class EmotionLog(db.Model):
    __tablename__ = 'emotion_logs'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    mood_journal_id = db.Column(db.Integer, db.ForeignKey('mood_journal.id'), nullable=False)
    emotion = db.Column(db.String(50), nullable=False)
    intensity = db.Column(db.Integer, nullable=False)  # 1–10 scale
    trigger = db.Column(db.String(200), nullable=True)  # What triggered this emotion
    notes = db.Column(db.Text, nullable=True)
    tags = db.Column(db.String(500), nullable=True)  # Comma-separated tags
    logged_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    attachments = db.relationship('MoodAttachment', backref='emotion_log', lazy=True)
    mood_journal = db.relationship('MoodJournal', backref='emotion_logs', lazy=True)

    def __repr__(self):
        return f"<EmotionLog {self.emotion} ({self.intensity})>"


# =========================
# Feedback
# =========================
class Feedback(db.Model):
    __tablename__ = 'feedback'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    message = db.Column(db.Text, nullable=False)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Feedback {self.id} from User {self.user_id}>"


# =========================
# Mood Journal
# =========================
class MoodJournal(db.Model):
    __tablename__ = 'mood_journal'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    mood = db.Column(db.String(50), nullable=False)  # Overall mood for the journal entry
    mood_intensity = db.Column(db.Integer, nullable=False)  # 1-10 scale
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    attachments = db.relationship('MoodAttachment', backref='mood_journal', lazy=True)
    emotion_logs = db.relationship('EmotionLog', backref='mood_journal', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f"<MoodJournal {self.title}>"


# =========================
# Therapy Resources
# =========================
class TherapyResource(db.Model):
    __tablename__ = 'therapy_resources'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # e.g. meditation, self-care
    description = db.Column(db.Text, nullable=False)
    link = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<TherapyResource {self.title}>"


# =========================
# Notifications
# =========================
class Notification(db.Model):
    __tablename__ = 'notifications'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    message = db.Column(db.Text, nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    sent_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Notification to User {self.user_id}>"


# =========================
# Daily Check-In
# =========================
class DailyCheckIn(db.Model):
    __tablename__ = 'daily_checkin'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    mood = db.Column(db.String(50), nullable=False)  # e.g. Happy, Sad, Stressed
    note = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<DailyCheckIn {self.mood} for User {self.user_id}>"


# =========================
# Chat Sessions and Messages
# =========================
class ChatSession(db.Model):
    __tablename__ = 'chat_sessions'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    started_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship
    messages = db.relationship('Message', backref='chat_session', lazy=True)

    def __repr__(self):
        return f"<ChatSession {self.id} for User {self.user_id}>"


class Message(db.Model):
    __tablename__ = 'messages'
    id = db.Column(db.Integer, primary_key=True)
    chat_session_id = db.Column(db.Integer, db.ForeignKey('chat_sessions.id'), nullable=False)
    sender = db.Column(db.String(50), nullable=False)  # 'user' or 'AI'
    content = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Message from {self.sender} in Session {self.chat_session_id}>"


# =========================
# Mood Attachments
# =========================
class MoodAttachment(db.Model):
    __tablename__ = "mood_attachments"

    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    file_type = db.Column(db.String(50), nullable=False)
    file_path = db.Column(db.String(255), nullable=False)
    file_size = db.Column(db.Integer, nullable=False)

    emotion_log_id = db.Column(db.Integer, db.ForeignKey("emotion_logs.id"), nullable=True)
    mood_journal_id = db.Column(db.Integer, db.ForeignKey("mood_journal.id"), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<MoodAttachment {self.filename}>"


# =========================
# Mood Templates
# =========================
class MoodTemplate(db.Model):
    __tablename__ = "mood_templates"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<MoodTemplate {self.name}>"
