import psycopg2
from psycopg2.extras import RealDictCursor
import re
from curriculum_data import CURRICULA

NEON_DB_URL = "postgresql://neondb_owner:npg_JP6QRT5ZNfHq@ep-plain-forest-ambckbbv-pooler.c-5.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

def get_db():
    return psycopg2.connect(NEON_DB_URL)

def slugify(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'\s+', '-', text)
    return text.strip('-')

def seed():
    print("Baza tozalash boshlandi...")
    conn = get_db()
    c = conn.cursor(cursor_factory=RealDictCursor)
    c.execute("TRUNCATE categories, courses, lessons CASCADE")
    conn.commit()

    # 1. Kategoriyalar
    categories = [
        ('Frontend', 'frontend', '📚', '#3b82f6', 'Veb-saytlarning ko\'rinishini yaratish', 1),
        ('Backend (Server tomoni)', 'backend', '⚙️', '#10b981', 'Server va ma\'lumotlar bazasi bilan ishlash', 2),
        ('Mobil Dasturlash', 'mobil', '📱', '#f59e0b', 'Android va iOS uchun ilovalar yaratish', 3),
        ('Sun\'iy Intellekt (AI)', 'ai', '🤖', '#8b5cf6', 'Mashinali o\'rganish va neyron tarmoqlar', 4),
        ('Ma\'lumotlar Tahlili', 'data-science', '📊', '#06b6d4', 'Ma\'lumotlarni tahlil qilish va vizualizatsiya', 5),
        ('Kiberxavfsizlik', 'cybersecurity', '🛡️', '#ef4444', 'Tizim va tarmoqlarni himoya qilish', 6),
        ('Ma\'lumotlar Bazasi', 'databases', '🗄️', '#f97316', 'SQL va NoSQL bazalar bilan ishlash', 7),
        ('DevOps va Cloud', 'devops', '☁️', '#6366f1', 'Serverlarni boshqarish va CI/CD', 8),
        ('Desktop Dasturlash', 'desktop', '🖥️', '#ec4899', 'Kompyuter uchun dasturlar yaratish', 9),
        ('Elektronika va IoT', 'elektronika', '🔌', '#14b8a6', 'Aqlli qurilmalar va mikrokontrollerlar', 10),
        ('Algoritm va Matematika', 'algoritm', '🔢', '#64748b', 'Dasturlashning asosi va mantiq', 11),
    ]
    
    print("Kategoriyalar qo'shilmoqda...")
    for cat in categories:
        c.execute('INSERT INTO categories (name, slug, icon, color, description, order_num) VALUES (%s, %s, %s, %s, %s, %s)', cat)
    conn.commit()

    c.execute('SELECT id, slug FROM categories')
    cat_map = {row['slug']: row['id'] for row in c.fetchall()}

    # 2. Kurslar
    courses_data = [
        (cat_map['frontend'], 'HTML Asoslari', 'html-asoslari', 'Veb-sahifalar yaratish', '🌐', 'boshlangich', 1),
        (cat_map['frontend'], 'CSS Dizayn', 'css-dizayn', 'Saytlarga go\'zal rang va shakl', '🎨', 'boshlangich', 2),
        (cat_map['frontend'], 'JavaScript', 'javascript', 'Saytlarni jonlantirish', '⚡', 'o\'rta', 3),
        (cat_map['backend'], 'Python Django', 'python-django', 'Tezkor backend', '🎸', 'o\'rta', 3),
        (cat_map['ai'], 'Machine Learning', 'machine-learning', 'ML algoritmlari', '🧠', 'o\'rta', 2),
    ]

    print("Kurslar qo'shilmoqda...")
    for crs in courses_data:
        c.execute('INSERT INTO courses (category_id, title, slug, description, icon, level, order_num) VALUES (%s, %s, %s, %s, %s, %s, %s)', crs)
    conn.commit()

    c.execute('SELECT id, slug FROM courses')
    course_map = {row['slug']: row['id'] for row in c.fetchall()}

    # 3. Darslar (Sifatliroq, lekin kamroq test uchun)
    print("Darsliklar qo'shilmoqda...")
    for course_slug, lesson_titles in CURRICULA.items():
        if course_slug not in course_map: continue
        course_id = course_map[course_slug]
        print(f"Kurs: {course_slug} uchun darslar yozilmoqda...")
        for idx, title in enumerate(lesson_titles):
            lesson_slug = f"{course_slug}-{slugify(title)}-{idx+1}"
            content = f"<div class='glass-card'><h2 class='neon-text-blue'>{title}</h2><p>Dars mazmuni...</p></div>"
            c.execute('INSERT INTO lessons (course_id, title, slug, content, order_num) VALUES (%s, %s, %s, %s, %s)', 
                      (course_id, title, lesson_slug, content, idx + 1))
        conn.commit()
        print(f"Kurs: {course_slug} yakunlandi.")

    conn.close()
    print("Barcha ma'lumotlar muvaffaqiyatli yuklandi!")

if __name__ == "__main__":
    seed()
