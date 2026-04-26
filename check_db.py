import psycopg2
from psycopg2.extras import RealDictCursor

NEON_DB_URL = "postgresql://neondb_owner:npg_JP6QRT5ZNfHq@ep-plain-forest-ambckbbv-pooler.c-5.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

def check():
    conn = psycopg2.connect(NEON_DB_URL)
    c = conn.cursor(cursor_factory=RealDictCursor)
    c.execute("SELECT COUNT(*) as count FROM lessons")
    print(f"Total lessons: {c.fetchone()['count']}")
    c.execute("SELECT COUNT(*) as count FROM courses")
    print(f"Total courses: {c.fetchone()['count']}")
    c.execute("SELECT COUNT(*) as count FROM categories")
    print(f"Total categories: {c.fetchone()['count']}")
    conn.close()

if __name__ == "__main__":
    check()
