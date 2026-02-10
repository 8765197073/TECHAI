"""
AI Automation Dashboard - Interactive Web Interface
Features: Multiple skill sets, AI agents, automation capabilities
Authentication: Secure login/registration system
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import json
import re
import os
from functools import wraps
from dotenv import load_dotenv
from database import get_db_connection, init_db
from email_service import generate_otp, send_otp_email, send_otp_sms, send_otp_dual, verify_otp, save_otp_to_db, validate_phone_number, validate_email_format

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__, template_folder='templates', static_folder='static')

# Database Initialization
init_db()

# Security Configuration
app.config['SECRET_KEY'] = 'TeachAI_Secure_Key_2026_EduTech'
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)

# In-memory User Database (In production, use a real database like PostgreSQL/MongoDB)
USERS_DB = {}

# Student Profiles Database
STUDENT_PROFILES = {}

# AI Skills & Automation Data - Enhanced for Students
AI_SKILLS = {
    "programming": {
        "name": "💻 Programming Fundamentals",
        "icon": "code",
        "level": "Beginner to Advanced",
        "description": "Master Python, JavaScript, and more",
        "color": "#6c5ce7",
        "agents": [
            {
                "id": "python_tutor",
                "name": "Python Learning Assistant",
                "description": "Interactive Python tutorials and exercises",
                "features": ["Syntax Guide", "Code Examples", "Debugging Help", "Best Practices"],
                "status": "active",
                "difficulty": "Beginner",
                "learningTime": "2-3 weeks"
            },
            {
                "id": "code_reviewer",
                "name": "AI Code Reviewer",
                "description": "Get instant feedback on your code",
                "features": ["Code Analysis", "Optimization Tips", "Error Detection", "Quality Score"],
                "status": "active",
                "difficulty": "Intermediate",
                "learningTime": "1-2 weeks"
            },
            {
                "id": "project_builder",
                "name": "Project Builder Guide",
                "description": "Build real-world projects step by step",
                "features": ["Project Templates", "Milestones", "Code Snippets", "Full Solutions"],
                "status": "active",
                "difficulty": "Advanced",
                "learningTime": "4-8 weeks"
            }
        ]
    },
    "data_science": {
        "name": "📊 Data Science & Analytics",
        "icon": "bar-chart-2",
        "level": "Intermediate to Advanced",
        "description": "Excel in data analysis and visualization",
        "color": "#00b894",
        "agents": [
            {
                "id": "data_analyzer",
                "name": "Data Analysis Expert",
                "description": "Learn data manipulation and analysis",
                "features": ["Pandas Guide", "Data Cleaning", "Statistical Analysis", "Visualizations"],
                "status": "active",
                "difficulty": "Intermediate",
                "learningTime": "3-4 weeks"
            },
            {
                "id": "ml_guide",
                "name": "Machine Learning Guide",
                "description": "Master ML algorithms and models",
                "features": ["Algorithm Explanations", "Implementation Help", "Dataset Resources", "Evaluation Metrics"],
                "status": "active",
                "difficulty": "Advanced",
                "learningTime": "6-8 weeks"
            },
            {
                "id": "viz_master",
                "name": "Visualization Master",
                "description": "Create stunning data visualizations",
                "features": ["Chart Types", "Design Principles", "Tools & Libraries", "Interactive Dashboards"],
                "status": "active",
                "difficulty": "Intermediate",
                "learningTime": "2-3 weeks"
            }
        ]
    },
    "mathematics": {
        "name": "🧮 Mathematics & Calculus",
        "icon": "calculator",
        "level": "Beginner to Advanced",
        "description": "Build strong mathematical foundations",
        "color": "#fdcb6e",
        "agents": [
            {
                "id": "calc_tutor",
                "name": "Calculus Tutor",
                "description": "Master derivatives, integrals, and limits",
                "features": ["Step-by-step Solutions", "Visual Explanations", "Problem Sets", "Proofs"],
                "status": "active",
                "difficulty": "Intermediate",
                "learningTime": "4-6 weeks"
            },
            {
                "id": "linear_algebra",
                "name": "Linear Algebra Assistant",
                "description": "Understand matrices, vectors, and transforms",
                "features": ["Matrix Operations", "Eigenvalues", "Applications", "Interactive Visualizations"],
                "status": "active",
                "difficulty": "Advanced",
                "learningTime": "5-7 weeks"
            },
            {
                "id": "problem_solver",
                "name": "Math Problem Solver",
                "description": "Solve and explain complex math problems",
                "features": ["Multiple Approaches", "Detailed Steps", "Topic Coverage", "Practice Exams"],
                "status": "active",
                "difficulty": "Intermediate",
                "learningTime": "Ongoing"
            }
        ]
    },
    "web_development": {
        "name": "🌐 Web Development",
        "icon": "globe",
        "level": "Beginner to Advanced",
        "description": "Build modern, responsive websites",
        "color": "#a29bfe",
        "agents": [
            {
                "id": "frontend_master",
                "name": "Frontend Specialist",
                "description": "HTML, CSS, JavaScript web design",
                "features": ["Responsive Design", "CSS Animations", "DOM Manipulation", "Layout Techniques"],
                "status": "active",
                "difficulty": "Beginner",
                "learningTime": "3-4 weeks"
            },
            {
                "id": "backend_guide",
                "name": "Backend Developer Guide",
                "description": "Server-side development and databases",
                "features": ["API Design", "Database Query", "Authentication", "Scalability"],
                "status": "active",
                "difficulty": "Intermediate",
                "learningTime": "4-6 weeks"
            },
            {
                "id": "fullstack_dev",
                "name": "Full-Stack Project Coach",
                "description": "Build complete web applications",
                "features": ["Architecture Design", "Framework Selection", "Deployment", "Best Practices"],
                "status": "active",
                "difficulty": "Advanced",
                "learningTime": "8-12 weeks"
            }
        ]
    },
    "ai_ml": {
        "name": "🤖 AI & Machine Learning",
        "icon": "brain",
        "level": "Advanced",
        "description": "Explore cutting-edge AI technologies",
        "color": "#ff7675",
        "agents": [
            {
                "id": "nlp_guide",
                "name": "NLP Specialist",
                "description": "Natural Language Processing mastery",
                "features": ["Tokenization", "Embeddings", "Transformer Models", "Real-world Applications"],
                "status": "active",
                "difficulty": "Advanced",
                "learningTime": "6-8 weeks"
            },
            {
                "id": "cv_mentor",
                "name": "Computer Vision Mentor",
                "description": "Image processing and deep learning",
                "features": ["Image Filtering", "CNN Architecture", "Object Detection", "Image Generation"],
                "status": "active",
                "difficulty": "Advanced",
                "learningTime": "6-8 weeks"
            },
            {
                "id": "ai_ethics",
                "name": "AI Ethics & Responsibility",
                "description": "Understand responsible AI development",
                "features": ["Bias Detection", "Fairness Metrics", "Privacy Preservation", "Compliance"],
                "status": "active",
                "difficulty": "Advanced",
                "learningTime": "2-3 weeks"
            }
        ]
    },
    "competitive": {
        "name": "🏆 Competitive Programming",
        "icon": "target",
        "level": "Beginner to Advanced",
        "description": "Ace coding interviews and contests",
        "color": "#00cec9",
        "agents": [
            {
                "id": "dsa_master",
                "name": "Data Structures Expert",
                "description": "Master Arrays, Trees, Graphs, and more",
                "features": ["Algorithm Visualization", "Complexity Analysis", "Interview Problems", "Code Templates"],
                "status": "active",
                "difficulty": "Intermediate",
                "learningTime": "6-8 weeks"
            },
            {
                "id": "interview_prep",
                "name": "Interview Preparation Coach",
                "description": "Get ready for tech interviews",
                "features": ["Common Questions", "Mock Interviews", "Behavioral Tips", "Company-Specific Problems"],
                "status": "active",
                "difficulty": "Advanced",
                "learningTime": "4-6 weeks"
            },
            {
                "id": "contest_guide",
                "name": "Competitive Contest Guide",
                "description": "Train for coding competitions",
                "features": ["Practice Problems", "Time Management", "Strategy Tips", "Contest Platforms"],
                "status": "active",
                "difficulty": "Advanced",
                "learningTime": "Ongoing"
            }
        ]
    }
}

# ============================================
# Authentication Helper Functions
# ============================================

def login_required(f):
    """Decorator to require login for routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            if request.method == 'GET':
                return redirect(url_for('login'))
            else:
                return jsonify({'message': 'Unauthorized'}), 401
        return f(*args, **kwargs)
    return decorated_function

