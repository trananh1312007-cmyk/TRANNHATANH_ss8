student_name =" nguYen vAn a "
student_code =" rk-001-python"
email = "Student01@GMAIL.COM "

# chuẩn hóa dữ liệu
student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()



# in ra dữ liệu 
print("Họ tên :" , student_name)
print("Mã sinh viên ", student_code)
print("Email : ", email)