staff_list = [("Nguyen Van A", 22), ("Thi Mai (Nghỉ ốm)", 0), ("Tran Van C", 15)]

for name, work_days in staff_list:
    print(f"\nXử lý nhân viên: {name}")
    
    if work_days == 0:
        print(f"Nhân viên {name} nghỉ không lương cả tháng!")
        continue  
        
    bonus = work_days * 100000
    print(f"Tính thưởng: {bonus:,} VNĐ")
    print(f"Email gửi tới {name}: Chúc mừng bạn nhận được {bonus:,} VNĐ tiền thưởng Tết!")
