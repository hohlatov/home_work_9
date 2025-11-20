from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class StudentGrade(Base):
    __tablename__ = 'student_grades'

    id = Column(Integer, primary_key=True, index=True)
    surname = Column(String(100), nullable=False)
    name = Column(String(100), nullable=False)
    faculty = Column(String(100), nullable=False)
    course = Column(String(100), nullable=False)
    grade = Column(Integer, nullable=False)

    # def __repr__(self):
    #     return f"<StudentGrade({self.surname} {self.name}, {self.faculty}, {self.course}, {self.grade})"