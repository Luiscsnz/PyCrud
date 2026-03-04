from sqlalchemy import create_engine, text

engine = create_engine(
    "postgresql+psycopg2://lsanchez:L1005872266@localhost/py_crud_db"
)

with engine.connect() as conn:
    result = conn.execute(text("SELECT * FROM USERS"))
    print(result.fetchone())
