from pydantic import BaseModel
from typing import Optional

class StudentGradeBase(BaseModel):
    surmane: str
    name: str
    faculty: str
    course: str
    grade: int

class StudentGradeCreate(StudentGradeBase):
    pass

class StudentGradeUpdate(StudentGradeBase):
    pass

class StudentGradeOut(StudentGradeBase):
    id: int

    class Config:
        from_atributes = True