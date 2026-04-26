
import re

# StudySchool In-Memory Data Store
# This replaces the database as requested.

CATEGORIES = [
    {'id': 1, 'name': 'Frontend (Veb dizayn)', 'slug': 'frontend', 'icon': '🌐', 'color': '#3b82f6', 'description': 'HTML, CSS, JavaScript, React, Vue, Angular — zamonaviy veb-saytlar yaratishni o\'rganing'},
    {'id': 2, 'name': 'Backend (Server tomoni)', 'slug': 'backend', 'icon': '🖥️', 'color': '#8b5cf6', 'description': 'Node.js, PHP, Python, Java, C# — backend dasturlashni o\'rganing'},
    {'id': 3, 'name': 'Mobil Dasturlash', 'slug': 'mobil', 'icon': '📱', 'color': '#06b6d4', 'description': 'Android, iOS, Flutter, React Native — mobil ilovalar yaratishni o\'rganing'},
    {'id': 4, 'name': 'Desktop Dasturlash', 'slug': 'desktop', 'icon': '🖱️', 'color': '#f59e0b', 'description': 'C#, C++, Java, Python — kompyuter dasturlari yaratishni o\'rganing'},
    {'id': 5, 'name': 'Sun\'iy Intellekt (AI/ML)', 'slug': 'ai-ml', 'icon': '🤖', 'color': '#a855f7', 'description': 'Machine Learning, Deep Learning, Neural Networks, Data Science'},
    {'id': 6, 'name': 'O\'yin Dasturlash', 'slug': 'oyinlar', 'icon': '🎮', 'color': '#ef4444', 'description': 'Unity, Unreal Engine, Godot — professional o\'yinlar yaratishni o\'rganing'},
    {'id': 7, 'name': 'Kiberxavfsizlik', 'slug': 'kiberxavfsizlik', 'icon': '🔐', 'color': '#10b981', 'description': 'Ethical Hacking, Network Security, Penetration Testing'},
    {'id': 8, 'name': 'Ma\'lumotlar Bazasi', 'slug': 'malumotlar-bazasi', 'icon': '🗄️', 'color': '#14b8a6', 'description': 'SQL, MySQL, PostgreSQL, MongoDB — ma\'lumotlar bazasini o\'rganing'},
    {'id': 9, 'name': 'DevOps & Linux', 'slug': 'devops', 'icon': '🐧', 'color': '#64748b', 'description': 'Linux, Docker, Kubernetes, CI/CD — serverlar va avtomatizatsiya'},
    {'id': 10, 'name': 'Ma\'lumot Tahlili', 'slug': 'data-analytics', 'icon': '📊', 'color': '#f97316', 'description': 'Excel, Power BI, Tableau, Python — ma\'lumotlarni tahlil qiling'},
    {'id': 11, 'name': 'Elektronika & Robototexnika', 'slug': 'elektronika', 'icon': '⚡', 'color': '#eab308', 'description': 'Arduino, Raspberry Pi, C/C++ — elektronika va robototexnika'},
    {'id': 12, 'name': 'Algoritm & Mantiq', 'slug': 'algoritm', 'icon': '🧩', 'color': '#6366f1', 'description': 'Algoritmlar, ma\'lumot tuzilmalari va mantiqiy fikrlashni o\'rganing'},
    {'id': 13, 'name': 'UI/UX Dizayn', 'slug': 'design', 'icon': '🎨', 'color': '#ec4899', 'description': 'Figma, Adobe XD, Photoshop — mukammal interfeyslar yarating'},
    {'id': 14, 'name': 'QA & Testing', 'slug': 'testing', 'icon': '🧪', 'color': '#84cc16', 'description': 'Unit test, E2E, Selenium, Cypress — sifatni nazorat qiling'},
    {'id': 15, 'name': 'Cloud Computing', 'slug': 'cloud', 'icon': '☁️', 'color': '#0ea5e9', 'description': 'AWS, Azure, Google Cloud — bulutli texnologiyalar'},
]

