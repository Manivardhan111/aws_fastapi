
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError


from app.models.student import Student
from app.schemas.student import StudentCreate



def create_student(db: Session, student_data: StudentCreate):

    student = Student(
        first_name=student_data.first_name,
        last_name=student_data.last_name,
        email=student_data.email,
        phone=student_data.phone,
        age=student_data.age,
        course=student_data.course
    )

    try:
        db.add(student)
        db.commit()
        db.refresh(student)

        return student

    except IntegrityError:
        db.rollback()
        raise


def get_students(db: Session):
    return db.query(Student).order_by(Student.id).all()


def get_student_by_id(db: Session, student_id: int):
    return db.query(Student).filter(
        Student.id == student_id
    ).first()









from app.schemas.student import StudentUpdate


def update_student(
    db: Session,
    student: Student,
    student_data: StudentUpdate
):
    update_data = student_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)

    return student




def delete_student(db: Session, student: Student):
    db.delete(student)
    db.commit()

    return True




def get_students_paginated(
    db: Session,
    skip: int = 0,
    limit: int = 10
):
    return (
        db.query(Student)
        .order_by(Student.id)
        .offset(skip)
        .limit(limit)
        .all()
    )
