import psycopg2
NEON_DB_URL = "postgresql://neondb_owner:npg_JP6QRT5ZNfHq@ep-plain-forest-ambckbbv-pooler.c-5.us-east-1.aws.neon.tech/neondb?sslmode=require"

def mini_seed():
    conn = psycopg2.connect(NEON_DB_URL)
    c = conn.cursor()
    print("Clearing data...")
    c.execute("TRUNCATE categories, courses, lessons CASCADE")
    
    print("Adding category...")
    c.execute("INSERT INTO categories (name, slug, icon, color, description, order_num) VALUES (%s, %s, %s, %s, %s, %s) RETURNING id",
              ('Frontend', 'frontend', '📚', '#3b82f6', 'Veb-saytlar yaratish', 1))
    cat_id = c.fetchone()[0]
    
    print("Adding course...")
    c.execute("INSERT INTO courses (category_id, title, slug, description, icon, level, order_num) VALUES (%s, %s, %s, %s, %s, %s, %s) RETURNING id",
              (cat_id, 'HTML Asoslari', 'html-asoslari', 'Veb-sahifalar yaratish', '🌐', 'boshlangich', 1))
    course_id = c.fetchone()[0]
    
    print("Adding lessons...")
    for i in range(1, 11):
        title = f"HTML darsi {i}"
        slug = f"html-darsi-{i}"
        content = f"<div class='glass-card'><h2 class='neon-text-blue'>{title}</h2><p>Bu darsda biz HTML ning {i}-qismini o'rganamiz.</p></div>"
        c.execute("INSERT INTO lessons (course_id, title, slug, content, order_num) VALUES (%s, %s, %s, %s, %s)",
                  (course_id, title, slug, content, i))
    
    conn.commit()
    conn.close()
    print("Mini seed completed!")

if __name__ == "__main__":
    mini_seed()
