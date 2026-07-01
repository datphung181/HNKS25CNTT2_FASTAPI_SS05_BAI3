from fastapi import FastAPI, Response, status
from pydantic import BaseModel

app = FastAPI()

# Input:
# - Request Body: student_id, course_id.

# Output:
# - Thành công: thêm đăng ký mới, trả về 201 Created.
# - Thất bại: trả về thông báo lỗi.

# Giải pháp:
# - Kiểm tra student_id.
# - Kiểm tra course_id.
# - Kiểm tra đăng ký trùng.
# - Kiểm tra khóa học còn chỗ.
# - Thêm đăng ký mới.

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]

courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]

registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]


class Registration(BaseModel):
    student_id: int
    course_id: int


@app.post("/registrations", status_code=status.HTTP_201_CREATED)
def create_registration(registration: Registration):
    # Kiểm tra student
    student_exists = False
    for student in students:
        if student["id"] == registration.student_id:
            student_exists = True
            break

    if not student_exists:
        return {"detail": "Student not found"}

    # Kiểm tra course
    course_exists = False
    capacity = 0

    for course in courses:
        if course["id"] == registration.course_id:
            course_exists = True
            capacity = course["capacity"]
            break

    if not course_exists:
        return {"detail": "Course not found"}

    # Kiểm tra đăng ký trùng
    for item in registrations:
        if (
            item["student_id"] == registration.student_id
            and item["course_id"] == registration.course_id
        ):
            return {
                "detail": "Student already registered this course"
            }

    # Kiểm tra sĩ số
    total = 0
    for item in registrations:
        if item["course_id"] == registration.course_id:
            total += 1

    if total >= capacity:
        return {
            "detail": "Course is full"
        }

    # Thêm đăng ký
    new_registration = {
        "id": len(registrations) + 1,
        "student_id": registration.student_id,
        "course_id": registration.course_id
    }

    registrations.append(new_registration)

    return {
        "message": "Đăng ký thành công",
        "data": new_registration
    }