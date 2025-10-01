from fastapi import FastAPI
from pydantic import BaseModel
import json
import os

app = FastAPI()


class Student(BaseModel):
    name: str
    age: int
    phone: str
    email: str


FILE_NAME = "students.json"

@app.post("/students/")
async def create_student(student: Student):
    new_student = student.dict()

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []
    else:
        data = []

    data.append(new_student)

    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    return {"message": "Student saqlandi!", "student": new_student}
