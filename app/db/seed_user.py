from app.db.database import SessionLocal
from app.models.users import User

def create_user():
    db = SessionLocal()
    try:
        user = User(
            name="Juan Dominguez",
            email="dom@example.com",
            document_number="987654321"
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        print("Usuario creado con ID:", user.id)
    except Exception as e:
        db.rollback()
        print("Error:", e)
    finally:
        db.close()

if __name__ == "__main__":
    create_user()
