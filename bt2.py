# Dictionary employee gồm những key employee_id full_name department status
# employee_id = employee[0]  gây lỗi vì employee dictionary nên không truy cập bằng chỉ số
# Dictionary không truy cập phần tử bằng index giống list 
# Muốn lấy mã nhân viên "NV001", cần viết lệnh employee_id = employee["employee_id"]
# full_name = employee["name"] gây lỗi vì trong đó không có key name
# Key đúng để lấy họ tên nhân viên là "full_name"
# employee["employee_status"] = "official" chưa cập nhật đúng trạng thái nhân viên vì câu lệnh sẽ tạo thêm 1 key mới thay vì cập nhật
# Muốn cập nhật trạng thái nhân viên, cần dùng key status
# employee.append("base_salary", 15000000) gây lỗi vì dictionary không có phương thức append()
# Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh employee["base_salary"] = 15000000
# del employee["team"] gây lỗi vì nó k có key "team"
# Muốn xóa thông tin phòng ban, cần dùng key  "department"
# sửa code

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}
employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]

print("- Mã nhân viên:", employee_id)
print("- Họ tên nhân viên:", full_name)
print("- Thông tin nhân viên sau xử lý: \n", employee)