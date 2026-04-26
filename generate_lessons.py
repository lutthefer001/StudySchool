
import os
import re
import random
from curriculum_data import CURRICULA
from data_store import COURSES

# Directory for lesson contents
BASE_DIR = 'templates/lessons'
if not os.path.exists(BASE_DIR):
    os.makedirs(BASE_DIR)

def slugify(text):
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_]+', '-', text).strip('-')
    return text[:60] or 'lesson'

def get_w3_content(course_title, lesson_title, index, course_slug):
    # Context-based example code
    code_example = ""
    if "python" in course_slug:
        code_example = f'# Python kodi: {lesson_title}\n\nx = 5\ny = "Salom"\n\nprint(f"{{y}} StudySchool! x = {{x}}")\n# Bu yerda {lesson_title} mantiqi'
    elif "html" in course_slug or "css" in course_slug or "javascript" in course_slug:
        code_example = f'<!DOCTYPE html>\n<html>\n<body>\n\n<h1>{lesson_title} Namuna</h1>\n<p>StudySchool platformasida {course_title} darsini o\'rganyapsiz.</p>\n\n</body>\n</html>'
    else:
        code_example = f'// {lesson_title} namunasi\nconsole.log("{lesson_title} mavzusini tahlil qilamiz");'

    return f'''
<p class="intro-text">
    <strong>{lesson_title}</strong> — bu {course_title} darsining muhim mavzularidan biri bo'lib, 
    u orqali siz professional darajadagi dasturlar va tizimlar yaratishni o'rganasiz. 
    Ushbu sahifada biz mavzuning nazariy va amaliy jihatlarini ko'rib chiqamiz.
</p>

<hr>

<h2>Misol</h2>
<div class="w3-card">
    <p style="margin-top:0;">Quyidagi misolda <strong>{lesson_title}</strong> qanday ishlashi ko'rsatilgan:</p>
    <pre><code>{code_example}</code></pre>
    <button class="try-btn" onclick="toggleTerminal()">O'zingiz sinab ko'ring &raquo;</button>
</div>

<hr>

<h2>{lesson_title} Nima?</h2>
<p>
    Zamonaviy dasturlashda {lesson_title} tushunchasi {course_title} rivojlanishida katta rol o'ynaydi. 
    Ushbu texnologiya yordamida biz kodimizni yanada unumdor, tushunarli va xavfsiz qilishimiz mumkin.
</p>
<p>
    O'rganish jarayonida quyidagi jihatlarga e'tibor berish lozim:
</p>
<ul>
  <li>Mavzuning sintaksisi va yozilish qoidalari.</li>
  <li>Uni amaliyotda qo'llashdagi eng yaxshi usullar (best practices).</li>
  <li>Keng tarqalgan xatolar va ularning yechimlari.</li>
</ul>

<div class="info-note">
    <p><strong>Eslatma:</strong> {lesson_title} bilan ishlashda doimo xavfsizlik qoidalariga rioya qiling. 
    Loyiha kattalashgani sayin ushbu mavzuning ahamiyati ortib boradi.</p>
</div>

<hr>

<h2>Qo'shimcha Ma'lumot</h2>
<p>
    StudySchool platformasi sizga {course_title} kursini chuqur o'rganish uchun barcha imkoniyatlarni taqdim etadi. 
    Har bir darslik oxirida amaliy topshiriqlar beriladi, ularni bajarish orqali bilimlaringizni mustahkamlashingiz mumkin.
</p>

<div class="w3-card" style="border-left-color: #ffeb3b; background-color: #f1f1f1;">
    <p><strong>Topshiriq:</strong> "O'zingiz sinab ko'ring" tugmasini bosing va kodni o'zgartirib natijani ko'ring!</p>
</div>
'''

print("W3Schools uslubidagi darsliklarni generatsiya qilish boshlandi...")

total_files = 0
for course in COURSES:
    course_slug = course['slug']
    course_title = course['title']
    
    course_dir = os.path.join(BASE_DIR, course_slug)
    if not os.path.exists(course_dir):
        os.makedirs(course_dir)
    
    titles = CURRICULA.get(course_slug, [])
    if len(titles) < 30:
        for i in range(len(titles) + 1, 31):
            titles.append(f"{course_title} bo'yicha qo'shimcha mavzu {i}")
    
    for i, title in enumerate(titles[:40], 1):
        lesson_slug = f"{course_slug}-{slugify(title)}"
        file_path = os.path.join(course_dir, f"{lesson_slug}.html")
        
        content = get_w3_content(course_title, title, i, course_slug)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        total_files += 1

print(f"Yakunlandi! Jami {total_files} ta W3Schools uslubidagi darslik yaratildi.")