COURSES = [
    # Frontend
    {'id': 1, 'category_id': 1, 'title': 'HTML Asoslari', 'slug': 'html-asoslari', 'description': 'Veb-sahifalar yaratishning birinchi qadami', 'icon': '🏷️', 'level': 'boshlangich'},
    {'id': 2, 'category_id': 1, 'title': 'CSS Dizayn', 'slug': 'css-dizayn', 'description': 'Veb-sahifalarni go\'zal ko\'rinishga keltirish', 'icon': '🎨', 'level': 'boshlangich'},
    {'id': 3, 'category_id': 1, 'title': 'JavaScript', 'slug': 'javascript', 'description': 'Veb-sahifalarni jonlantirish', 'icon': '⚡', 'level': 'o\'rta'},
    {'id': 4, 'category_id': 1, 'title': 'React JS', 'slug': 'react-js', 'description': 'Zamonaviy UI kutubxonasi', 'icon': '⚛️', 'level': 'o\'rta'},
    {'id': 5, 'category_id': 1, 'title': 'Vue JS', 'slug': 'vue-js', 'description': 'Yengil va kuchli framework', 'icon': '💚', 'level': 'o\'rta'},
    {'id': 6, 'category_id': 1, 'title': 'Angular', 'slug': 'angular', 'description': 'Google tomonidan yaratilgan enterprise framework', 'icon': '🔺', 'level': 'murakkab'},
    {'id': 7, 'category_id': 1, 'title': 'SASS/SCSS', 'slug': 'sass-css', 'description': 'CSS preprotsessori', 'icon': '💅', 'level': 'o\'rta'},
    {'id': 8, 'category_id': 1, 'title': 'Tailwind CSS', 'slug': 'tailwind-css', 'description': 'Utility-first CSS framework', 'icon': '🌊', 'level': 'boshlangich'},
    
    # Backend
    {'id': 9, 'category_id': 2, 'title': 'Python Asoslari', 'slug': 'python-basics', 'description': 'Python dasturlash tilini noldan o\'rganing', 'icon': '🐍', 'level': 'boshlangich'},
    {'id': 10, 'category_id': 2, 'title': 'Mukammal Python', 'slug': 'python-advanced', 'description': 'Pythonning chuqur imkoniyatlari va OOP', 'icon': '🐍', 'level': 'murakkab'},
    {'id': 11, 'category_id': 2, 'title': 'Python Django', 'slug': 'python-django', 'description': 'Professional veb-framework', 'icon': '🎸', 'level': 'o\'rta'},
    {'id': 12, 'category_id': 2, 'title': 'Python Flask', 'slug': 'python-flask', 'description': 'Python bilan yengil veb API — Flask', 'icon': '🌶️', 'level': 'boshlangich'},
    {'id': 13, 'category_id': 2, 'title': 'Node.js', 'slug': 'nodejs', 'description': 'Server-side JavaScript', 'icon': '💚', 'level': 'o\'rta'},
    {'id': 14, 'category_id': 2, 'title': 'PHP Asoslari', 'slug': 'php', 'description': 'Mashhur server-side tili', 'icon': '🐘', 'level': 'boshlangich'},
    {'id': 15, 'category_id': 2, 'title': 'Java (Spring Boot)', 'slug': 'java-spring', 'description': 'Enterprise backend', 'icon': '🍃', 'level': 'murakkab'},
    {'id': 16, 'category_id': 2, 'title': 'C# (.NET Core)', 'slug': 'csharp-dotnet', 'description': 'Microsoft platformasida backend', 'icon': '🔷', 'level': 'o\'rta'},
    
    # Mobil
    {'id': 17, 'category_id': 3, 'title': 'Android (Java)', 'slug': 'android-java', 'description': 'Klassik Android dasturlash', 'icon': '🤖', 'level': 'o\'rta'},
    {'id': 18, 'category_id': 3, 'title': 'Android (Kotlin)', 'slug': 'android-kotlin', 'description': 'Zamonaviy Android dasturlash', 'icon': '🤖', 'level': 'o\'rta'},
    {'id': 19, 'category_id': 3, 'title': 'iOS (Swift)', 'slug': 'ios-swift', 'description': 'Apple qurilmalari uchun', 'icon': '🍎', 'level': 'o\'rta'},
    {'id': 20, 'category_id': 3, 'title': 'Flutter (Dart)', 'slug': 'flutter-dart', 'description': 'Cross-platform ilovalar', 'icon': '🐦', 'level': 'o\'rta'},
    {'id': 21, 'category_id': 3, 'title': 'React Native', 'slug': 'react-native', 'description': 'JS bilan mobil ilovalar', 'icon': '⚛️', 'level': 'o\'rta'},
    {'id': 22, 'category_id': 3, 'title': 'Ionic', 'slug': 'ionic', 'description': 'Veb texnologiyalar bilan mobil ilovalar', 'icon': '🔹', 'level': 'boshlangich'},
    
    # Desktop
    {'id': 23, 'category_id': 4, 'title': 'C# (WPF/WinForms)', 'slug': 'csharp-desktop', 'description': 'Windows dasturlari', 'icon': '🪟', 'level': 'o\'rta'},
    {'id': 24, 'category_id': 4, 'title': 'C++ Dasturlash', 'slug': 'cpp-dasturlash', 'description': 'Yuqori darajali tizim tili', 'icon': '⚡', 'level': 'murakkab'},
    {'id': 25, 'category_id': 4, 'title': 'Java (Desktop)', 'slug': 'java-desktop', 'description': 'Universal desktop dasturlar', 'icon': '☕', 'level': 'o\'rta'},
    {'id': 26, 'category_id': 4, 'title': 'Python (PyQt/Tkinter)', 'slug': 'python-desktop', 'description': 'Python UI dasturlash', 'icon': '🐍', 'level': 'o\'rta'},
    {'id': 27, 'category_id': 4, 'title': 'Electron', 'slug': 'electron', 'description': 'JS/HTML bilan desktop dasturlar', 'icon': '⚛️', 'level': 'o\'rta'},
    
    # AI/ML
    {'id': 28, 'category_id': 5, 'title': 'Python (AI uchun)', 'slug': 'python-ai', 'description': 'Sun\'iy intellekt asosi', 'icon': '🐍', 'level': 'boshlangich'},
    {'id': 29, 'category_id': 5, 'title': 'Machine Learning', 'slug': 'machine-learning', 'description': 'Mashinali o\'rganish', 'icon': '🤖', 'level': 'o\'rta'},
    {'id': 30, 'category_id': 5, 'title': 'Deep Learning', 'slug': 'deep-learning', 'description': 'Chuqur o\'qitish', 'icon': '🧠', 'level': 'murakkab'},
    {'id': 31, 'category_id': 5, 'title': 'Neyron Tarmoqlar', 'slug': 'neural-networks', 'description': 'Neyron tarmoqlar nazariyasi', 'icon': '🔬', 'level': 'murakkab'},
    {'id': 32, 'category_id': 5, 'title': 'Data Science', 'slug': 'data-science', 'description': 'Ma\'lumotlar ilmi', 'icon': '📊', 'level': 'o\'rta'},
    {'id': 33, 'category_id': 5, 'title': 'NLP (Tabiiy til)', 'slug': 'nlp', 'description': 'Matnlar bilan ishlash', 'icon': '📝', 'level': 'o\'rta'},
    
    # O'yinlar
    {'id': 34, 'category_id': 6, 'title': 'Unity (C#)', 'slug': 'unity-csharp', 'description': '2D/3D o\'yinlar yaratish', 'icon': '🎮', 'level': 'o\'rta'},
    {'id': 35, 'category_id': 6, 'title': 'Unreal Engine (C++)', 'slug': 'unreal-engine', 'description': 'AAA darajali o\'yinlar', 'icon': '🎯', 'level': 'murakkab'},
    {'id': 36, 'category_id': 6, 'title': 'Godot Engine', 'slug': 'godot-engine', 'description': 'Open source o\'yin dvigateli', 'icon': '👾', 'level': 'boshlangich'},
    {'id': 37, 'category_id': 6, 'title': 'Pygame', 'slug': 'pygame', 'description': 'Python bilan o\'yinlar', 'icon': '🐍', 'level': 'boshlangich'},
    
    # Kiberxavfsizlik
    {'id': 38, 'category_id': 7, 'title': 'Ethical Hacking', 'slug': 'ethical-hacking', 'description': 'Qonuniy xakerlik', 'icon': '🎩', 'level': 'o\'rta'},
    {'id': 39, 'category_id': 7, 'title': 'Tarmoq Xavfsizligi', 'slug': 'network-security', 'description': 'Tarmoqlarni himoyalash', 'icon': '🛡️', 'level': 'o\'rta'},
    {'id': 40, 'category_id': 7, 'title': 'Penetration Testing', 'slug': 'penetration-testing', 'description': 'Penetratsion testlash', 'icon': '🔍', 'level': 'murakkab'},
    {'id': 41, 'category_id': 7, 'title': 'Kriptografiya', 'slug': 'cryptography', 'description': 'Shifrlash asoslari', 'icon': '🔑', 'level': 'o\'rta'},
    
    # Ma'lumotlar bazasi
    {'id': 42, 'category_id': 8, 'title': 'SQL Asoslari', 'slug': 'sql-asoslari', 'description': 'Relatsion bazalar asosi', 'icon': '🗃️', 'level': 'boshlangich'},
    {'id': 43, 'category_id': 8, 'title': 'MySQL', 'slug': 'mysql', 'description': 'Eng mashhur MBBT', 'icon': '🐬', 'level': 'o\'rta'},
    {'id': 44, 'category_id': 8, 'title': 'PostgreSQL', 'slug': 'postgresql', 'description': 'Kuchli MBBT', 'icon': '🐘', 'level': 'o\'rta'},
    {'id': 45, 'category_id': 8, 'title': 'MongoDB', 'slug': 'mongodb', 'description': 'NoSQL ma\'lumotlar bazasi', 'icon': '🍃', 'level': 'o\'rta'},
    {'id': 46, 'category_id': 8, 'title': 'Redis', 'slug': 'redis', 'description': 'Kesh va tezkor baza', 'icon': '🔴', 'level': 'o\'rta'},
    
    # DevOps
    {'id': 47, 'category_id': 9, 'title': 'Linux Asoslari', 'slug': 'linux-asoslari', 'description': 'Terminal va tizim', 'icon': '🐧', 'level': 'boshlangich'},
    {'id': 48, 'category_id': 9, 'title': 'Docker', 'slug': 'docker', 'description': 'Konteynerizatsiya', 'icon': '🐳', 'level': 'o\'rta'},
    {'id': 49, 'category_id': 9, 'title': 'Kubernetes', 'slug': 'kubernetes', 'description': 'Orkestratsiya', 'icon': '☸️', 'level': 'murakkab'},
    {'id': 50, 'category_id': 9, 'title': 'CI/CD Pipelines', 'slug': 'ci-cd', 'description': 'Avtomatizatsiya', 'icon': '🔄', 'level': 'o\'rta'},
    {'id': 51, 'category_id': 9, 'title': 'Jenkins', 'slug': 'jenkins', 'description': 'Eng mashhur CI/CD aratuvchisi', 'icon': '🤵', 'level': 'o\'rta'},
    
    # Data Analytics
    {'id': 52, 'category_id': 10, 'title': 'Excel (Tahlil)', 'slug': 'excel-tahlil', 'description': 'Professional jadval tahlili', 'icon': '📊', 'level': 'boshlangich'},
    {'id': 53, 'category_id': 10, 'title': 'Python (Tahlil)', 'slug': 'python-tahlil', 'description': 'Pandas va Numpy', 'icon': '🐍', 'level': 'o\'rta'},
    {'id': 54, 'category_id': 10, 'title': 'Power BI', 'slug': 'power-bi', 'description': 'Ma\'lumotlar vizualizatsiyasi', 'icon': '📈', 'level': 'o\'rta'},
    {'id': 55, 'category_id': 10, 'title': 'Tableau', 'slug': 'tableau', 'description': 'Interaktiv tahlil', 'icon': '📉', 'level': 'o\'rta'},
    
    # Elektronika
    {'id': 56, 'category_id': 11, 'title': 'Arduino', 'slug': 'arduino', 'description': 'Robototexnika asosi', 'icon': '🔌', 'level': 'boshlangich'},
    {'id': 57, 'category_id': 11, 'title': 'Raspberry Pi', 'slug': 'raspberry-pi', 'description': 'Mini kompyuter loyihalari', 'icon': '🍓', 'level': 'o\'rta'},
    {'id': 58, 'category_id': 11, 'title': 'C/C++ (Embedded)', 'slug': 'c-embedded', 'description': 'Past darajali dasturlash', 'icon': '⚡', 'level': 'murakkab'},
    
    # Algoritmlar
    {'id': 59, 'category_id': 12, 'title': 'Algoritmlar', 'slug': 'algoritmlar', 'description': 'Dasturlashning yuragi', 'icon': '🧩', 'level': 'o\'rta'},
    {'id': 60, 'category_id': 12, 'title': 'Ma\'lumot Tuzilmalari', 'slug': 'malumot-tuzilmalari', 'description': 'Ma\'lumotlarni saqlash', 'icon': '📚', 'level': 'o\'rta'},
    {'id': 61, 'category_id': 12, 'title': 'Raqamli Mantiq', 'slug': 'digital-logic', 'description': 'Logik operatsiyalar', 'icon': '🔢', 'level': 'boshlangich'},
    
    # UI/UX Design
    {'id': 62, 'category_id': 13, 'title': 'Figma Asoslari', 'slug': 'figma-basics', 'description': 'Zamonaviy interfeys dizayni', 'icon': '🎨', 'level': 'boshlangich'},
    {'id': 63, 'category_id': 13, 'title': 'Adobe XD', 'slug': 'adobe-xd', 'description': 'Prototip yaratish', 'icon': '💎', 'level': 'o\'rta'},
    {'id': 64, 'category_id': 13, 'title': 'Mobil Dizayn', 'slug': 'mobile-ui', 'description': 'Mobil ilovalar UX/UI', 'icon': '📱', 'level': 'o\'rta'},
    {'id': 65, 'category_id': 13, 'title': 'Veb Dizayn', 'slug': 'web-ui', 'description': 'Professional saytlar dizayni', 'icon': '🖥️', 'level': 'o\'rta'},
    {'id': 66, 'category_id': 13, 'title': 'Photoshop (UI)', 'slug': 'photoshop-ui', 'description': 'Grafik tahrirlash', 'icon': '🖌️', 'level': 'o\'rta'},
    
    # QA & Testing
    {'id': 67, 'category_id': 14, 'title': 'Manual Testing', 'slug': 'manual-testing', 'description': 'Qo\'lda testlash asoslari', 'icon': '📋', 'level': 'boshlangich'},
    {'id': 68, 'category_id': 14, 'title': 'Selenium Automation', 'slug': 'selenium', 'description': 'Veb avtomatizatsiya', 'icon': '🧪', 'level': 'o\'rta'},
    {'id': 69, 'category_id': 14, 'title': 'Cypress E2E', 'slug': 'cypress', 'description': 'Zamonaviy E2E testlash', 'icon': '🧪', 'level': 'o\'rta'},
    {'id': 70, 'category_id': 14, 'title': 'API Testing (Postman)', 'slug': 'api-testing', 'description': 'API larni tekshirish', 'icon': '📡', 'level': 'o\'rta'},
    {'id': 71, 'category_id': 14, 'title': 'Unit Testing (Jest/PyTest)', 'slug': 'unit-testing', 'description': 'Kod darajasida testlash', 'icon': '🧪', 'level': 'o\'rta'},
    
    # Cloud Computing
    {'id': 72, 'category_id': 15, 'title': 'AWS Cloud Practitioner', 'slug': 'aws-basics', 'description': 'Amazon bulutli xizmatlari', 'icon': '☁️', 'level': 'boshlangich'},
    {'id': 73, 'category_id': 15, 'title': 'Microsoft Azure', 'slug': 'azure-basics', 'description': 'Azure ekotizimi', 'icon': '☁️', 'level': 'o\'rta'},
    {'id': 74, 'category_id': 15, 'title': 'Google Cloud (GCP)', 'slug': 'gcp-basics', 'description': 'Google infratuzilmasi', 'icon': '☁️', 'level': 'o\'rta'},
    {'id': 75, 'category_id': 15, 'title': 'Cloud Security', 'slug': 'cloud-security', 'description': 'Bulutdagi xavfsizlik', 'icon': '🛡️', 'level': 'murakkab'},
    {'id': 76, 'category_id': 15, 'title': 'Serverless Architecture', 'slug': 'serverless', 'description': 'Serversiz arxitektura', 'icon': '⚡', 'level': 'murakkab'},
    
    # Additional Courses for extra depth
    {'id': 77, 'category_id': 1, 'title': 'Next.js', 'slug': 'nextjs', 'description': 'Full-stack React framework', 'icon': '⚡', 'level': 'murakkab'},
    {'id': 78, 'category_id': 2, 'title': 'FastAPI', 'slug': 'fastapi', 'description': 'Zamonaviy Python API framework', 'icon': '🚀', 'level': 'o\'rta'},
    {'id': 79, 'category_id': 3, 'title': 'Flutter Advanced', 'slug': 'flutter-advanced', 'description': 'Murakkab animatsiyalar va state', 'icon': '🐦', 'level': 'murakkab'},
    {'id': 80, 'category_id': 5, 'title': 'Generative AI', 'slug': 'gen-ai', 'description': 'ChatGPT va Stable Diffusion orqali yaratish', 'icon': '✨', 'level': 'o\'rta'},
]

