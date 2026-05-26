print("=== HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ===")

# Vòng lặp chạy đúng 3 lần cho 3 nhân viên
for employee_number in range(1, 4):
    print("--- Đang xử lý nhân viên số", employee_number, "---")

    # Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))

    # Kiểm tra điều kiện
    if working_days < 1:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
    else:
        bonus_amount = working_days * 200000
        print("➜ Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VND tiền thưởng!")
        print("------------------------------------------------\n")
 

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")


# khi ta nhập vào working_days = 0 thì sau khi nó thực hiện câu lệnh trong block thì nó vẫn thực hiện tiếp tục câu lệnh phía dưới
# nên chúng ta phải ngăn chặn bành cách thêm else để nếu đk ở trên đúng thì thực hiện ở trên còn k thì thực hiện else ở dưới để nó không gửi nhầm email