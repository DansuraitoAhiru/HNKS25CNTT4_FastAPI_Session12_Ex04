# input: endpoint DELETE /students/{student_id} và student_id
# output: status 200 ok, message Xóa thành công kèm dữ liệu sinh viên bị xóa nếu thành công, thất bại thì trả về lỗi 404 Not found
# Đề xuất giải pháp
# Giải pháp 1: Truy vấn học viên bằng .filter().first() để lấy ra student cần tìm rồi delete
# Độ dễ hiểu: làm mấy bài rồi nên cũng dễ hiểu nhưng số lượng code nhiều hơn 1 tí, kiểm soát lỗi ok, có kiểm tra học viên tồn tại, có phù hợp với SQLAlchemy ORM, dễ tách vào Service sure

# Giải pháp 2: Dùng db.get(StudentModel, student_id) để lấy học viên theo khóa chính student_id
# Độ dễ hiểu: mới nhưng cũng dễ hiểu, số lượng code ít hơn, kiểm soát lỗi ok, có kiểm tra học viên tồn tại, rất phù hợp với SQLAlchemy ORM, có dễ tách vào Service
# Chọn phương án 2 vì nếu dùng 1 thì hệ thống phải duyệt qua tất cả dữ liệu rồi mới lọc và lấy ra bản ghi đầu tiên còn 2 thì chỉ cần tìm theo khóa chính, 1 phát ăn nun

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import get_db
from services import delete_student_service

app = FastAPI()

@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = delete_student_service(db, student_id)
    return {"message": "Xóa học viên thành công", "data": student}