def is_valid_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def is_strong_password(password):
    """Check if password meets security requirements"""
    if len(password) < 8:
        return False, "Password must be at least 8 characters"
    if not re.search(r'[a-z]', password):
        return False, "Password must contain lowercase letters"
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain uppercase letters"
    if not re.search(r'[0-9]', password):
        return False, "Password must contain numbers"
    return True, "Password is strong"

# ============================================
# Authentication Routes
# ============================================

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Student login page"""
    if request.method == 'POST':
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Student registration page"""
    if request.method == 'POST':
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/verify-otp')
def verify_otp_page():
    """OTP verification page"""
    email = request.args.get('email', '')
    if not email:
        return redirect(url_for('register'))
    return render_template('verify_otp.html', email=email)

@app.route('/logout')
def logout():
    """Logout the current user"""
    session.clear()
    return redirect(url_for('login'))

@app.route('/student-profile')
@login_required
def student_profile():
    """Student profile page"""
    user_id = session.get('user_id')
    profile = STUDENT_PROFILES.get(user_id, {})
    return render_template('student.html', profile=profile)

# ============================================
# API Authentication Endpoints
# ============================================

@app.route('/api/auth/login', methods=['POST'])
def api_login():
    """API endpoint for login - generates 4-digit OTP for verification"""
    data = request.json
    login_credential = data.get('email', '').strip().lower()  # Can be email or phone
    password = data.get('password', '')

    # Validation with detailed messages
    if not login_credential:
        return jsonify({
            'message': 'Email or Phone number is required',
            'expected': 'Please enter your registered email (student@example.com) or phone number ((555) 123-4567)',
            'field': 'email'
        }), 400

    if not password:
        return jsonify({
            'message': 'Password is required',
            'expected': 'Password must be at least 8 characters with uppercase, lowercase, and numbers',
            'field': 'password'
        }), 400

    # Check if login credential is phone or email
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Try to find user by email first
    cursor.execute('SELECT * FROM users WHERE LOWER(email) = ?', (login_credential,))
    user = cursor.fetchone()
    
    # If not found by email, try phone number
    if not user and login_credential.replace('(', '').replace(')', '').replace('-', '').isdigit():
        cursor.execute('SELECT * FROM users WHERE phone_number LIKE ?', (f'%{login_credential}%',))
        user = cursor.fetchone()
    
    conn.close()

    if not user:
        return jsonify({
            'message': 'Account not found with this email or phone number',
            'expected': 'Please enter valid registered credentials. If not registered, create an account first',
            'hint': 'Make sure you\'re using the exact email or phone number you registered with'
        }), 401
    
    # Verify password
    if not check_password_hash(user['password_hash'], password):
        return jsonify({
            'message': 'Incorrect password',
            'expected': 'Password is case-sensitive. Please check your caps lock and try again',
            'hint': 'Forgot your password? Contact support@teachai.com',
            'attempts_left': 3
        }), 401

    # Check if user is verified (must have completed registration OTP)
    if not user['is_verified']:
        return jsonify({
            'message': 'Account not fully verified',
            'expected': 'Please complete the registration OTP verification process first',
            'action': 'Need to verify your email? Go to registration page'
        }), 403

    # Generate 4-digit OTP for login (different from registration's 6-digit)
    otp_code = generate_otp(length=4)
    save_otp_to_db(user['email'], otp_code)
    
    # Send OTP to both email and SMS
    send_otp_dual(user['email'], user['phone_number'], otp_code)

    # Store temporary login state in session
    session['login_email'] = user['email']
    session['login_verified'] = False

    return jsonify({
        'message': '✅ 4-digit verification code sent to your email and phone number',
        'redirect': url_for('verify_login_otp_page', email=user['email'], show_otp='true'),
        'details': {
            'email': user['email'],
            'phone_masked': f"***{user['phone_number'][-4:]}" if user['phone_number'] else "None"
        }
    }), 200

