# Thiếu lệnh điều hướng vòng lặp (continue) hoặc cấu trúc rẽ nhánh chưa triệt để (if...else).
# Khi điều kiện sai phạm xảy ra (working_days == 0), chúng ta muốn chương trình bỏ qua toàn bộ phần code phía dưới để nhảy ngay sang lượt lặp tiếp theo (nhân viên tiếp theo). 
# Nhưng code cũ lại để phần gửi email nằm "khơi khơi" ở luồng chạy chung của vòng lặp, khiến ai cũng phải đi qua nó.

print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

# Vòng lặp chạy đúng 3 lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(f"--- Đang xử lý nhân viên số {employee_number} ---")
    
    # Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))
    
    # Kiểm tra điều kiện vi phạm
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        print("--------------------------------------------------\n")
        continue  # ĐÚNG: Nhảy thẳng sang nhân viên tiếp theo, không chạy xuống dưới nữa
        
    # Luồng xử lý CHỈ dành cho nhân viên hợp lệ (ngày công > 0)
    bonus_amount = working_days * 200000
    print(f"-> Đã gửi Email: Chúc mừng nhận được {bonus_amount} VNĐ tiền thưởng!")
    print("--------------------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")