# Admin & Users
ADMINS = [
    {'username': 'admin', 'password': 'admin123'},
    {'username': 'Lutthefer', 'password': '20122102s'}, # User provided admin
]

USERS = [] # This will be in memory, will clear on restart

def get_lessons_for_course(course_id, course_slug):
    from curriculum_data import CURRICULA
    
    titles = CURRICULA.get(course_slug, [])
    # Ensure at least 30 lessons
    course_name = next((c['title'] for c in COURSES if c['slug'] == course_slug), "Kurs")
    if len(titles) < 30:
        for i in range(len(titles) + 1, 31):
            titles.append(f"{course_name} bo'yicha qo'shimcha mavzu {i}")
    
    lessons = []
    for i, title in enumerate(titles[:35], 1): # Up to 35
        # Generate slug (must match generator)
        base = title.lower()
        base = re.sub(r'[^\w\s-]', '', base)
        base = re.sub(r'[\s_]+', '-', base).strip('-')
        base = base[:60] or 'lesson'
        slug = f"{course_slug}-{base}"
        
        lessons.append({
            'id': i,
            'course_id': course_id,
            'title': title,
            'slug': slug,
            'content': '', # Will be loaded from HTML file in DataManager
            'youtube_url': '',
            'order_num': i
        })
    return lessons

# Build a lookup for performance
COURSE_MAP = {c['slug']: c for c in COURSES}
CAT_MAP = {cat['slug']: cat for cat in CATEGORIES}
LESSONS_CACHE = {}

def get_lessons(course_slug):
    if course_slug not in LESSONS_CACHE:
        course = COURSE_MAP.get(course_slug)
        if not course: return []
        LESSONS_CACHE[course_slug] = get_lessons_for_course(course['id'], course_slug)
    return LESSONS_CACHE[course_slug]

def get_all_lessons_flat():
    all_l = []
    for c in COURSES:
        all_l.extend(get_lessons(c['slug']))
    return all_l
