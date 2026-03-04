from sqlalchemy import select
from app.db.database import SessionLocal
from app.models.users import User

def delete_user(user_id: int):
    db = SessionLocal()
    try:
        stmt = select(User).where(User.id == user_id)
        user = db.execute(stmt).scalar_one_or_none()

        if not user:
            print("No existe")
            return

        db.delete(user)
        db.commit()

        print("Usuario eliminado")

    finally:
        db.close()

if __name__ == "__main__":
    delete_user(1)
