from sqlalchemy import Column, Integer, String
from database import Base

class Course(Base):
    __tablename__ = "course"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    description = Column(String(500))
    code = Column(String(100), nullable=False)

