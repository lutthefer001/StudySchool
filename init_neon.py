from app import init_db
import sys

if __name__ == "__main__":
    try:
        print("Neon databaseini sozlash boshlanmoqda...")
        init_db()
        print("DONE: Neon database muvaffaqiyatli sozlandi!")
    except Exception as e:
        print(f"ERROR: {str(e)}")
        sys.exit(1)
