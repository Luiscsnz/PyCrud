from sqlalchemy import select
from app.db.database import SessionLocal
from app.models.users import User

def update_user(user_id: int, new_name: str):
    db = SessionLocal()
    try:
        stmt = select(User).where(User.id == user_id)
        user = db.execute(stmt).scalar_one_or_none()

        if not user:
            print("Usuario no encontrado")
            return

        user.name = new_name
        db.commit()
        db.refresh(user)

        print("Usuario actualizado:", user.id, user.name)

    finally:
        db.close()

if __name__ == "__main__":
    update_user(1, "Juan Actualizado")
