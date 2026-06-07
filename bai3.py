# Phân tích và thiết kế giải pháp
# 1. Input/Output các hàm
# Hàm	                                            Input	                    Output
# display_menu()	                                Không	                    Không
# display_students(student_list)	                List học viên	            Không
# validate_score(score_input)	                    Chuỗi điểm nhập vào	        True / False
# find_student_by_id(student_list, student_id)	    Danh sách, mã HV	        Index hoặc -1
# add_student(student_list)	                        Danh sách học viên	        Không
# update_score(student_list)	                    Danh sách học viên	        Không
# get_rank(average_score)	                        Điểm trung bình	            Chuỗi xếp loại
# evaluate_students(student_list)	                Danh sách học viên	        Không
# 2. Lý do tách thành nhiều hàm
# Dễ đọc và dễ bảo trì
# Tránh code dài
# Tái sử dụng được các hàm như validate_score(),find_student_by_id()
# Dễ kiểm tra lỗi và nâng cấp hệ thống

students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def menu():
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")

def check_score(score_input):
    try:
        score = float(score_input)
        return 0 <=score<= 10
    except ValueError:
        return False

def find_student(students,code):
    for index, student in enumerate(students):
        if student["student_id"] ==code:
            return index
    return -1

def show_students(students):
    if not students:
        print("Danh sách học viên hiện đang trống.")
        return
    for index, student in enumerate(students, start=1):
        print(f"{index}. Mã: {student['student_id']} | Tên: {student['name']} | Toán: {student['math_score']} | Anh: {student['english_score']}")

def input_student(students):
    while True:
        code = input("Nhập mã học viên: ").strip().upper()
        if find_student(students,code) != -1:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break
    while True:
        name = input("Nhập tên học viên: ").strip()
        if name:
            name= name.title()
            break
        print("Tên học viên không được để trống!")
    while True:
        math = input("Nhập điểm Toán: ")
        if check_score(math):
            math =float(math)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
    while True:
        english = input("Nhập điểm Anh: ")
        if check_score(english):
            english =float(english)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
    students.append({"student_id": code,"name": name,"math_score": math,"english_score": english})
    print("Thêm học viên thành công!")

def edit_score(students):
    code = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    index = find_student(students, code)
    if index ==-1:
        print(f"Không tìm thấy học viên mang mã {code}!")
        return

    while True:
        math = input("Nhập điểm Toán mới: ")
        if check_score(math):
            students[index]["math_score"]= float(math)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    while True:
        english = input("Nhập điểm Anh mới: ")
        if check_score(english):
            students[index]["english_score"] =float(english)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
    print("Cập nhật điểm thành công!")

def rank_student(avg):
    if avg >= 8:
        return "Giỏi"
    elif avg >= 6.5:
        return "Khá"
    elif avg >= 5:
        return "Trung bình"
    return "Yếu"

def show_rank(students):
    if not students:
        print("Danh sách học viên hiện đang trống.")
        return
    for student in students:
        avg = (student["math_score"] + student["english_score"]) / 2
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {avg:.2f} | Xếp loại: {rank_student(avg)}")

while True:
    menu()
    select = input("Chọn chức năng: ")
    if select =="1":
        show_students(students)
    elif select =="2":
        input_student(students)
    elif select =="3":
        edit_score(students)
    elif select =="4":
        show_rank(students)
    elif select =="5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")