from flask import Flask, render_template, redirect, url_for, request, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Subject, Schedule, Progress
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here' # Change this for production
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Routes

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Login Unsuccessful. Please check email and password', 'danger')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        user_exists = User.query.filter_by(email=email).first()
        if user_exists:
            flash('Email already exists.', 'warning')
            return redirect(url_for('register'))

        hashed_password = generate_password_hash(password, method='scrypt')
        new_user = User(username=username, email=email, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        
        flash('Account created!', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    schedules = Schedule.query.filter_by(user_id=current_user.id).order_by(Schedule.date.desc(), Schedule.time.desc()).limit(10).all()
    
    # Fetch real progress
    progress_data = []
    user_progress = Progress.query.filter_by(user_id=current_user.id).all()
    
    for p in user_progress:
        subject = Subject.query.get(p.subject_id)
        if subject:
            percentage = (p.completed_modules / p.total_modules * 100) if p.total_modules > 0 else 0
            progress_data.append({
                'name': subject.name.title(),
                'percentage': round(percentage),
                'status': p.status
            })
            
    return render_template('dashboard.html', user=current_user, schedules=schedules, progress_data=progress_data)

@app.route('/schedule', methods=['POST'])
@login_required
def add_schedule():
    title = request.form.get('title')
    date = request.form.get('date')
    time = request.form.get('time')
    
    new_schedule = Schedule(title=title, date=date, time=time, user_id=current_user.id)
    db.session.add(new_schedule)
    db.session.commit()
    return redirect(url_for('dashboard'))

from roadmap_data import ROADMAPS

@app.route('/roadmap/<language>')
@login_required 
def roadmap(language):
    data = ROADMAPS.get(language.lower())
    if not data:
        return redirect(url_for('index')) # or 404
        
    # Fetch progress
    subject = Subject.query.filter_by(user_id=current_user.id, name=language.lower()).first()
    progress = None
    if subject:
        progress = Progress.query.filter_by(user_id=current_user.id, subject_id=subject.id).first()
    
    return render_template('roadmap.html', language=language, data=data, progress=progress)

@app.route('/verify-scan', methods=['POST'])
@login_required
def verify_scan():
    try:
        data = request.json
        qr_content = data.get('content')
        
        if not qr_content:
            return jsonify({'status': 'error', 'message': 'No content provided'}), 400
            
        # Parse content. Expected format: {"lang": "python", "step": 1}
        # For MVP flexibility, we'll try to parse it as JSON, or if it's just a string, we assume it's a token
        import json
        try:
            scan_data = json.loads(qr_content)
        except:
             # Basic string match or legacy format
             return jsonify({
                'status': 'success', 
                'message': 'QR Verified (No progress update)',
                'data': qr_content
            })

        lang = scan_data.get('lang')
        step = scan_data.get('step')

        if lang and step:
            # 1. Find or Create Subject
            subject = Subject.query.filter_by(user_id=current_user.id, name=lang.lower()).first()
            if not subject:
                subject = Subject(name=lang.lower(), user_id=current_user.id)
                db.session.add(subject)
                db.session.commit()
            
            # 2. Find or Create Progress
            progress = Progress.query.filter_by(user_id=current_user.id, subject_id=subject.id).first()
            if not progress:
                progress = Progress(subject_id=subject.id, user_id=current_user.id, status='In Progress', completed_modules=0)
                db.session.add(progress)
            
            # 3. Update Progress
            # Assume steps are sequential. If scanned step > completed, update it.
            if step > progress.completed_modules:
                progress.completed_modules = step
                progress.status = 'In Progress'
                db.session.commit()
                
            return jsonify({
                'status': 'success', 
                'message': f'Progress Updated: {lang} Step {step} Completed!',
                'data': scan_data
            })
        
        return jsonify({
            'status': 'success', 
            'message': 'QR Code Verified',
            'data': qr_content
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/update-progress', methods=['POST'])
@login_required
def update_progress():
    try:
        data = request.json
        lang = data.get('language', '').lower()
        completed_count = data.get('completed_count', 0)
        total_count = data.get('total_count', 1)
        
        subject = Subject.query.filter_by(user_id=current_user.id, name=lang).first()
        if not subject:
            subject = Subject(name=lang, user_id=current_user.id)
            db.session.add(subject)
            db.session.commit()
            
        progress = Progress.query.filter_by(user_id=current_user.id, subject_id=subject.id).first()
        if not progress:
            progress = Progress(subject_id=subject.id, user_id=current_user.id)
            db.session.add(progress)
            
        progress.completed_modules = completed_count
        progress.total_modules = total_count
        progress.status = 'Completed' if completed_count == total_count else 'In Progress'
        db.session.commit()
        
        return jsonify({'status': 'success', 'percentage': (completed_count / total_count) * 100})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/generate-schedule', methods=['POST'])
@login_required
def generate_schedule():
    try:
        data = request.json
        lang = data.get('language', '')
        topics = data.get('topics', [])
        
        if not topics:
            return jsonify({'status': 'error', 'message': 'No topics to schedule'}), 400
            
        # Generate simple schedule starting from 10:00 AM tomorrow
        from datetime import datetime, timedelta
        start_time = datetime.now() + timedelta(days=1)
        start_time = start_time.replace(hour=10, minute=0, second=0, microsecond=0)
        
        generated_schedules = []
        for i, topic in enumerate(topics):
            # Each topic gets 1 hour, moving forward by 1.5 hours (break included)
            slot_time = start_time + timedelta(hours=i * 1.5)
            
            new_schedule = Schedule(
                title=f"{lang}: {topic}",
                date=slot_time.strftime('%Y-%m-%d'),
                time=slot_time.strftime('%H:%M'),
                user_id=current_user.id
            )
            db.session.add(new_schedule)
            generated_schedules.append({
                'title': new_schedule.title,
                'date': new_schedule.date,
                'time': new_schedule.time
            })
            
        db.session.commit()
        return jsonify({'status': 'success', 'schedules': generated_schedules})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    message = data.get('message', '')
    context = data.get('context', '') # New: get context from frontend
    
    from chatbot_engine import ChatbotEngine
    engine = ChatbotEngine(ROADMAPS)
    
    response_text = engine.get_response(message, context)
    
    import time
    time.sleep(0.5) # Simulate thinking (faster now)
    return jsonify({'response': response_text})

@app.route('/analyze-doubt', methods=['POST'])
def analyze_doubt():
    try:
        if 'image' not in request.files:
            return jsonify({'status': 'error', 'message': 'No image provided'}), 400
            
        image_file = request.files['image']
        context_language = request.form.get('language', 'python')
        user_message = request.form.get('message', 'Process this code')
        
        # Save temp or process in memory
        from PIL import Image
        import pytesseract
        import io
        
        try:
            image = Image.open(image_file.stream)
            # Try to extract text
            # Note: Tesseract must be installed on the system for this to work
            # If not found, we might need a fallback or catch the error
            extracted_text = pytesseract.image_to_string(image)
        except Exception as ocr_error:
            print(f"OCR Error: {ocr_error}")
            extracted_text = "Error extracting text (OCR not available). Please type your doubt."

        # Pass to Chatbot
        from chatbot_engine import ChatbotEngine
        engine = ChatbotEngine(ROADMAPS)
        
        # We append the extracted text to the system context
        response_text = engine.get_response(user_message, context_language, system_context=extracted_text)
        
        return jsonify({
            'status': 'success', 
            'response': response_text,
            'extracted_text': extracted_text
        })

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

def create_db():
    with app.app_context():
        db.create_all()

if __name__ == '__main__':
    create_db()
    app.run(debug=True)
