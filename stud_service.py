import csv
from sqlalchemy import func, create_engine
from sqlalchemy.orm import sessionmaker
from stud_model import Base, StudentGrade

class StudentService:
    def __init__(self, db_url=None):
        if db_url is None:
            db_url = "postgresql://postgres:postgres@localhost:5432/students_db"
        self.engine = create_engine(db_url, echo=False)
        Base.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()

    def load_from_csv(self, csv_path):
        with open(csv_path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                record = StudentGrade(
                    surname=row['Фамилия'],
                    name=row['Имя'],
                    faculty=row['Факультет'],
                    course=row['Курс'],
                    grade=int(row['Оценка'])

                )
                self.session.add(record)
        self.session.commit()
        print(f"Данный из {csv_path} успешно загружены.")

    def get_students_by_faculty(self, faculty):
        return self.session.query(StudentGrade).filter(StudentGrade.faculty == faculty).all()
    
    def get_unique_courses(self):
        return [course[0] for course in self.session.query(StudentGrade.course).distinct()]
    
    def get_average_grade_by_faculty(self, faculty):
        avg = self.session.query(func.avg(StudentGrade.grade)).filter(StudentGrade.faculty == faculty).scalar()
        return round(float(avg), 2) if avg is not None else 0.0

    def get_students_with_low_grade_by_course(self, course, threshold=30):
        return self.session.query(StudentGrade).filter(
            StudentGrade.course == course,
            StudentGrade.grade < threshold
        ).all()
    
    def close(self):
        self.session.close()