@app.route('/verify-login-otp')
def verify_login_otp_page():
    """OTP verification page for login"""
    email = request.args.get('email', '')
    if not email:
        return redirect(url_for('login'))
    return render_template('verify_login_otp.html', email=email)

@app.route('/api/auth/verify-login-otp', methods=['POST'])
def api_verify_login_otp():
    """API endpoint to verify OTP during login"""
    data = request.json
    email = data.get('email', '').strip().lower()
    otp_code = data.get('otp_code', '').strip()

    if not email or not otp_code:
        return jsonify({'message': 'Email and OTP are required'}), 400

    # Verify OTP
    is_verified, message = verify_otp(email, otp_code)
    
    if not is_verified:
        return jsonify({'message': message}), 401

    # Get user from database
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, first_name, last_name FROM users WHERE email = ?', (email,))
    user_record = cursor.fetchone()
    
    cursor.execute('SELECT interest FROM student_interests WHERE user_id = ?', (user_record['id'],))
    interests = [row['interest'] for row in cursor.fetchall()]
    
    cursor.execute('SELECT learning_level FROM users WHERE id = ?', (user_record['id'],))
    level_record = cursor.fetchone()
    learning_level = level_record['learning_level'] if level_record else 'beginner'
    
    conn.close()

    if not user_record:
        return jsonify({'message': 'User not found'}), 404

    # Create session
    session['user_id'] = f"user_{user_record['id']}"
    session['email'] = email
    session['name'] = f"{user_record['first_name']} {user_record['last_name']}".strip()
    session['interests'] = interests
    session['learning_level'] = learning_level
    session['login_email'] = None
    session['login_verified'] = True

    return jsonify({
        'message': 'Login successful',
        'redirect': url_for('dashboard')
    }), 200

