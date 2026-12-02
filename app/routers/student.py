
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.session import get_db
from app.schemas.student import StudentCreate, StudentResponse,StudentUpdate
from app.crud.student import create_student,update_student,get_students_paginated
from fastapi import HTTPException
from typing import List

from app.crud.student import get_students, get_student_by_id

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)



@router.post(
    "/",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def register_student(
    student_data: StudentCreate,
    db: Session = Depends(get_db)
):
    try:
        return create_student(db, student_data)

    except IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="A student with this email already exists"
        )




@router.get("/paginated", response_model=list[StudentResponse])
def list_students_paginated(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    if skip < 0:
        raise HTTPException(
            status_code=400,
            detail="Skip cannot be negative"
        )

    if limit < 1 or limit > 100:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 100"
        )

    return get_students_paginated(db, skip, limit)







@router.get("/", response_model=List[StudentResponse])
def list_students(db: Session = Depends(get_db)):
    return get_students(db)


@router.get("/{student_id}", response_model=StudentResponse)
def retrieve_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = get_student_by_id(db, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student







@router.put("/{student_id}", response_model=StudentResponse)
def edit_student(
    student_id: int,
    student_data: StudentUpdate,
    db: Session = Depends(get_db)
):
    student = get_student_by_id(db, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return update_student(db, student, student_data)



from app.crud.student import delete_student

@router.delete("/{student_id}")
def remove_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = get_student_by_id(db, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    delete_student(db, student)

    return {
        "message": "Student deleted successfully",
        "student_id": student_id
    }
