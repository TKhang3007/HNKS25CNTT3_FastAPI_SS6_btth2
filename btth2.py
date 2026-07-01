from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

class CreateStudent(BaseModel):
    code: str
    name: str
    email: str
    age: int

class UpdateStudent(BaseModel):
    code: str
    name: str
    email: str
    age: int

@app.post("/students", status_code=201)
def create_student(student_cls: CreateStudent):
    for student in students:
        if student["code"] == student_cls.code:
            raise HTTPException(status_code=400, detail="Ma khong duoc trung")
    if not student_cls.name.strip():
        raise HTTPException(status_code=400, detail="Name khong duoc rong")
    if not student_cls.email.strip():
        raise HTTPException(status_code=400, detail="Email khong duoc rong")
    if student_cls.age <= 0:
        raise HTTPException(status_code=400, detail="Age phai lon hon 0")
    add_student = {
        "id": max(student["id"] for student in students) + 1,
        "code": student_cls.code,
        "name": student_cls.name,
        "email": student_cls.email,
        "age": student_cls.age
    }
    students.append(add_student)
    return {
        "message": "Them sinh vien thanh cong",
        "data": add_student
    }

@app.get("/students")
def get_students(keyword: str | None = None, min_age: int | None = None, max_age: int | None = None):
    result = []

    if keyword is None and min_age is None and max_age is None:
        return {
            "message": "Danh sach sinh vien",
            "data": students
        }

    for student in students:
        if keyword is not None:
            if (keyword.lower() not in student["code"].lower() 
                and keyword.lower() not in student["name"].lower() 
                and keyword.lower() not in student["email"].lower()):
                continue
        if min_age is not None:
            if student["age"] < min_age:
                continue
        if max_age is not None:
            if student["age"] > max_age:
                continue
        result.append(student)
    if not result:
        raise HTTPException(status_code=404, detail="Student not found")
    return {
        "message": "Tim thay sinh vien",
        "data": result
    }

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return {
                "message": "Tim thay sinh vien",
                "data": student
            }
    raise HTTPException(status_code=404, detail="Student not found")

@app.put("/students/{student_id}")
def update_student(student_id: int, student_cls: UpdateStudent):
    for index, student in enumerate(students):
        if student["id"] == student_id:
            if not student_cls.name.strip():
                raise HTTPException(status_code=400, detail="Name khong duoc rong")
            if not student_cls.email.strip():
                raise HTTPException(status_code=400, detail="Email khong duoc rong")
            if student_cls.age <= 0:
                raise HTTPException(status_code=400, detail="Age phai lon hon 0")
            for item in students:
                if item["code"] == student_cls.code and item["id"] != student_id:
                    raise HTTPException(status_code=400, detail="Ma khong duoc trung")
            students[index].update(student_cls.model_dump())
            return {
                "message": "Cap nhat thanh cong",
                "data": students[index]
            }
    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for index, student in enumerate(students):
        if student["id"] == student_id:
            students.pop(index)
            return {
                "message": "Xoa thanh cong",
                "data": student
            }
    raise HTTPException(status_code=404, detail="Student not found")