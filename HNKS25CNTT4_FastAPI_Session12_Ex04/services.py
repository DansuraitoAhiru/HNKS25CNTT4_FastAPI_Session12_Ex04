from sqlalchemy.orm import Session
from models import StudentModel
from fastapi import HTTPException

def delete_student_service(db: Session, student_id: int):
    student = db.get(StudentModel, student_id)

    if student is None:
        raise HTTPException (
            status_code=404,
            detail="Học viên không tồn tại trong hệ thống"
        )
    
    deleted_student = {
        "id": student.id,
        "full_name": student.full_name,
        "email": student.email
    }
    db.delete(student)
    db.commit()
    return deleted_student