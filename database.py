from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://student_database_8fyk_user:a5bmx6jlN2pNwKbztTe30FxafsIwwP9K@dpg-dcqc7kjl550s73baq6ug-a.oregon-postgres.render.com/student_database_8fyk"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()