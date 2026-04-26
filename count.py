import psycopg2
NEON_DB_URL = "postgresql://neondb_owner:npg_JP6QRT5ZNfHq@ep-plain-forest-ambckbbv-pooler.c-5.us-east-1.aws.neon.tech/neondb?sslmode=require"
conn = psycopg2.connect(NEON_DB_URL)
cur = conn.cursor()
cur.execute("SELECT count(*) FROM courses")
print(f"Courses: {cur.fetchone()[0]}")
cur.execute("SELECT count(*) FROM lessons")
print(f"Lessons: {cur.fetchone()[0]}")
conn.close()
