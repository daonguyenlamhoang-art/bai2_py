sum_price = 0
date = 0

for i in range(1, 8):
    doanhThu = int(input(f"Nhập doanh thu Ngày {i}: "))
    
    sum_price = sum_price + doanhThu
    
    if doanhThu >= 5000000:
        date = date + 1

avg = sum_price / 7
print("Tổng doanh thu cả tuần:", sum_price, "VND")
print("Doanh thu trung bình mỗi ngày:", int(avg), "VND")
print("Số ngày đạt doanh thu mục tiêu:", date, "ngày")