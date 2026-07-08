from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, String, Integer

Base = declarative_base()

class StudentModel(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(100), nullable=True)
    email = Column(String(100), nullable=True, unique=True)