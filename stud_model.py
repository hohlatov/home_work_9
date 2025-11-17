from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class StudentGrade(Base):
    __tablename__ = 'student_grades'

    id = Column(Integer, primary_key=True, autoincrement=True)
    surname = Column(String, nullable=False)
    name = Column(String, nullable=False)
    faculty = Column(String, nullable=False)
    course = Column(String, nullable=False)
    grade = Column(String, nullable=False)

    def __repr__(self):
        return f"<StudentGrade({self.surname} {self.name}, {self.faculty}, {self.course}, {self.grade})"