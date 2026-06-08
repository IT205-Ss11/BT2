# code ban đầu :
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# dict employee gồm 4 key 
# dict ko truy cập phần tử = index giống list
# muốn lấy mã Nhân viên "NV001" : 
# employee["employee_id"]

# full_name = employee["name"] gây lỗi vì ko có key "name" trong dict
# key đúng để lấy họ tên nhân viên là :
# employee["full_name"]

# employee["employee_status"] = "official" chưa cập nhật trạng thái 
# vì ko có key "employee_status" trong dict 
# muốn cập nhật dùng key "status"
employee["status"] = "official"

# dict ko dùng phương thức append()
# thêm lương cơ bản base_salary = 15000000 :
employee["base_salary"] = 15000000

# del employee["team"] lỗi vì key "team" ko tồn tại trong dict
# muốn xóa thông tin phòng ban: 
del employee["department"]

print(f"- Mã nhân viên : {employee["employee_id"]}\n"
      f"- Họ và tên nhân viên : {employee["full_name"]}\n"
      f"- Thông tin nhân viên sau xử lý : \n"
      f"{employee}")


