from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://student_database_xc8u_user:hLFWq7ScAFrJamlu983CtTkanqVGmy9i@dpg-dcq9mb3l550s73b2n920-a.oregon-postgres.render.com/student_database_xc8u"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()