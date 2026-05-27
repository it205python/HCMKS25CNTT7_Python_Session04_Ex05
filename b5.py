i = 1
total = 0
count_big_bill = 0
count_bill = 0

while True:
    cus_bill = int(input(f'Khách hàng {i} - Nhập giá trị hóa đơn: '))

    is_check = input('Có muốn nhập tiếp không? (C/K): ')

    count_bill = i

    total += cus_bill

    if (cus_bill >= 1000000):
        count_big_bill += 1

    if (is_check.lower() == 'k'):
        print('Thoát chương trình')
        break

    i += 1

print('--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---')
print(f'Tổng hóa đơn đã xử lý: {count_bill} hóa đơn')
print(f'Tổng doanh thu ngày hôm nay: {total} VND')
print(f'Số hóa đơn lớn (>= 1.000.000 VND): {count_big_bill} hóa đơn')
print(f'Tỷ lệ hóa đơn lớn đạt: {(count_big_bill / count_bill) * 100} trên tổng số đơn hàng')