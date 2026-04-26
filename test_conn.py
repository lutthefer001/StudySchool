import psycopg2
NEON_DB_URL = "postgresql://neondb_owner:npg_JP6QRT5ZNfHq@ep-plain-forest-ambckbbv-pooler.c-5.us-east-1.aws.neon.tech/neondb?sslmode=require"
try:
    conn = psycopg2.connect(NEON_DB_URL)
    print("Connection successful!")
    conn.close()
except Exception as e:
    print(f"Connection failed: {e}")
