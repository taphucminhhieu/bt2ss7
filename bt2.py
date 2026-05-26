# transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "

# transaction.strip()

# parts = transaction.split("-")

# student_name = parts[0].title()
# course_code = parts[1]
# amount = parts[2]
# status = parts[3].upper()

# print("Học viên:", student_name)
# print("Khóa học:", course_code)
# print("Số tiền:", amount, "VND")
# print("Trạng thái:", status)



# phân tích lỗi 
# transaction.strip() đang bị thừa do không có gắn với biến nào cả nên bị thừa
# parts = transaction.split("-") sai do dấu phân cách là | không phải - nên bị sai 
# do dữ liệu bị dính vào nhau nên chỉ còn có 2 dữ liệu thay vì 4 dữ liệu như ban đầu 
    # dữ liệu dính vào nhau là do .split("-") và nó sẽ tìm  - để phân ra nên sai ngay từ đoạn đó 
# mỗi dữ liệu khi đượcphân tách băng | đều có 1 khoảng trắng thừa ở 2 bên cần xoá ko nó cứ thụt lùi 
# cần chuyển sang chuỗi để làm f-string 

# sửa lỗi: 
transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "


parts = transaction.split("|")

student_name = parts[0].title().strip()
course_code = parts[1].strip()
amount = parts[2].strip()
status = parts[3].upper().strip()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", amount, "VND")
print("Trạng thái:", status)
