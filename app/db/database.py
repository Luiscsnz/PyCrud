from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, DeclarativeBase


DATABASE_URL = "postgresql+psycopg2://lsanchez:L1005872266@localhost/py_crud_db"

engine = create_engine(
    DATABASE_URL, echo=True
)

class Base(DeclarativeBase):
    pass

SessionLocal = sessionmaker(bind=engine)
