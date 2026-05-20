from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash, send_file
import os
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
import re
import json
import sqlite3
from datetime import datetime, timedelta
import PyPDF2
from docx import Document
from resume_analyzer import ResumeAnalyzer
from interview_analyzer import InterviewAnalyzer
from csv_data_loader import csv_loader
# New innovative features
from career_predictor import CareerPredictor
from trend_predictor import TrendPredictor
from rejection_analyzer import RejectionAnalyzer
from culture_analyzer import CultureAnalyzer
from emotion_analyzer import EmotionAnalyzer
from salary_negotiator import SalaryNegotiator
from peer_matching import PeerMatcher
from interview_buddy import InterviewBuddy
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import inch
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', os.urandom(24).hex())
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024

ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx', 'txt'}

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Database setup
DATABASE = 'career_assistant.db'

def init_db():
    """Initialize the database with required tables"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Add role column to existing users table if it doesn't exist
    try:
        cursor.execute("ALTER TABLE users ADD COLUMN role TEXT DEFAULT 'student'")
    except sqlite3.OperationalError:
        pass  # Column already exists
    
    try:
        cursor.execute("ALTER TABLE users ADD COLUMN department TEXT")
    except sqlite3.OperationalError:
        pass  # Column already exists
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            name TEXT,
            phone TEXT,
            role TEXT DEFAULT 'student',
            department TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # User profiles table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT,
            title TEXT,
            location TEXT,
            bio TEXT,
            skills TEXT,
            interests TEXT,
            resume_score INTEGER DEFAULT 0,
            interview_score INTEGER DEFAULT 0,
            resume_percentile TEXT,
            interview_percentile TEXT,
            profile_image TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # User activities table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_activities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            activity_type TEXT NOT NULL,
            title TEXT NOT NULL,
            description TEXT,
            icon TEXT DEFAULT 'circle',
            color TEXT DEFAULT 'primary',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Job recommendations table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS job_recommendations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            role TEXT NOT NULL,
            match_percentage INTEGER NOT NULL,
            category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    conn.commit()
    conn.close()

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def get_user_by_email(email):
    """Get user by email"""
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
    conn.close()
    return user

def create_user(email, password, name=None, phone=None, role='student', department=''):
    """Create a new user"""
    conn = get_db_connection()
    password_hash = generate_password_hash(password)
    
    try:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO users (email, password_hash, name, phone, role, department)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (email, password_hash, name, phone, role, department))
        
        user_id = cursor.lastrowid
        
        # Create default profile
        cursor.execute('''
            INSERT INTO user_profiles (user_id, name, title, location, bio, skills, interests)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (user_id, name or email.split('@')[0].title(), 'Professional', 'Location', 
            'Welcome to your AI Career Assistant profile. Complete your profile to get personalized recommendations.',
            '["General Skills"]', '[]'))
        
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        conn.close()
        return False

def get_user_profile(user_id):
    """Get user profile data"""
    conn = get_db_connection()
    profile = conn.execute('''
        SELECT * FROM user_profiles WHERE user_id = ?
    ''', (user_id,)).fetchone()
    conn.close()
    return profile

def update_user_profile(user_id, data):
    """Update user profile"""
    conn = get_db_connection()
    
    # Convert lists to JSON strings for storage
    if 'skills' in data and isinstance(data['skills'], list):
        data['skills'] = json.dumps(data['skills'])
    if 'interests' in data and isinstance(data['interests'], list):
        data['interests'] = json.dumps(data['interests'])
    
    # Build update query dynamically
    set_clause = ', '.join([f"{key} = ?" for key in data.keys()])
    values = list(data.values()) + [user_id]
    
    conn.execute(f'''
        UPDATE user_profiles SET {set_clause} WHERE user_id = ?
    ''', values)
    
    conn.commit()
    conn.close()

def add_user_activity(user_id, activity_type, details):
    """Add activity to user's activity log"""
    conn = get_db_connection()
    
    conn.execute('''
        INSERT INTO user_activities (user_id, activity_type, title, description, icon, color)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (user_id, activity_type, details.get('title', 'Activity'), 
        details.get('description', ''), details.get('icon', 'circle'), 
    details.get('color', 'primary')))
    
    # Keep only last 10 activities
    conn.execute('''
        DELETE FROM user_activities 
        WHERE user_id = ? AND id NOT IN (
            SELECT id FROM user_activities 
            WHERE user_id = ? 
            ORDER BY created_at DESC 
            LIMIT 10
        )
    ''', (user_id, user_id))
    
    conn.commit()
    conn.close()

def get_user_activities(user_id):
    """Get user activities"""
    conn = get_db_connection()
    activities = conn.execute('''
        SELECT * FROM user_activities 
        WHERE user_id = ? 
        ORDER BY created_at DESC 
        LIMIT 10
    ''', (user_id,)).fetchall()
    conn.close()
    return activities

def get_user_job_recommendations(user_id):
    """Get user job recommendations"""
    conn = get_db_connection()
    jobs = conn.execute('''
        SELECT * FROM job_recommendations 
        WHERE user_id = ? 
        ORDER BY match_percentage DESC 
        LIMIT 5
    ''', (user_id,)).fetchall()
    conn.close()
    return jobs

def add_job_recommendations(user_id, jobs):
    """Add job recommendations for user"""
    conn = get_db_connection()
    
    # Clear existing recommendations
    conn.execute('DELETE FROM job_recommendations WHERE user_id = ?', (user_id,))
    
    # Add new recommendations
    for job in jobs:
        conn.execute('''
            INSERT INTO job_recommendations (user_id, role, match_percentage, category)
            VALUES (?, ?, ?, ?)
        ''', (user_id, job['role'], job['match'], job.get('category', 'Technology')))
    
    conn.commit()
    conn.close()

def create_demo_users():
    """Create demo users for testing different roles"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Check if demo users already exist
    existing_demo = cursor.execute('SELECT COUNT(*) FROM users WHERE email LIKE "%@demo.com"').fetchone()[0]
    
    if existing_demo == 0:
        demo_users = [
            ('student@demo.com', 'demo123', 'Demo Student', '1234567890', 'student', ''),
            ('tp@demo.com', 'demo123', 'Demo T&P Officer', '1234567891', 'tp_department', 'Training & Placement'),
            ('admin@demo.com', 'demo123', 'Demo Administrator', '1234567892', 'admin', 'IT Department')
        ]
        
        for email, password, name, phone, role, department in demo_users:
            password_hash = generate_password_hash(password)
            try:
                cursor.execute('''
                    INSERT INTO users (email, password_hash, name, phone, role, department)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (email, password_hash, name, phone, role, department))
                
                user_id = cursor.lastrowid
                
                # Create default profile for demo users
                cursor.execute('''
                    INSERT INTO user_profiles (user_id, name, title, location, bio, skills, interests)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (user_id, name, f'{role.title()} Profile', 'Demo Location', 
                    f'This is a demo {role} profile for testing purposes.',
                    'Demo Skills', 'Demo Interests'))
                    
            except sqlite3.IntegrityError:
                pass  # User already exists
        
        conn.commit()
    
    conn.close()

def get_user_role(user_id):
    """Get user role from database"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('SELECT role FROM users WHERE id = ?', (user_id,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else 'student'

def require_role(required_role):
    """Decorator to require specific role"""
    def decorator(f):
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                flash('Please log in to access this page.', 'error')
                return redirect(url_for('login'))
            
            user_role = get_user_role(session['user_id'])
            if user_role != required_role and user_role != 'admin':
                flash('You do not have permission to access this page.', 'error')
                return redirect(url_for('index'))
            
            return f(*args, **kwargs)
        decorated_function.__name__ = f.__name__
        return decorated_function
    return decorator

def get_role_dashboard_data(user_role):
    """Get dashboard data based on user role"""
    if user_role == 'admin':
        return {
            'title': 'Admin Dashboard',
            'stats': [
                {'label': 'Total Users', 'value': '1,247', 'icon': 'users'},
                {'label': 'Resumes Analyzed', 'value': '3,891', 'icon': 'file-alt'},
                {'label': 'Interviews Completed', 'value': '2,156', 'icon': 'microphone'},
                {'label': 'System Uptime', 'value': '99.9%', 'icon': 'server'}
            ],
            'quick_actions': [
                {'title': 'User Management', 'url': '/admin/users', 'icon': 'users'},
                {'title': 'Analytics', 'url': '/admin/analytics', 'icon': 'chart-bar'},
                {'title': 'System Settings', 'url': '/admin/settings', 'icon': 'cog'},
                {'title': 'Reports', 'url': '/admin/reports', 'icon': 'file-alt'}
            ]
        }
    elif user_role == 'tp_department':
        return {
            'title': 'Training & Placement Dashboard',
            'stats': [
                {'label': 'Students Registered', 'value': '456', 'icon': 'graduation-cap'},
                {'label': 'Placements This Year', 'value': '234', 'icon': 'briefcase'},
                {'label': 'Companies Visited', 'value': '89', 'icon': 'building'},
                {'label': 'Success Rate', 'value': '87%', 'icon': 'chart-line'}
            ],
            'quick_actions': [
                {'title': 'Student Progress', 'url': '/tp/students', 'icon': 'users'},
                {'title': 'Company Relations', 'url': '/tp/companies', 'icon': 'building'},
                {'title': 'Placement Reports', 'url': '/tp/reports', 'icon': 'chart-bar'},
                {'title': 'Training Programs', 'url': '/tp/training', 'icon': 'chalkboard-teacher'}
            ]
        }
    else:  # student
        return {
            'title': 'Student Dashboard',
            'stats': [
                {'label': 'Interviews Completed', 'value': '12', 'icon': 'microphone'},
                {'label': 'Average Score', 'value': '84%', 'icon': 'chart-line'},
                {'label': 'Resumes Analyzed', 'value': '5', 'icon': 'file-alt'},
                {'label': 'Improvement', 'value': '+18%', 'icon': 'arrow-up'}
            ],
            'quick_actions': [
                {'title': 'Analyze Resume', 'url': '/resume', 'icon': 'file-alt'},
                {'title': 'Practice Interview', 'url': '/interview', 'icon': 'microphone'},
                {'title': 'View Profile', 'url': '/profile', 'icon': 'user'},
                {'title': 'Career Guidance', 'url': '/guidance', 'icon': 'lightbulb'}
            ]
        }

# Initialize database on startup
init_db()
create_demo_users()

# Initialize Analyzers
resume_analyzer = ResumeAnalyzer()

# Login required decorator
def login_required(f):
    """Decorator to require login for routes"""
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page.', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_file(filepath):
    """Extract text from PDF, DOCX, or TXT files"""
    ext = os.path.splitext(filepath)[1].lower()
    
    try:
        if ext == '.txt':
            with open(filepath, 'r', encoding='utf-8') as f:
                return f.read()
        
        elif ext == '.pdf':
            text = ""
            with open(filepath, 'rb') as f:
                pdf_reader = PyPDF2.PdfReader(f)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
            return text
        
        elif ext in ['.docx', '.doc']:
            doc = Document(filepath)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
            return text
        
        else:
            return ""
    
    except Exception as e:
        print(f"Error extracting text from {filepath}: {str(e)}")
        return ""

@app.route('/')
def index():
    if 'user_id' in session:
        user_role = get_user_role(session['user_id'])
        dashboard_data = get_role_dashboard_data(user_role)
        return render_template('index.html', dashboard_data=dashboard_data, user_role=user_role)
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        selected_role = request.form.get('role', 'student')
        
        if not email or not password:
            flash('Please fill in all fields', 'error')
            return render_template('login.html')
        
        user = get_user_by_email(email)
        if user and check_password_hash(user['password_hash'], password):
            user_role = user['role'] if 'role' in user.keys() else 'student'

            # Validate that the user's role matches the selected role
            if user_role != selected_role:
                role_names = {
                    'student': 'Student',
                    'tp_department': 'T&P Department',
                    'admin': 'Administrator'
                }
                flash(f'This account is registered as {role_names.get(user_role, user_role)}. Please select the correct role tab.', 'error')
                return render_template('login.html')
            
            session['user_id'] = user['id']
            session['user_email'] = user['email']
            session['user_name'] = user['name']
            session['user_role'] = user_role
            
            # Role-based welcome message
            if user_role == 'admin':
                flash('Welcome back, Administrator! You have full system access.', 'success')
            elif user_role == 'tp_department':
                flash('Welcome back to T&P Dashboard! Monitor student progress and placements.', 'success')
            else:
                flash('Welcome back! Continue your career journey with AI-powered tools.', 'success')
            
            return redirect(url_for('index'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        role = request.form.get('role', 'student')
        department = request.form.get('department', '')
        
        # Validation
        if not all([name, email, phone, password, confirm_password]):
            flash('Please fill in all fields', 'error')
            return render_template('signup.html')
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return render_template('signup.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long', 'error')
            return render_template('signup.html')
        
        # Check if user already exists
        if get_user_by_email(email):
            flash('Email already registered', 'error')
            return render_template('signup.html')
        
        # Create user
        if create_user(email, password, name, phone, role, department):
            flash('Account created successfully! Please login.', 'success')
            return redirect(url_for('login'))
        else:
            flash('Error creating account. Please try again.', 'error')
    
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully', 'info')
    return redirect(url_for('index'))

@app.route('/resume')
def resume():
    if 'user_id' not in session:
        flash('Please login to access this page', 'error')
        return redirect(url_for('login'))
    return render_template('resume.html')

@app.route('/interview')
def interview():
    if 'user_id' not in session:
        flash('Please login to access this page', 'error')
        return redirect(url_for('login'))
    return render_template('interview.html')

@app.route('/profile')
def profile():
    if 'user_id' not in session:
        flash('Please login to access your profile', 'error')
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    profile = get_user_profile(user_id)
    
    if not profile:
        flash('Profile not found', 'error')
        return redirect(url_for('login'))
    
    # Get activities and job recommendations
    activities = get_user_activities(user_id)
    job_recommendations = get_user_job_recommendations(user_id)
    
    # Convert database row to dictionary and parse JSON fields
    user_data = dict(profile)
    user_data['skills'] = json.loads(user_data['skills']) if user_data['skills'] else ['General Skills']
    user_data['interests'] = json.loads(user_data['interests']) if user_data['interests'] else []
    user_data['recent_activities'] = [dict(activity) for activity in activities]
    user_data['recommended_jobs'] = [dict(job) for job in job_recommendations]
    
    return render_template('profile.html', user_data=user_data)

@app.route('/api/analyze-resume', methods=['POST'])
def api_analyze_resume():
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    if 'resume' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['resume']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        text = extract_text_from_file(filepath)
        
        try:
            os.remove(filepath)
        except:
            pass
        
        if text:
            # Use comprehensive analyzer
            analysis = resume_analyzer.analyze(text)
            
            # Store analysis results in session for PDF/image export
            session['last_analysis'] = analysis
            
            # Update user data with analysis results
            if 'user_id' in session:
                user_id = session['user_id']
                
                # Update user profile with analysis results
                profile_data = {
                    'resume_score': analysis['summary']['resume_strength'],
                    'skills': json.dumps(analysis['skills']),
                    'resume_percentile': f"Top {100 - analysis['summary']['resume_strength']}% of candidates" if analysis['summary']['resume_strength'] > 80 else f"Better than {analysis['summary']['resume_strength']}% of candidates"
                }
                
                update_user_profile(user_id, profile_data)
                
                # Add job recommendations
                add_job_recommendations(user_id, analysis['job_recommendations'])
                
                # Add activity
                add_user_activity(user_id, 'resume_analysis', {
                    'title': 'Resume Analysis Completed',
                    'description': f"Score: {analysis['summary']['resume_strength']}/100",
                    'icon': 'file-import',
                    'color': 'primary'
                })
            
            return jsonify({
                'success': True,
                'analysis': analysis
            })
        else:
            return jsonify({'error': 'Could not extract text from file'}), 400
    
    return jsonify({'error': 'Invalid file type'}), 400

# =========================================================
# 🌟 GEMINI-POWERED INTERVIEW ROUTES
# =========================================================
from flask import request, jsonify, session
from interview_analyzer import InterviewAnalyzer

# Initialize Gemini Interview Analyzer
interview_analyzer = InterviewAnalyzer()


@app.route('/api/interview-questions', methods=['POST'])
def api_interview_questions():
    """Get 5 AI-generated interview questions using Gemini API (Google Interview Warmup style)"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401

    try:
        data = request.json or {}
        category = data.get('category', 'Software Developer')
        difficulty = data.get('difficulty', 'Medium')

        # ✅ Generate 5 AI-based questions dynamically
        questions = interview_analyzer.generate_questions(role=category, difficulty=difficulty)

        # Store questions in session for feedback phase
        session['current_questions'] = questions
        session['current_question_index'] = 0

        return jsonify({
            'success': True,
            'questions': questions,
            'category': category,
            'difficulty': difficulty
        })

    except Exception as e:
        print("❌ Error generating questions:", e)
        return jsonify({'error': 'Failed to generate interview questions'}), 500


@app.route('/api/interview-save-answer', methods=['POST'])
def api_interview_save_answer():
    """Save answer for a question (don't analyze yet)"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401

    try:
        data = request.json or {}
        answer = data.get('answer', '').strip()
        question_index = data.get('question_index', 0)
        
        if not answer:
            return jsonify({'success': False, 'error': 'Answer cannot be empty'}), 400

        # Initialize answers storage if not exists
        if 'interview_answers' not in session:
            session['interview_answers'] = {}
        
        # Save answer
        session['interview_answers'][str(question_index)] = answer
        session.modified = True
        
        return jsonify({
            'success': True,
            'message': 'Answer saved',
            'answered_count': len(session['interview_answers'])
        })

    except Exception as e:
        print(f"❌ Error saving answer: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/interview-analyze-all', methods=['POST'])
def api_interview_analyze_all():
    """Analyze all 5 answers together"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401

    try:
        questions = session.get('current_questions', [])
        answers = session.get('interview_answers', {})
        
        if not questions or len(answers) != 5:
            return jsonify({'success': False, 'error': f'Please answer all 5 questions. Answered: {len(answers)}/5'}), 400
        
        # Prepare questions and answers for analysis
        questions_and_answers = []
        for i, question in enumerate(questions):
            answer = answers.get(str(i), '')
            questions_and_answers.append({
                'question_number': i + 1,
                'question': question['question'],
                'type': question['type'],
                'category': question['category'],
                'difficulty': question['difficulty'],
                'answer': answer
            })
        
        # Analyze all answers together
        analysis_result = interview_analyzer.analyze_all_answers(questions_and_answers)
        
        if not analysis_result.get('success'):
            return jsonify({'success': False, 'error': 'Analysis failed'}), 500
        
        # Store analysis in session for export
        session['last_analysis'] = analysis_result
        
        # Clear answers for next session
        session['interview_answers'] = {}
        
        return jsonify({
            'success': True,
            'analysis': analysis_result['analysis']
        })

    except Exception as e:
        print(f"❌ Error analyzing all answers: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/update-profile', methods=['POST'])
def api_update_profile():
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    user_id = session['user_id']
    data = request.json
    
    # Update user profile
    update_data = {}
    if 'name' in data:
        update_data['name'] = data['name']
    if 'title' in data:
        update_data['title'] = data['title']
    if 'location' in data:
        update_data['location'] = data['location']
    if 'bio' in data:
        update_data['bio'] = data['bio']
    if 'skills' in data:
        update_data['skills'] = json.dumps(data['skills'])
    if 'interests' in data:
        update_data['interests'] = json.dumps(data['interests'])
    
    update_user_profile(user_id, update_data)
    
    # Add activity
    add_user_activity(user_id, 'profile_update', {
        'title': 'Profile Updated',
        'description': 'Personal information updated',
        'icon': 'user-edit',
        'color': 'info'
    })
    
    return jsonify({'success': True, 'message': 'Profile updated successfully'})

@app.route('/api/export-resume-report-pdf', methods=['GET'])
def export_resume_report_pdf():
    """Generate and download PDF version of resume analysis report"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    if 'last_analysis' not in session:
        return jsonify({'error': 'No analysis found. Please analyze a resume first.'}), 400
    
    analysis = session['last_analysis']
    
    # Create PDF in memory
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter,
                        rightMargin=72, leftMargin=72,
                        topMargin=72, bottomMargin=18)
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#2563EB'),
        spaceAfter=30,
        alignment=1  # Center
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#1F2937'),
        spaceAfter=12,
        spaceBefore=20
    )
    
    normal_style = styles['Normal']
    normal_style.fontSize = 11
    
    # Title
    elements.append(Paragraph("AI Resume Analyzer Report", title_style))
    elements.append(Spacer(1, 12))
    
    # Summary Section
    elements.append(Paragraph("Summary", heading_style))
    summary_data = [
        ['Name:', analysis['summary']['name']],
        ['Email:', analysis['summary']['email'] or 'Not detected'],
        ['Headline:', analysis['summary']['headline']],
        ['ATS Score:', f"{analysis['summary']['ats_score']}%"],
        ['Resume Strength:', f"{analysis['summary']['resume_strength']}/100"]
    ]
    
    summary_table = Table(summary_data, colWidths=[2*inch, 4*inch])
    summary_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#4B5563')),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    elements.append(summary_table)
    elements.append(Spacer(1, 20))
    
    # Section Completeness
    elements.append(Paragraph("Section Completeness", heading_style))
    sections_data = [[k.title() + ':', v] for k, v in analysis['sections'].items()]
    sections_table = Table(sections_data, colWidths=[2*inch, 4*inch])
    sections_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    elements.append(sections_table)
    elements.append(Spacer(1, 20))
    
    # Resume Metrics
    elements.append(Paragraph("Resume Metrics", heading_style))
    metrics_data = [
        ['Word Count:', f"{analysis['basic_metrics']['word_count']} words"],
        ['Estimated Reading Time:', f"{analysis['basic_metrics']['estimated_reading_time']} min"]
    ]
    metrics_table = Table(metrics_data, colWidths=[2.5*inch, 3.5*inch])
    metrics_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    elements.append(metrics_table)
    elements.append(Spacer(1, 20))
    
    # Quantification Suggestions
    elements.append(Paragraph("Quantification Suggestions", heading_style))
    elements.append(Paragraph(analysis['quantification'], normal_style))
    elements.append(Spacer(1, 20))
    
    # Detected Skills
    elements.append(Paragraph("Detected Skills", heading_style))
    skills_text = ', '.join(analysis['skills']) if analysis['skills'] else 'None detected'
    elements.append(Paragraph(skills_text, normal_style))
    elements.append(Spacer(1, 20))
    
    # Top Job Recommendations
    elements.append(Paragraph("Top Job Recommendations", heading_style))
    for job in analysis['job_recommendations']:
        job_text = f"• {job['role']} - {job['match']}% match"
        elements.append(Paragraph(job_text, normal_style))
    elements.append(Spacer(1, 20))
    
    # General Suggestions
    elements.append(Paragraph("General Suggestions", heading_style))
    for suggestion in analysis['suggestions']:
        elements.append(Paragraph(f"- {suggestion}", normal_style))
    
    # Footer with timestamp
    elements.append(Spacer(1, 30))
    footer_text = f"<i>Generated: {analysis['generated_at']}</i>"
    elements.append(Paragraph(footer_text, styles['Normal']))
    
    # Build PDF
    doc.build(elements)
    
    # Get PDF data
    buffer.seek(0)
    
    return send_file(
        buffer,
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f'resume_analysis_report_{datetime.now().strftime("%Y%m%d")}.pdf'
    )

@app.route('/api/export-resume-report-image', methods=['GET'])
def export_resume_report_image():
    """Generate and download image version of resume analysis report"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    if 'last_analysis' not in session:
        return jsonify({'error': 'No analysis found. Please analyze a resume first.'}), 400
    
    analysis = session['last_analysis']
    
    # Create image
    width, height = 800, 1100
    image = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(image)
    
    # Try to use a nicer font, fall back to default if not available
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
        heading_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
        text_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
    except:
        title_font = ImageFont.load_default()
        heading_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    y = 40
    
    # Title
    draw.text((width//2, y), "AI Resume Analyzer Report", font=title_font, fill='#000000', anchor='mt')
    y += 50
    
    # Summary
    draw.text((40, y), "Summary", font=heading_font, fill='#1F2937')
    y += 30
    draw.text((40, y), f"Name: {analysis['summary']['name']}", font=text_font, fill='#000000')
    y += 25
    draw.text((40, y), f"Email: {analysis['summary']['email'] or 'Not detected'}", font=text_font, fill='#000000')
    y += 25
    draw.text((40, y), f"Headline: {analysis['summary']['headline']}", font=text_font, fill='#000000')
    y += 25
    draw.text((40, y), f"ATS Score: {analysis['summary']['ats_score']}%", font=text_font, fill='#000000')
    y += 25
    draw.text((40, y), f"Resume Strength: {analysis['summary']['resume_strength']}/100", font=text_font, fill='#000000')
    y += 35
    
    # Section Completeness
    draw.text((40, y), "Section Completeness", font=heading_font, fill='#1F2937')
    y += 30
    for section_name, status in analysis['sections'].items():
        draw.text((40, y), f"{section_name.title()}: {status}", font=text_font, fill='#000000')
        y += 22
    y += 15
    
    # Resume Metrics
    draw.text((40, y), "Resume Metrics", font=heading_font, fill='#1F2937')
    y += 30
    draw.text((40, y), f"Word Count: {analysis['basic_metrics']['word_count']} words", font=text_font, fill='#000000')
    y += 22
    draw.text((40, y), f"Estimated Reading Time: {analysis['basic_metrics']['estimated_reading_time']} min", font=text_font, fill='#000000')
    y += 35
    
    # Quantification Suggestions
    draw.text((40, y), "Quantification Suggestions", font=heading_font, fill='#1F2937')
    y += 30
    # Wrap text if too long
    quant_text = analysis['quantification']
    if len(quant_text) > 80:
        quant_text = quant_text[:77] + "..."
    draw.text((40, y), quant_text, font=text_font, fill='#000000')
    y += 35
    
    # Detected Skills
    draw.text((40, y), "Detected Skills", font=heading_font, fill='#1F2937')
    y += 30
    skills_text = ', '.join(analysis['skills'][:10]) if analysis['skills'] else 'None detected'
    if len(skills_text) > 90:
        skills_text = skills_text[:87] + "..."
    draw.text((40, y), skills_text, font=text_font, fill='#000000')
    y += 35
    
    # Top Job Recommendations
    draw.text((40, y), "Top Job Recommendations", font=heading_font, fill='#1F2937')
    y += 30
    for job in analysis['job_recommendations'][:5]:
        draw.text((40, y), f"• {job['role']} - {job['match']}% match", font=text_font, fill='#000000')
        y += 22
    y += 15
    
    # General Suggestions
    draw.text((40, y), "General Suggestions", font=heading_font, fill='#1F2937')
    y += 30
    for suggestion in analysis['suggestions'][:5]:
        # Wrap long suggestions
        if len(suggestion) > 70:
            suggestion = suggestion[:67] + "..."
        draw.text((40, y), f"- {suggestion}", font=text_font, fill='#000000')
        y += 22
    
    # Footer
    y = height - 30
    draw.text((width//2, y), f"Generated: {analysis['generated_at']}", font=small_font, fill='#6B7280', anchor='mt')
    
    # Save to buffer
    buffer = BytesIO()
    image.save(buffer, format='PNG')
    buffer.seek(0)
    
    return send_file(
        buffer,
        mimetype='image/png',
        as_attachment=True,
        download_name=f'resume_analysis_report_{datetime.now().strftime("%Y%m%d")}.png'
    )

@app.route('/api/export-interview-report-pdf', methods=['GET'])
def export_interview_report_pdf():
    """Generate and download PDF version of interview analysis report"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    if 'last_interview_analysis' not in session:
        return jsonify({'error': 'No analysis found. Please complete an interview first.'}), 400
    
    analysis = session['last_interview_analysis']
    a = analysis.get('analysis', {})
    q = analysis.get('question_details', {})
    
    # Create PDF in memory
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter,
                        rightMargin=72, leftMargin=72,
                        topMargin=72, bottomMargin=18)
    
    elements = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#2563EB'),
        spaceAfter=30,
        alignment=1
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#1F2937'),
        spaceAfter=12,
        spaceBefore=20
    )
    
    normal_style = styles['Normal']
    normal_style.fontSize = 11
    
    # Title
    elements.append(Paragraph("AI Interview Analyzer Report", title_style))
    elements.append(Spacer(1, 12))
    
    # Question Details
    elements.append(Paragraph("Question Details", heading_style))
    question_data = [
        ['Question:', q.get('question', 'N/A')],
        ['Category:', q.get('category', 'N/A')],
        ['Difficulty:', q.get('difficulty', 'N/A')]
    ]
    q_table = Table(question_data, colWidths=[1.5*inch, 4.5*inch])
    q_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    elements.append(q_table)
    elements.append(Spacer(1, 20))
    
    # Performance Summary
    overall_score = a.get('overall_score', 0)
    elements.append(Paragraph("Performance Summary", heading_style))
    perf_data = [
        ['Overall Score:', f"{overall_score}/100"],
        ['Performance Level:', 'Senior' if overall_score >= 85 else 'Mid' if overall_score >= 70 else 'Beginner'],
        ['Feedback:', a.get('feedback_summary', 'N/A')]
    ]
    perf_table = Table(perf_data, colWidths=[2*inch, 4*inch])
    perf_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    elements.append(perf_table)
    elements.append(Spacer(1, 20))
    
    # Detailed Metrics
    elements.append(Paragraph("Detailed Performance Metrics", heading_style))
    metrics_data = [
        ['Fluency Score:', f"{a.get('fluency_score', 0)}/100"],
        ['Technical Score:', f"{a.get('technical_score', 0)}/100"],
        ['Confidence Score:', f"{a.get('confidence_score', 0)}/100"]
    ]
    metrics_table = Table(metrics_data, colWidths=[2.5*inch, 3.5*inch])
    metrics_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    elements.append(metrics_table)
    elements.append(Spacer(1, 20))
    
    # AI Detection
    elements.append(Paragraph("Answer Authenticity Check", heading_style))
    ai_data = [
        ['AI Generation Probability:', f"{a.get('ai_generated_probability', 0)}%"],
        ['Authenticity Remarks:', a.get('authenticity_remarks', 'N/A')]
    ]
    ai_table = Table(ai_data, colWidths=[2.5*inch, 3.5*inch])
    ai_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    elements.append(ai_table)
    elements.append(Spacer(1, 20))
    
    # Strengths
    elements.append(Paragraph("Strengths", heading_style))
    for strength in a.get('strengths', []):
        elements.append(Paragraph(f"✓ {strength}", normal_style))
    elements.append(Spacer(1, 15))
    
    # Areas for Improvement
    elements.append(Paragraph("Areas for Improvement", heading_style))
    for area in a.get('areas_for_improvement', []):
        elements.append(Paragraph(f"• {area}", normal_style))
    elements.append(Spacer(1, 15))
    
    # Suggestions
    elements.append(Paragraph("Actionable Suggestions", heading_style))
    for suggestion in a.get('suggestions', []):
        elements.append(Paragraph(f"→ {suggestion}", normal_style))
    
    # Footer
    elements.append(Spacer(1, 30))
    footer_text = f"<i>Generated: {analysis.get('generated_at', 'N/A')}</i>"
    elements.append(Paragraph(footer_text, styles['Normal']))
    
    doc.build(elements)
    buffer.seek(0)
    
    return send_file(
        buffer,
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f'interview_analysis_report_{datetime.now().strftime("%Y%m%d")}.pdf'
    )

@app.route('/api/export-interview-report-image', methods=['GET'])
def export_interview_report_image():
    """Generate and download image version of interview analysis report"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    if 'last_interview_analysis' not in session:
        return jsonify({'error': 'No analysis found. Please complete an interview first.'}), 400
    
    analysis = session['last_interview_analysis']
    a = analysis.get('analysis', {})
    q = analysis.get('question_details', {})
    
    # Create image
    width, height = 800, 1100
    image = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(image)
    
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
        heading_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
        text_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
    except:
        title_font = ImageFont.load_default()
        heading_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    y = 40
    
    # Title
    draw.text((width//2, y), "AI Interview Analyzer Report", font=title_font, fill='#000000', anchor='mt')
    y += 50
    
    # Question
    draw.text((40, y), "Question", font=heading_font, fill='#1F2937')
    y += 30
    question_text = q.get('question', 'N/A')
    if len(question_text) > 80:
        question_text = question_text[:77] + "..."
    draw.text((40, y), question_text, font=text_font, fill='#000000')
    y += 25
    draw.text((40, y), f"Category: {q.get('category', 'N/A')}", font=text_font, fill='#4B5563')
    y += 22
    draw.text((40, y), f"Difficulty: {q.get('difficulty', 'N/A')}", font=text_font, fill='#4B5563')
    y += 35
    
    # Performance Summary
    overall_score = a.get('overall_score', 0)
    draw.text((40, y), "Performance Summary", font=heading_font, fill='#1F2937')
    y += 30
    draw.text((40, y), f"Overall Score: {overall_score}/100", font=text_font, fill='#000000')
    y += 25
    level = 'Senior' if overall_score >= 85 else 'Mid' if overall_score >= 70 else 'Beginner'
    draw.text((40, y), f"Level: {level}", font=text_font, fill='#000000')
    y += 35
    
    # Metrics
    draw.text((40, y), "Detailed Metrics", font=heading_font, fill='#1F2937')
    y += 30
    draw.text((40, y), f"Fluency: {a.get('fluency_score', 0)}/100", font=text_font, fill='#000000')
    y += 22
    draw.text((40, y), f"Technical: {a.get('technical_score', 0)}/100", font=text_font, fill='#000000')
    y += 22
    draw.text((40, y), f"Confidence: {a.get('confidence_score', 0)}/100", font=text_font, fill='#000000')
    y += 35
    
    # AI Detection
    draw.text((40, y), "Authenticity Check", font=heading_font, fill='#1F2937')
    y += 30
    draw.text((40, y), f"AI Probability: {a.get('ai_generated_probability', 0)}%", font=text_font, fill='#000000')
    y += 22
    remarks = a.get('authenticity_remarks', 'N/A')
    if len(remarks) > 70:
        remarks = remarks[:67] + "..."
    draw.text((40, y), remarks, font=text_font, fill='#4B5563')
    y += 35
    
    # Strengths
    draw.text((40, y), "Strengths", font=heading_font, fill='#1F2937')
    y += 30
    for strength in a.get('strengths', [])[:3]:
        if len(strength) > 70:
            strength = strength[:67] + "..."
        draw.text((40, y), f"✓ {strength}", font=text_font, fill='#10B981')
        y += 22
    y += 15
    
    # Suggestions
    draw.text((40, y), "Suggestions", font=heading_font, fill='#1F2937')
    y += 30
    for suggestion in a.get('suggestions', [])[:4]:
        if len(suggestion) > 70:
            suggestion = suggestion[:67] + "..."
        draw.text((40, y), f"→ {suggestion}", font=text_font, fill='#000000')
        y += 22
    
    # Footer
    y = height - 30
    draw.text((width//2, y), f"Generated: {analysis.get('generated_at', 'N/A')}", font=small_font, fill='#6B7280', anchor='mt')
    
    buffer = BytesIO()
    image.save(buffer, format='PNG')
    buffer.seek(0)
    
    return send_file(
        buffer,
        mimetype='image/png',
        as_attachment=True,
        download_name=f'interview_analysis_report_{datetime.now().strftime("%Y%m%d")}.png'
    )

@app.route('/admin/users')
@require_role('admin')
def admin_users():
    """Admin view for user management"""
    conn = get_db_connection()
    users = conn.execute('''
        SELECT id, name, email, role, department, created_at 
        FROM users 
        ORDER BY created_at DESC
    ''').fetchall()
    conn.close()
    return render_template('admin/users.html', users=users)

@app.route('/admin/analytics')
@require_role('admin')
def admin_analytics():
    """Admin analytics dashboard"""
    conn = get_db_connection()
    
    # Get basic stats
    total_users = conn.execute('SELECT COUNT(*) FROM users').fetchone()[0]
    total_resumes = conn.execute('SELECT COUNT(*) FROM user_profiles WHERE resume_score > 0').fetchone()[0]
    
    # Role distribution
    role_stats = conn.execute('''
        SELECT role, COUNT(*) as count 
        FROM users 
        GROUP BY role
    ''').fetchall()
    
    conn.close()
    
    return render_template('admin/analytics.html', 
                         total_users=total_users,
                         total_resumes=total_resumes,
                         role_stats=role_stats)

@app.route('/tp/students')
@require_role('tp_department')
def tp_students():
    """T&P department view for student management"""
    conn = get_db_connection()
    students = conn.execute('''
        SELECT u.id, u.name, u.email, u.created_at, 
               up.resume_score, up.interview_score
        FROM users u
        LEFT JOIN user_profiles up ON u.id = up.user_id
        WHERE u.role = 'student'
        ORDER BY u.created_at DESC
    ''').fetchall()
    conn.close()
    return render_template('tp/students.html', students=students)

# ==================== NEW INNOVATIVE FEATURES ====================

# Initialize new feature modules
try:
    career_predictor = CareerPredictor()
    trend_predictor = TrendPredictor()
    rejection_analyzer = RejectionAnalyzer()
    culture_analyzer = CultureAnalyzer()
    emotion_analyzer = EmotionAnalyzer()
    salary_negotiator = SalaryNegotiator()
    peer_matcher = PeerMatcher()
    interview_buddy = InterviewBuddy()
    print("✅ All 8 innovative features initialized successfully!")
except Exception as e:
    print(f"⚠️ Warning: Some features may not be available: {e}")
    career_predictor = None
    trend_predictor = None
    rejection_analyzer = None
    culture_analyzer = None
    emotion_analyzer = None
    salary_negotiator = None
    peer_matcher = None
    interview_buddy = None

# Career Path Predictor
@app.route('/career-path')
@login_required
def career_path():
    return render_template('career_path.html')

@app.route('/api/predict-career', methods=['POST'])
@login_required
def predict_career():
    try:
        if not career_predictor:
            return jsonify({'success': False, 'error': 'Feature not available'})
        data = request.json
        prediction = career_predictor.predict_career_path(data)
        return jsonify({'success': True, 'prediction': prediction})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

# Industry Trends
@app.route('/industry-trends')
@login_required
def industry_trends():
    return render_template('industry_trends.html')

@app.route('/api/analyze-industry-trends', methods=['POST'])
@login_required
def analyze_industry_trends():
    try:
        if not trend_predictor:
            return jsonify({'success': False, 'error': 'Feature not available'})
        data = request.json
        analysis = trend_predictor.analyze_industry_trends(
            industry=data.get('industry', 'Technology'),
            role=data.get('role'),
            experience_level=data.get('experience_level', 'mid'),
            region=data.get('region', 'global')
        )
        return jsonify({'success': True, 'analysis': analysis})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

# Rejection Insights
@app.route('/rejection-insights')
@login_required
def rejection_insights():
    return render_template('rejection_insights.html')

@app.route('/api/analyze-rejections', methods=['POST'])
@login_required
def analyze_rejections():
    try:
        if not rejection_analyzer:
            return jsonify({'success': False, 'error': 'Feature not available'})
        data = request.json
        analysis = rejection_analyzer.analyze_rejections(data.get('rejections', []))
        return jsonify({'success': True, 'analysis': analysis})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

# Culture Fit Analyzer
@app.route('/culture-fit')
@login_required
def culture_fit():
    return render_template('culture_fit.html')

@app.route('/api/analyze-culture-fit', methods=['POST'])
@login_required
def analyze_culture_fit():
    try:
        if not culture_analyzer:
            return jsonify({'success': False, 'error': 'Feature not available'})
        data = request.json
        analysis = culture_analyzer.analyze_culture_fit(
            user_values=data.get('user_values', []),
            work_environment_preference=data.get('work_environment_preference'),
            company_size_preference=data.get('company_size_preference'),
            company_name=data.get('company_name'),
            industry=data.get('industry'),
            company_description=data.get('company_description'),
            role=data.get('role'),
            additional_notes=data.get('additional_notes')
        )
        return jsonify({'success': True, 'analysis': analysis})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

# Emotion & Confidence Analyzer
@app.route('/emotion-analysis')
@login_required
def emotion_analysis():
    return render_template('emotion_analysis.html')

@app.route('/api/analyze-emotion', methods=['POST'])
@login_required
def analyze_emotion():
    try:
        if not emotion_analyzer:
            return jsonify({'success': False, 'error': 'Feature not available'})
        data = request.json
        text_response = data.get('text_response', '')
        analysis = emotion_analyzer.analyze_text_emotion(text_response)
        return jsonify({'success': True, 'analysis': analysis})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

# Salary Negotiation Simulator
@app.route('/salary-negotiator')
@login_required
def salary_negotiator_page():
    return render_template('salary_negotiator.html')

@app.route('/api/start-negotiation', methods=['POST'])
@login_required
def start_negotiation():
    try:
        if not salary_negotiator:
            return jsonify({'success': False, 'error': 'Feature not available'})
        data = request.json
        result = salary_negotiator.start_negotiation(data)
        return jsonify({'success': True, 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/negotiate-response', methods=['POST'])
@login_required
def negotiate_response():
    try:
        if not salary_negotiator:
            return jsonify({'success': False, 'error': 'Feature not available'})
        data = request.json
        user_message = data.get('message', '')
        response = salary_negotiator.respond_to_candidate(user_message)
        return jsonify({'success': True, 'response': response})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

# Peer Interview Practice Matching
@app.route('/peer-matching')
@login_required
def peer_matching():
    return render_template('peer_matching.html')

@app.route('/api/find-peer-matches', methods=['POST'])
@login_required
def find_peer_matches():
    try:
        if not peer_matcher:
            return jsonify({'success': False, 'error': 'Feature not available'})
        data = request.json
        user_profile = data.get('user_profile', {})
        # In a real app, fetch available users from database
        available_users = data.get('available_users', [])
        matches = peer_matcher.find_matches(user_profile, available_users)
        return jsonify({'success': True, 'matches': matches})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

# AI Interview Buddy
@app.route('/interview-buddy')
@login_required
def interview_buddy_page():
    return render_template('interview_buddy.html')

@app.route('/api/start-buddy-session', methods=['POST'])
@login_required
def start_buddy_session():
    try:
        if not interview_buddy:
            return jsonify({'success': False, 'error': 'Feature not available'})
        data = request.json
        session_info = interview_buddy.start_interview_session(data)
        return jsonify({'success': True, 'session': session_info})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/get-buddy-help', methods=['POST'])
@login_required
def get_buddy_help():
    try:
        if not interview_buddy:
            return jsonify({'success': False, 'error': 'Feature not available'})
        data = request.json
        question = data.get('question', '')
        help_response = interview_buddy.get_real_time_help(question)
        return jsonify({'success': True, 'help': help_response})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

# ==================== END NEW FEATURES ====================

if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=5070, debug=debug_mode)
