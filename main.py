from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import csv
from models import StudentGrade
from schemas import StudentGradeCreate, StudentGradeUpdate, StudentGradeOut
from database import SessionLocal, engine
from crud import get_student, get_students, create_student, update_student, delete_student

app = FastAPI(title="Student Grades API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/students/", response_model=StudentGradeOut, status_code=status.HTTP_201_CREATED)
def create_student_recrod(student: StudentGradeCreate, db: Session = Depends(get_db)):
    return get_students(db, skip=skip, limit=limit)

@app.get("/students/", response_model=List[StudentGradeOut])
def read_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_students(db, skip=skip, limit=limit)

@app.get("/students/{student_id}", response_model=StudentGradeOut)
def read_student(student_id: int, db: Session = Depends(get_db)):
    db_student = get_student(db, student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return db_student

@app.put("/students/{student_id}", response_model=StudentGradeOut)
def update_student_record(student_id: int, student: StudentGradeUpdate, db: Session = Depends(get_db)):
    updated = update_student(db, student_id, student)
    if updated is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated

@app.delete("/students/{student_id}", response_model=StudentGradeOut)
def delete_student_record(student_id: int, db: Session = Depends(get_db)):
    deleted = delete_student(db, student_id)
    if deleted is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return deleted

@app.post("/load-csv/")
def load_csv_data(db: Session = Depends(get_db)):
    with open("students.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            db_student = StudentGrade(
                surname=row['Фамилия'],
                name=row['Имя'],
                faculty=row['Факультет'],
                course=row['Курс'],
                grade=int(row['Оценка'])
            )
            db.add(db_student)
        db.commit()
    return {"message": "CSV loaded successfully"}
            