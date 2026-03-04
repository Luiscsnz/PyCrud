from sqlalchemy import select
from app.db.database import SessionLocal
from app.models.users import User

def read_users():
    db = SessionLocal()
    try:
        stmt = select(User)
        print("STMT:")
        print(stmt)
        print("END STMT:")
        result = db.execute(stmt)
        print("RES:")
        print(result)
        print("END STMT:")
        users = result.scalars().all()
        print("USERS:")
        print(users)
        print("END USERS:")

        for user in users:
            print(
                user.id,
                user.name,
                user.email,
                user.document_number
            )
    finally:
        db.close()

if __name__ == "__main__":
    read_users()
