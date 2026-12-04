from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
from database import engine, get_db
from schemas import StudentCreate, StudentResponse


# Create database tables
models.Base.metadata.create_all(bind=engine)


app = FastAPI(title="Student CRUD API")


# --------------------------------
# 1. CREATE STUDENT
# --------------------------------

@app.post("/students/", response_model=StudentResponse)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):

    existing_student = db.query(models.Student).filter(
        models.Student.email == student.email
    ).first()

    if existing_student:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    new_student = models.Student(
        name=student.name,
        email=student.email,
        age=student.age,
        course=student.course
    )

    db.add(new_student)

    db.commit()

    db.refresh(new_student)

    return new_student


# --------------------------------
# 2. GET ALL STUDENTS
# --------------------------------

@app.get("/students/", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):

    students = db.query(models.Student).all()

    return students


# --------------------------------
# 3. GET STUDENT BY ID
# --------------------------------

@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):

    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# --------------------------------
# 4. UPDATE STUDENT
# --------------------------------

@app.put("/students/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student_data: StudentCreate,
    db: Session = Depends(get_db)
):

    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    existing_email = db.query(models.Student).filter(
        models.Student.email == student_data.email,
        models.Student.id != student_id
    ).first()

    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    student.name = student_data.name
    student.email = student_data.email
    student.age = student_data.age
    student.course = student_data.course

    db.commit()

    db.refresh(student)

    return student


# --------------------------------
# 5. DELETE STUDENT
# --------------------------------

@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):

    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)

    db.commit()

    return {
        "message": "Student deleted successfully"
    }