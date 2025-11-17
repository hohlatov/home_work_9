from stud_service import StudentService

if __name__ == '__main__':
    service = StudentService("postgresql://postgres:postgres@localhost:5432/students_db")
    service.load_from_csv('students.csv')

    print("Студенты АВТФ:")
    for s in service.get_students_by_faculty('АВТФ'):
        print(f" {s.surname} {s.name} - {s.course}: {s.grade}")

    print("\nУникальные курсы:")
    print(service.get_unique_courses())

    print(f"\nСредний балл по ФТФ: {service.get_average_grade_by_faculty('ФТФ')}")

    print("\nСтуденты по курсу 'Информатика' с оценкой < 30:")
    for s in service.get_students_with_low_grade_by_course('Информатика'):
        print(f" {s.surname} {s.name} ({s.faculty}): {s.grade}")

    service.close