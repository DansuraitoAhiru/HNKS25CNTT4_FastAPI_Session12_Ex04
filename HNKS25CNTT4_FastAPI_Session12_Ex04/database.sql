CREATE DATABASE student_data;
USE student_data;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE
);

INSERT INTO students (full_name, email)
VALUES
	('Nguyễn Văn An', 'vana@gmail.com'),
	('Trần Thị Bình', 'binh@gmail.com'),
	('Lê Minh Cường', 'cuong@gmail.com'),
	('Phạm Thu Dung', 'dung@gmail.com'),
	('Hoàng Gia Huy', 'huy@gmail.com');