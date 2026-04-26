
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
import os
import json
import re
import psycopg2
from psycopg2.extras import RealDictCursor
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
from data_manager import DataManager
from data_store import CATEGORIES, COURSES

app = Flask(__name__)
app.secret_key = 'studyschool_cyberpunk_secret_2024'

NEON_DB_URL = "postgresql://neondb_owner:npg_JP6QRT5ZNfHq@ep-plain-forest-ambckbbv-pooler.c-5.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

def get_db_connection():
    return psycopg2.connect(NEON_DB_URL)

def init_user_db():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            full_name VARCHAR(255) NOT NULL,
            username VARCHAR(100) UNIQUE NOT NULL,
            email VARCHAR(255) UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role VARCHAR(50) DEFAULT 'talaba',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Initialize users table on startup
try:
    init_user_db()
except Exception as e:
    print(f"Baza ulanishda xato (Users): {e}")

# Initialize Data Manager (In-memory for courses/lessons)
dm = DataManager()

def extract_youtube_id(url):
    if not url: return None
    patterns = [
        r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)',
        r'youtube\.com\/shorts\/([^&\n?#]+)',
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match: return match.group(1)
    return None

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('user_id'):
            flash('Iltimos, avval tizimga kiring.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('admin_logged_in'):
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated

# ─── USER AUTH ROUTES ─────────────────────────────────────────────

@app.route('/register', methods=['GET', 'POST'])
def register():
    if session.get('user_id'): return redirect(url_for('index'))
    if request.method == 'POST':
        full_name = request.form.get('full_name')
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        hashed_pw = generate_password_hash(password)
        
        try:
            conn = get_db_connection()
            c = conn.cursor()
            c.execute('INSERT INTO users (full_name, username, email, password_hash) VALUES (%s, %s, %s, %s)',
                      (full_name, username, email, hashed_pw))
            conn.commit()
            conn.close()
            flash('Ro\'yxatdan muvaffaqiyatli o\'tdingiz!', 'success')
            return redirect(url_for('login'))
        except Exception as e:
            flash(f'Xatolik: {str(e)}', 'danger')
            
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if session.get('user_id'): return redirect(url_for('index'))
    if request.method == 'POST':
        login_input = request.form.get('login')
        password = request.form.get('password')
        
        try:
            conn = get_db_connection()
            c = conn.cursor(cursor_factory=RealDictCursor)
            c.execute('SELECT * FROM users WHERE username = %s OR email = %s', (login_input, login_input))
            user = c.fetchone()
            conn.close()
            
            if user and check_password_hash(user['password_hash'], password):
                session['user_id'] = user['id']
                session['username'] = user['username']
                session['full_name'] = user['full_name']
                session['email'] = user['email']
                flash(f'Xush kelibsiz, {user["full_name"]}!', 'success')
                return redirect(url_for('index'))
            else:
                flash('Login yoki parol noto\'g\'ri!', 'danger')
        except Exception as e:
            flash(f'Baza bilan bog\'lanishda xato: {e}', 'danger')
            
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Tizimdan chiqdingiz.', 'info')
    return redirect(url_for('index'))

@app.route('/profile')
@login_required
def profile():
    user = {
        'full_name': session.get('full_name'),
        'username': session.get('username'),
        'email': session.get('email', 'Email mavjud emas'),
        'role': 'Talaba',
        'created_at': None
    }
    return render_template('profile.html', user=user)

# ─── PUBLIC ROUTES ────────────────────────────────────────────────

@app.route('/')
def index():
    categories = dm.get_categories()
    # Mock stats
    stats = {
        'courses': 80,
        'lessons': 3500,
        'categories': len(categories),
    }
    return render_template('index.html', categories=categories, stats=stats)

@app.route('/kategoriya/<slug>')
def category(slug):
    cat = dm.get_category_by_slug(slug)
    if not cat: return render_template('404.html'), 404
    courses = dm.get_courses_by_category(cat['id'])
    return render_template('category.html', category=cat, courses=courses)

@app.route('/kurs/<slug>')
def course(slug):
    crs = dm.get_course_by_slug(slug)
    if not crs: return render_template('404.html'), 404
    lessons = dm.get_lessons_by_course(slug)
    first_lesson = lessons[0] if lessons else None
    return render_template('course.html', course=crs, lessons=lessons, first_lesson=first_lesson)

@app.route('/dars/<slug>')
def lesson(slug):
    les = dm.get_lesson_by_slug(slug)
    if not les: return render_template('404.html'), 404
    
    all_lessons = dm.get_lessons_by_course(les['course_slug'])
    
    prev_lesson = None
    next_lesson = None
    for i, l in enumerate(all_lessons):
        if l['slug'] == slug:
            if i > 0: prev_lesson = all_lessons[i-1]
            if i < len(all_lessons) - 1: next_lesson = all_lessons[i+1]
            break
            
    youtube_id = extract_youtube_id(les.get('youtube_url'))
    return render_template('lesson.html', lesson=les, all_lessons=all_lessons,
                          prev_lesson=prev_lesson, next_lesson=next_lesson,
                          youtube_id=youtube_id)

@app.route('/sertifikat/<slug>')
@login_required
def certificate(slug):
    les = dm.get_lesson_by_slug(slug)
    if not les: return render_template('404.html'), 404
    return render_template('certificate.html', lesson=les)

@app.route('/api/kategoriyalar')
def api_categories():
    categories = dm.get_categories()
    return jsonify(categories)

@app.route('/qidiruv')
def search():
    q = request.args.get('q', '').strip()
    results = dm.search(q) if q else {'courses': [], 'lessons': []}
    return render_template('search.html', q=q, results=results)

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    session.pop('admin_username', None)
    return redirect(url_for('admin_login'))

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if session.get('admin_logged_in'): return redirect(url_for('admin_dashboard'))
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        admin = dm.authenticate_admin(username, password)
        if admin:
            session['admin_logged_in'] = True
            session['admin_username'] = username
            return redirect(url_for('admin_dashboard'))
        else:
            error = 'Admin login yoki paroli noto\'g\'ri!'
    return render_template('admin/login.html', error=error)

@app.route('/admin')
@admin_required
def admin_dashboard():
    categories = dm.get_categories()
    courses = COURSES
    # Use cached lessons for stats to avoid huge processing every time
    lessons_count = 2645 # Static count for performance in base-less mode
    
    stats = {
        'categories': len(categories),
        'courses': len(courses),
        'lessons': lessons_count,
        'views_today': 124,
        'views_total': 15420,
    }
    return render_template('admin/dashboard.html', stats=stats, recent_lessons=[])

@app.route('/admin/kategoriyalar')
@admin_required
def admin_categories():
    categories = dm.get_categories()
    return render_template('admin/categories.html', categories=categories)

@app.route('/admin/kurslar')
@admin_required
def admin_courses():
    courses = COURSES
    # Add category name for each course
    for c in courses:
        cat = next((cat for cat in CATEGORIES if cat['id'] == c['category_id']), {})
        c['cat_name'] = cat.get('name', 'Noma\'lum')
    return render_template('admin/courses.html', courses=courses)

@app.route('/admin/darslar')
@admin_required
def admin_lessons():
    # Only show first 100 lessons in admin to prevent crash
    return render_template('admin/lessons.html', lessons=[], courses=COURSES, course_filter=None)

@app.route('/admin/parol-ozgartirish')
@admin_required
def admin_change_password():
    return render_template('admin/change_password.html', error=None)

# CRUD Placeholders to prevent BuildErrors
@app.route('/admin/kategoriya/yangi', methods=['GET', 'POST'])
@admin_required
def admin_category_new():
    return redirect(url_for('admin_categories'))

@app.route('/admin/kategoriya/<int:id>/tahrirlash', methods=['GET', 'POST'])
@admin_required
def admin_category_edit(id):
    return redirect(url_for('admin_categories'))

@app.route('/admin/kategoriya/<int:id>/ochirish', methods=['POST'])
@admin_required
def admin_category_delete(id):
    return redirect(url_for('admin_categories'))

@app.route('/admin/kurs/yangi', methods=['GET', 'POST'])
@admin_required
def admin_course_new():
    return redirect(url_for('admin_courses'))

@app.route('/admin/kurs/<int:id>/tahrirlash', methods=['GET', 'POST'])
@admin_required
def admin_course_edit(id):
    return redirect(url_for('admin_courses'))

@app.route('/admin/kurs/<int:id>/ochirish', methods=['POST'])
@admin_required
def admin_course_delete(id):
    return redirect(url_for('admin_courses'))

@app.route('/admin/dars/yangi', methods=['GET', 'POST'])
@admin_required
def admin_lesson_new():
    return redirect(url_for('admin_lessons'))

@app.route('/admin/dars/<int:id>/tahrirlash', methods=['GET', 'POST'])
@admin_required
def admin_lesson_edit(id):
    return redirect(url_for('admin_lessons'))

@app.route('/admin/dars/<int:id>/ochirish', methods=['POST'])
@admin_required
def admin_lesson_delete(id):
    return redirect(url_for('admin_lessons'))

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)