@app.route('/api/auth/register', methods=['POST'])
def api_register():
    """API endpoint for registration - saves data and generates 6-digit OTP"""
    data = request.json

    # Extract and validate data
    email = data.get('email', '').strip().lower()
    password = data.get('password', '')
    confirm_password = data.get('confirm_password', '')
    full_name = data.get('full_name', '').strip()
    age = data.get('age')
    learning_level = data.get('learning_level', '')
    interests = data.get('interests', [])
    phone_number = data.get('phone_number', '').strip()

    # Comprehensive Validation with error messages
    if not full_name:
        return jsonify({
            'message': 'Full name is required',
            'expected': 'Please enter your full name (First Name Last Name)',
            'field': 'full_name'
        }), 400

    if not email:
        return jsonify({
            'message': 'Email is required',
            'expected': 'Enter a valid email: student@example.com',
            'field': 'email'
        }), 400

    is_valid, error_msg = validate_email_format(email)
    if not is_valid:
        return jsonify({
            'message': error_msg or 'Invalid email format',
            'expected': 'Email must be in format: student@example.com',
            'field': 'email',
            'hint': 'Use a valid educational or personal email address'
        }), 400

    if not password:
        return jsonify({
            'message': 'Password is required',
            'field': 'password'
        }), 400

    if password != confirm_password:
        return jsonify({
            'message': 'Passwords do not match',
            'expected': 'Both password fields must be identical',
            'field': 'confirm_password'
        }), 400

    is_strong, msg = is_strong_password(password)
    if not is_strong:
        return jsonify({
            'message': msg,
            'expected': 'Password must have: 8+ chars, uppercase, lowercase, number, and special character',
            'field': 'password',
            'hint': 'Example: MyPassword123!'
        }), 400

    if not age:
        return jsonify({
            'message': 'Age is required',
            'expected': 'Enter your age (must be 13 or older)',
            'field': 'age'
        }), 400

    try:
        age_int = int(age)
    except ValueError:
        return jsonify({
            'message': 'Age must be a valid number',
            'expected': 'Enter a numeric age between 13 and 120',
            'field': 'age'
        }), 400

    if age_int < 13:
        return jsonify({
            'message': 'Minimum age requirement not met',
            'expected': 'You must be at least 13 years old to register',
            'field': 'age',
            'hint': 'Ask a parent or guardian for permission'
        }), 400

    if age_int > 120:
        return jsonify({
            'message': 'Invalid age entered',
            'expected': 'Please enter a realistic age',
            'field': 'age'
        }), 400

    if not learning_level:
        return jsonify({
            'message': 'Learning level is required',
            'expected': 'Select one: Beginner, Intermediate, Advanced, or Expert',
            'field': 'learning_level'
        }), 400

    if not interests or len(interests) == 0:
        return jsonify({
            'message': 'At least one interest must be selected',
            'expected': 'Choose your learning interests (Web Dev, Data Science, AI/ML, Mobile Dev, etc.)',
            'field': 'interests',
            'min_required': 1
        }), 400

    # Optional: Validate phone number if provided
    if phone_number:
        is_valid_phone, phone_error = validate_phone_number(phone_number)
        if not is_valid_phone:
            return jsonify({
                'message': phone_error,
                'expected': 'Phone: (555) 123-4567 or +1-555-123-4567 (optional)',
                'field': 'phone_number'
            }), 400

    # Check if email already exists in SQLite database
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, email, is_verified FROM users WHERE LOWER(email) = ?', (email,))
    existing_user = cursor.fetchone()

    if existing_user:
        # If user already verified, block duplicate registration
        if existing_user['is_verified'] == 1:
            conn.close()
            return jsonify({
                'message': 'Email is already registered',
                'expected': 'This email is already linked to an account',
                'field': 'email',
                'hint': 'Use a different email or go to login if you already have an account',
                'action': 'login'
            }), 409

        # If user exists but not verified, update the existing record with new details and resend OTP
        user_id = existing_user['id']
        password_hash = generate_password_hash(password)
        first_name = full_name.split()[0]
        last_name = ' '.join(full_name.split()[1:]) if len(full_name.split()) > 1 else ''

        cursor.execute('''
            UPDATE users SET password_hash = ?, first_name = ?, last_name = ?, age = ?, phone_number = ?, learning_level = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (password_hash, first_name, last_name, age_int, phone_number, learning_level, user_id))

        # Ensure student_profiles exists
        cursor.execute('SELECT id FROM student_profiles WHERE user_id = ?', (user_id,))
        profile_exists = cursor.fetchone()
        if not profile_exists:
            cursor.execute('''
                INSERT INTO student_profiles (user_id, bio, avatar_url, courses_enrolled, learning_hours, certifications)
                VALUES (?, '', '', 0, 0, 0)
            ''', (user_id,))

        # Replace interests
        cursor.execute('DELETE FROM student_interests WHERE user_id = ?', (user_id,))
        for interest in interests:
            cursor.execute('INSERT INTO student_interests (user_id, interest) VALUES (?, ?)', (user_id, interest))

        conn.commit()

        # Generate and send new 6-digit OTP
        otp_code = generate_otp(length=6)
        save_otp_to_db(email, otp_code)
        send_otp_dual(email, phone_number, otp_code)

        # Update in-memory fallback stores
        user_id_str = f"user_{user_id}"
        USERS_DB[email] = {
            'id': user_id_str,
            'email': email,
            'name': full_name,
            'password_hash': password_hash,
            'created_at': datetime.now().isoformat()
        }

        STUDENT_PROFILES[user_id_str] = {
            'first_name': first_name,
            'last_name': last_name,
            'email': email,
            'age': age_int,
            'learning_level': learning_level,
            'interests': interests,
            'join_date': datetime.now().strftime('%B %d, %Y'),
            'bio': '',
            'courses_enrolled': 0,
            'learning_hours': 0,
            'certifications': 0,
            'phone_number': phone_number
        }

        conn.close()

        return jsonify({
            'message': '✅ Registration resumed. 6-digit verification code sent to your email and phone.',
            'redirect': url_for('verify_otp_page', email=email, resent=1, show_otp='true'),
            'details': {
                'email': email,
                'phone_masked': f"***{phone_number[-4:]}" if phone_number else "Not provided",
                'otp_sent_to': ['Email', 'SMS'] if phone_number else ['Email']
            },
            'expected_action': 'Check your email and phone for the 6-digit verification code'
        }), 200

    # Create new user in SQLite database
    password_hash = generate_password_hash(password)
    cursor.execute('''
        INSERT INTO users (email, password_hash, first_name, last_name, age, phone_number, learning_level, is_verified)
        VALUES (?, ?, ?, ?, ?, ?, ?, 0)
    ''', (email, password_hash, full_name.split()[0], 
          ' '.join(full_name.split()[1:]) if len(full_name.split()) > 1 else '',
          age_int, phone_number, learning_level))
    
    user_id = cursor.lastrowid
    
    # Create student profile
    cursor.execute('''
        INSERT INTO student_profiles (user_id, bio, avatar_url, courses_enrolled, learning_hours, certifications)
        VALUES (?, '', '', 0, 0, 0)
    ''', (user_id,))
    
    # Save interests
    for interest in interests:
        cursor.execute('''
            INSERT INTO student_interests (user_id, interest)
            VALUES (?, ?)
        ''', (user_id, interest))
    
    conn.commit()
    conn.close()

    # Generate 6-digit OTP for registration
    otp_code = generate_otp(length=6)
    save_otp_to_db(email, otp_code)
    
    # Send OTP to both email and SMS
    send_otp_dual(email, phone_number, otp_code)

    # Also save temporarily in old USERS_DB for backward compatibility
    user_id_str = f"user_{user_id}"
    USERS_DB[email] = {
        'id': user_id_str,
        'email': email,
        'name': full_name,
        'password_hash': password_hash,
        'created_at': datetime.now().isoformat()
    }

    STUDENT_PROFILES[user_id_str] = {
        'first_name': full_name.split()[0],
        'last_name': ' '.join(full_name.split()[1:]) if len(full_name.split()) > 1 else '',
        'email': email,
        'age': age_int,
        'learning_level': learning_level,
        'interests': interests,
        'join_date': datetime.now().strftime('%B %d, %Y'),
        'bio': '',
        'courses_enrolled': 0,
        'learning_hours': 0,
        'certifications': 0,
        'phone_number': phone_number
    }

    return jsonify({
        'message': '✅ Registration successful! 6-digit verification code sent to your email and phone.',
        'redirect': url_for('verify_otp_page', email=email, show_otp='true'),
        'details': {
            'email': email,
            'phone_masked': f"***{phone_number[-4:]}" if phone_number else "Not provided",
            'otp_sent_to': ['Email', 'SMS'] if phone_number else ['Email']
        },
        'expected_action': 'Check your email and phone for the 6-digit verification code'
    }), 201

@app.route('/api/auth/verify-otp', methods=['POST'])
def api_verify_otp():
    """API endpoint to verify OTP"""
    data = request.json
    email = data.get('email', '').strip().lower()
    otp_code = data.get('otp_code', '').strip()

    if not email or not otp_code:
        return jsonify({'message': 'Email and OTP are required'}), 400

    # Verify OTP
    is_verified, message = verify_otp(email, otp_code)
    
    if not is_verified:
        return jsonify({'message': message}), 401

    # Update user as verified in database
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET is_verified = 1 WHERE email = ?', (email,))
    conn.commit()
    
    # Get user ID for session
    cursor.execute('SELECT id, first_name, last_name, learning_level FROM users WHERE email = ?', (email,))
    user_record = cursor.fetchone()
    
    if user_record:
        # Get interests
        cursor.execute('SELECT interest FROM student_interests WHERE user_id = ?', (user_record['id'],))
        interests = [row['interest'] for row in cursor.fetchall()]
    else:
        interests = []
    
    conn.close()

    if not user_record:
        return jsonify({'message': 'User not found'}), 404
    # Create session
    session['user_id'] = f"user_{user_record['id']}"
    session['email'] = email
    session['name'] = f"{user_record['first_name']} {user_record['last_name']}".strip()
    session['interests'] = interests
    session['learning_level'] = user_record['learning_level']

    return jsonify({
        'message': 'Email verified successfully',
        'redirect': url_for('dashboard')
    }), 200

@app.route('/api/auth/resend-otp', methods=['POST'])
def api_resend_otp():
    """API endpoint to resend OTP"""
    data = request.json
    email = data.get('email', '').strip().lower() or session.get('email', '').strip().lower()

    if not email:
        return jsonify({'message': 'Email is required'}), 400

    # Check if email exists
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id FROM users WHERE email = ?', (email,))
    user_record = cursor.fetchone()
    conn.close()

    if not user_record:
        return jsonify({'message': 'Email not found'}), 404

    # Generate and send new OTP
    otp_code = generate_otp()
    save_otp_to_db(email, otp_code)
    send_otp_email(email, otp_code)

    return jsonify({
        'message': 'OTP resent successfully. Check your email.',
        'email': email
    }), 200


@app.route('/_debug/get-latest-otp')
def debug_get_latest_otp():
    """Debug endpoint to return the latest OTP for an email (development only)"""
    if not app.debug:
        return jsonify({'error': 'disabled'}), 403
    email = request.args.get('email', '').strip().lower()
    if not email:
        return jsonify({'error': 'email required'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT otp_code FROM otp_verifications WHERE LOWER(email) = ? ORDER BY id DESC LIMIT 1', (email,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return jsonify({'found': False}), 200
    return jsonify({'found': True, 'otp': row['otp_code']}), 200


@app.route('/api/otp/send', methods=['POST'])
def api_send_otp():
    """Generate a unique 6-digit OTP, save it, send via email and SMS, and return a visual preview."""
    data = request.json or {}
    email = (data.get('email') or '').strip().lower()
    phone = (data.get('phone_number') or '').strip()
    purpose = data.get('purpose', 'registration')

    # Basic validation
    if not email:
        return jsonify({'success': False, 'message': 'Email is required', 'field': 'email'}), 400
    ok, err = validate_email_format(email)
    if not ok:
        return jsonify({'success': False, 'message': err, 'field': 'email'}), 400

    if phone:
        okp, errp = validate_phone_number(phone)
        if not okp:
            return jsonify({'success': False, 'message': errp, 'field': 'phone_number'}), 400

    # Determine OTP length by purpose (6 for registration/default, 4 for login)
    otp_length = 4 if str(purpose).lower() == 'login' else 6
    otp_code = generate_otp(otp_length)

    # Save OTP to DB
    saved = save_otp_to_db(email, otp_code)
    if not saved:
        return jsonify({'success': False, 'message': 'Failed to save OTP'}), 500

    # Send channels
    sms_sent = False
    email_sent = False
    if phone:
        try:
            sms_sent = send_otp_sms(phone, otp_code)
        except Exception as e:
            sms_sent = False
    try:
        email_sent = send_otp_email(email, otp_code)
    except Exception:
        email_sent = False

    # Build a visual preview for SMS
    sms_preview = f"Your TeachAI verification code is: {otp_code}. Valid for 10 minutes."
    sms_visual_html = f'<div style="font-family:system-ui,Segoe UI,Roboto;max-width:360px;border:1px solid #e6e6e6;border-radius:12px;padding:12px;background:#fff"><div style="font-size:12px;color:#888;margin-bottom:8px">TeachAI</div><div style="font-size:18px;font-weight:600;color:#222">{sms_preview}</div><div style="font-size:11px;color:#999;margin-top:8px">To: {phone or email}</div></div>'

    return jsonify({
        'success': True,
        'message': 'OTP generated and dispatched (or printed in demo mode)',
        'email_sent': bool(email_sent),
        'sms_sent': bool(sms_sent),
        'sms_preview': sms_preview,
        'sms_visual_html': sms_visual_html
    }), 200


@app.route('/otp-gate')
def otp_gate():
    """Render a quick OTP gate page where OTP is displayed visibly and verification opens the app."""
    return render_template('otp_gate.html')


@app.route('/login-otp-gate')
def login_otp_gate():
    """Render login OTP gate for 4-digit login OTPs"""
    return render_template('login_otp_gate.html')

@app.route('/api/auth/change-password', methods=['POST'])
@login_required
def api_change_password():
    """API endpoint to change password"""
    data = request.json
    user_email = session.get('email')
    current_password = data.get('current_password', '')
    new_password = data.get('new_password', '')

    if not user_email or user_email not in USERS_DB:
        return jsonify({'message': 'User not found'}), 404

    user = USERS_DB[user_email]

    # Verify current password
    if not check_password_hash(user['password_hash'], current_password):
        return jsonify({'message': 'Current password is incorrect'}), 401

    # Validate new password
    is_strong, msg = is_strong_password(new_password)
    if not is_strong:
        return jsonify({'message': msg}), 400

    # Update password
    user['password_hash'] = generate_password_hash(new_password)

    return jsonify({'message': 'Password changed successfully'}), 200

@app.route('/api/auth/delete-account', methods=['POST'])
@login_required
def api_delete_account():
    """API endpoint to delete account"""
    user_id = session.get('user_id')
    user_email = session.get('email')

    # Remove user and profile
    if user_email in USERS_DB:
        del USERS_DB[user_email]
    if user_id in STUDENT_PROFILES:
        del STUDENT_PROFILES[user_id]

    session.clear()

    return jsonify({'message': 'Account deleted successfully'}), 200

@app.route('/')
@app.route('/dashboard')
def dashboard():
    """Main dashboard page"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', skills=AI_SKILLS)

@app.route('/api/skills')
def get_skills():
    """API endpoint for skills"""
    return jsonify(AI_SKILLS)

@app.route('/api/agent/<agent_id>', methods=['GET', 'POST'])
def agent_handler(agent_id):
    """Handle agent requests"""
    if request.method == 'GET':
        # Find agent details
        for skill_key, skill_data in AI_SKILLS.items():
            for agent in skill_data['agents']:
                if agent['id'] == agent_id:
                    return jsonify({
                        'status': 'success',
                        'agent': agent,
                        'timestamp': datetime.now().isoformat()
                    })
        return jsonify({'error': 'Agent not found'}), 404
    
    elif request.method == 'POST':
        data = request.json
        # Process agent request
        return jsonify({
            'status': 'success',
            'message': f'Agent {agent_id} processing request',
            'data': data,
            'timestamp': datetime.now().isoformat()
        })

@app.route('/api/execute', methods=['POST'])
def execute_task():
    """Execute automation task"""
    data = request.json
    task_type = data.get('type')
    payload = data.get('payload')
    
    # Simulate task execution
    result = {
        'status': 'success',
        'task_id': f'TASK_{datetime.now().strftime("%Y%m%d%H%M%S")}',
        'task_type': task_type,
        'result': f'Task {task_type} executed successfully',
        'timestamp': datetime.now().isoformat(),
        'execution_time': '0.234s'
    }
    
    return jsonify(result)

@app.route('/api/history')
def get_history():
    """Get task execution history"""
    history = [
        {
            'id': 'TASK_20260209120001',
            'agent': 'Basic Calculator',
            'task': 'Calculate 42 + 58',
            'result': '100',
            'timestamp': '2026-02-09 12:00:01',
            'status': 'completed'
        },
        {
            'id': 'TASK_20260209110530',
            'agent': 'Age Validator',
            'task': 'Validate age 25',
            'result': 'Eligible to vote',
            'timestamp': '2026-02-09 11:05:30',
            'status': 'completed'
        },
        {
            'id': 'TASK_20260209105215',
            'agent': 'Code Generator',
            'task': 'Generate calculator code',
            'result': 'Code generated (127 lines)',
            'timestamp': '2026-02-09 10:52:15',
            'status': 'completed'
        }
    ]
    return jsonify(history)

# ============================================
# Student Profile Management Endpoints
# ============================================

@app.route('/api/student/profile', methods=['GET'])
@login_required
def api_get_student_profile():
    """Get student profile data"""
    email = session.get('email')
    if not email:
        return jsonify({'message': 'User not authenticated'}), 401
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get user data
    cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
    user = cursor.fetchone()
    
    if not user:
        conn.close()
        return jsonify({'message': 'User not found'}), 404
    
    # Get student profile
    cursor.execute('SELECT * FROM student_profiles WHERE user_id = ?', (user['id'],))
    profile = cursor.fetchone()
    
    # Get interests
    cursor.execute('SELECT interest FROM student_interests WHERE user_id = ?', (user['id'],))
    interests = [row['interest'] for row in cursor.fetchall()]
    
    conn.close()
    
    return jsonify({
        'id': user['id'],
        'first_name': user['first_name'],
        'last_name': user['last_name'],
        'email': user['email'],
        'phone_number': user['phone_number'],
        'age': user['age'],
        'learning_level': user['learning_level'],
        'interests': interests,
        'bio': profile['bio'] if profile else '',
        'avatar_url': profile['avatar_url'] if profile else '',
        'courses_enrolled': profile['courses_enrolled'] if profile else 0,
        'learning_hours': profile['learning_hours'] if profile else 0,
        'certifications': profile['certifications'] if profile else 0,
        'created_at': user['created_at'],
        'joined_at': profile['last_login'] if profile else user['created_at'],
    }), 200

@app.route('/api/student/profile/update', methods=['POST'])
@login_required
@login_required
def api_update_student_profile():
    """Update student profile details"""
    email = session.get('email')
    data = request.json
    
    if not email:
        return jsonify({
            'message': 'User not authenticated',
            'expected': 'Please login again'
        }), 401
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get user
    cursor.execute('SELECT id FROM users WHERE email = ?', (email,))
    user = cursor.fetchone()
    
    if not user:
        conn.close()
        return jsonify({
            'message': 'User not found',
            'expected': 'Account information could not be retrieved'
        }), 404
    
    user_id = user['id']
    
    # Update basic user info
    first_name = data.get('first_name', '').strip()
    last_name = data.get('last_name', '').strip()
    age = data.get('age')
    learning_level = data.get('learning_level', '').strip()
    phone_number = data.get('phone_number', '').strip()
    
    # Validation
    if first_name and len(first_name) < 2:
        conn.close()
        return jsonify({
            'message': 'First name too short',
            'expected': 'First name must be at least 2 characters'
        }), 400
    
    if age and (int(age) < 13 or int(age) > 120):
        conn.close()
        return jsonify({
            'message': 'Invalid age',
            'expected': 'Age must be between 13 and 120'
        }), 400
    
    # Update user table
    update_fields = []
    update_values = []
    
    if first_name:
        update_fields.append('first_name = ?')
        update_values.append(first_name)
    if last_name:
        update_fields.append('last_name = ?')
        update_values.append(last_name)
    if age:
        update_fields.append('age = ?')
        update_values.append(int(age))
    if learning_level:
        update_fields.append('learning_level = ?')
        update_values.append(learning_level)
    if phone_number:
        is_valid, error_msg = validate_phone_number(phone_number)
        if not is_valid:
            conn.close()
            return jsonify({
                'message': error_msg,
                'expected': 'Phone format: (555) 123-4567',
                'field': 'phone_number'
            }), 400
        update_fields.append('phone_number = ?')
        update_values.append(phone_number)
    
    if update_fields:
        update_values.append(user_id)
        query = f"UPDATE users SET {', '.join(update_fields)} WHERE id = ?"
        cursor.execute(query, update_values)
    
    # Update profile table
    bio = data.get('bio', '').strip()
    avatar_url = data.get('avatar_url', '').strip()
    
    # Always update profile, at minimum bio/avatar if provided
    profile_update_fields = []
    profile_update_values = []
    
    if bio:
        profile_update_fields.append('bio = ?')
        profile_update_values.append(bio)
    
    if avatar_url:
        profile_update_fields.append('avatar_url = ?')
        profile_update_values.append(avatar_url)
    
    if profile_update_fields:
        profile_update_values.append(user_id)
        profile_query = f"UPDATE student_profiles SET {', '.join(profile_update_fields)} WHERE user_id = ?"
        cursor.execute(profile_query, profile_update_values)
    
    # Update interests
    interests = data.get('interests', [])
    if interests:
        cursor.execute('DELETE FROM student_interests WHERE user_id = ?', (user_id,))
        for interest in interests:
            cursor.execute('''
                INSERT INTO student_interests (user_id, interest)
                VALUES (?, ?)
            ''', (user_id, interest))
    
    conn.commit()
    conn.close()
    
    # Update session
    if first_name or last_name:
        session['name'] = f"{first_name or session.get('name', 'Student').split()[0]} {last_name or ''}".strip()
    if learning_level:
        session['learning_level'] = learning_level
    if interests:
        session['interests'] = interests
    
    return jsonify({
        'message': '✅ Profile updated successfully',
        'updated_fields': [f for f in data.keys() if f in ['first_name', 'last_name', 'age', 'learning_level', 'phone_number', 'bio', 'avatar_url', 'interests']]
    }), 200

@app.route('/api/student/change-password', methods=['POST'])
@login_required
def api_change_password_student():
    """Change student password"""
    email = session.get('email')
    data = request.json
    
    current_password = data.get('current_password', '')
    new_password = data.get('new_password', '')
    confirm_password = data.get('confirm_password', '')
    
    # Validation
    if not current_password:
        return jsonify({
            'message': 'Current password required',
            'field': 'current_password'
        }), 400
    
    if not new_password:
        return jsonify({
            'message': 'New password required',
            'field': 'new_password'
        }), 400
    
    if new_password != confirm_password:
        return jsonify({
            'message': 'New passwords do not match',
            'expected': 'Both new password fields must be identical'
        }), 400
    
    is_strong, msg = is_strong_password(new_password)
    if not is_strong:
        return jsonify({
            'message': msg,
            'expected': 'Password must have 8+ chars, uppercase, lowercase, and numbers'
        }), 400
    
    # Get user
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
    user = cursor.fetchone()
    conn.close()
    
    if not user:
        return jsonify({
            'message': 'User not found'
        }), 404
    
    # Verify current password
    if not check_password_hash(user['password_hash'], current_password):
        return jsonify({
            'message': 'Current password is incorrect',
            'field': 'current_password',
            'hint': 'Make sure caps lock is off'
        }), 401
    
    # Update to new password
    new_hash = generate_password_hash(new_password)
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET password_hash = ? WHERE email = ?', (new_hash, email))
    conn.commit()
    conn.close()
    
    return jsonify({
        'message': '✅ Password changed successfully',
        'next_action': 'You will remain logged in'
    }), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
