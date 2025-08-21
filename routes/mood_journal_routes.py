from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from datetime import datetime
from models import db, EmotionLog, User
from flask_login import login_required, current_user

mood_journal_bp = Blueprint('mood_journal_routes', __name__)

@mood_journal_bp.route('/mood-journal', methods=['GET', 'POST'])
@login_required
def mood_journal():
    if request.method == 'POST':
        # Get form data
        emotion = request.form.get('emotion')
        intensity = int(request.form.get('intensity', 5))
        triggers = request.form.get('triggers', '')
        notes = request.form.get('notes', '')
        mood_tags = request.form.get('mood_tags', '')
        
        # Create new emotion log
        new_log = EmotionLog(
            user_id=current_user.user_id,
            emotion=emotion,
            intensity=intensity,
            trigger=triggers,
            notes=notes,
            tags=mood_tags,
            logged_at=datetime.utcnow()
        )
        
        db.session.add(new_log)
        db.session.commit()
        
        flash('Mood entry saved successfully!', 'success')
        return redirect(url_for('mood_journal_routes.mood_journal'))
    
    # Get user's mood logs
    mood_logs = EmotionLog.query.filter_by(user_id=current_user.user_id)\
                                .order_by(EmotionLog.logged_at.desc()).all()
    
    return render_template('enhanced_mood_journal.html', mood_logs=mood_logs)

@mood_journal_bp.route('/api/mood-entries', methods=['GET'])
@login_required
def get_mood_entries():
    """API endpoint for mood entries"""
    entries = EmotionLog.query.filter_by(user_id=current_user.user_id)\
                             .order_by(EmotionLog.logged_at.desc()).all()
    
    return jsonify([{
        'id': entry.id,
        'emotion': entry.emotion,
        'intensity': entry.intensity,
        'trigger': entry.trigger,
        'notes': entry.notes,
        'tags': entry.tags,
        'logged_at': entry.logged_at.isoformat()
    } for entry in entries])

@mood_journal_bp.route('/api/mood-entries/<int:entry_id>', methods=['DELETE'])
@login_required
def delete_mood_entry(entry_id):
    """Delete a mood entry"""
    entry = EmotionLog.query.get_or_404(entry_id)
    
    # Ensure user owns this entry
    if entry.user_id != current_user.user_id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    db.session.delete(entry)
    db.session.commit()
    
    return jsonify({'message': 'Entry deleted successfully'})

@mood_journal_bp.route('/view-all-entries')
@login_required
def view_all_entries():
    """View all mood entries"""
    page = request.args.get('page', 1, type=int)
    per_page = 10
    
    mood_logs = EmotionLog.query.filter_by(user_id=current_user.user_id)\
                                .order_by(EmotionLog.logged_at.desc())\
                                .paginate(page=page, per_page=per_page, error_out=False)
    
    return render_template('view_all_entries.html', mood_logs=mood_logs)
