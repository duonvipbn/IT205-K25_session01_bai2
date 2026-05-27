#Phan tich loi
"""
Lỗi do cân nặng có kiểu dữ liệu là chuỗi thế nên
 khi tính bmi chuỗi không cộng được với số dẫn đến lỗi
 ghi số mà da kiểu dữ liệu tại vì khi input mặc định là str 
 nên phải ép kiểu dữ liệu
"""

name_patient = input("Nhap ten benh nhan: ")
weight = float(input("Nhap so can nang: "))


print("kiem tra du lieu luu tru")
print(f"benh nhan: {name_patient}")
print(f"So can nang: {weight}")


print("Kieu du lieu luu la: ", type(weight))