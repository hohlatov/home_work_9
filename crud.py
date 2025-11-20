from sqlalchemy.orm import Session
from models import StudentGrade
from schemas import StudentGradeCreate, StudentGradeUpdate

def get_student(db: Session, student_id: int):
    return db.qury(StudentGrade).filter(StudentGrade.id == student_id).first()

def get_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(StudentGrade).offset(skip).limit(limit).all()

def create_student(db: Session, student: StudentGradeCreate):
    db_student = StudentGrade(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def update_student(db: Session, student_id: int, student_update: StudentGradeUpdate):
    db_student = get_student(db, student_id)
    if db_student is None:
        return None
    for key, value in student_update.model_dump().items():
        setattr(db_student, key, value)
    db.commit()
    db.refresh(db_student)
    return db_student

def delete_student(db: Session, student_id: int):
    db_student = get_student(db, student_id)
    if db_student is None:
        return None
    db.delete(db_student)
    db.commit()
    return db_student