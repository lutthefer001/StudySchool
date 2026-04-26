
import json
import os
from werkzeug.security import generate_password_hash, check_password_hash
from data_store import CATEGORIES, COURSES, ADMINS, USERS, get_lessons, get_all_lessons_flat

# DataManager handles data retrieval and persistence (using JSON for users)
class DataManager:
    def __init__(self):
        # DataManager now handles courses/lessons from memory/static files
        pass

    def get_categories(self):
        return sorted(CATEGORIES, key=lambda x: x.get('id', 0))

    def get_category_by_slug(self, slug):
        return next((c for c in CATEGORIES if c['slug'] == slug), None)

    def get_courses_by_category(self, cat_id):
        return [c for c in COURSES if c['category_id'] == cat_id]

    def get_course_by_slug(self, slug):
        return next((c for c in COURSES if c['slug'] == slug), None)

    def get_lessons_by_course(self, course_slug):
        return get_lessons(course_slug)

    def get_lesson_by_slug(self, slug):
        # Lessons are generated on the fly or cached
        for course in COURSES:
            lessons = get_lessons(course['slug'])
            for l in lessons:
                if l['slug'] == slug:
                    # Load content from separate HTML file
                    content_path = f"templates/lessons/{course['slug']}/{l['slug']}.html"
                    if os.path.exists(content_path):
                        with open(content_path, 'r', encoding='utf-8') as f:
                            l['content'] = f.read()
                    else:
                        l['content'] = f"<p>Darslik mazmuni topilmadi: {l['slug']}</p>"

                    # Add course/category info for context
                    cat = next((cat for cat in CATEGORIES if cat['id'] == course['category_id']), {})
                    l['course_title'] = course['title']
                    l['course_slug'] = course['slug']
                    l['cat_name'] = cat.get('name')
                    l['cat_slug'] = cat.get('slug')
                    return l
        return None

    def search(self, q):
        q = q.lower()
        results = {'courses': [], 'lessons': []}
        for c in COURSES:
            if q in c['title'].lower() or q in c['description'].lower():
                results['courses'].append(c)
        
        # Search in some lessons (limit for performance)
        count = 0
        for c in COURSES:
            lessons = get_lessons(c['slug'])
            for l in lessons:
                if q in l['title'].lower():
                    l['course_title'] = c['title']
                    l['course_slug'] = c['slug']
                    results['lessons'].append(l)
                    count += 1
                if count > 20: break
            if count > 20: break
        return results

    def authenticate_admin(self, username, password):
        for admin in ADMINS:
            if admin['username'] == username and (admin['password'] == password):
                return admin
        return None
