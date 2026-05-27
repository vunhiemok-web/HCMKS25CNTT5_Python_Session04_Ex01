sum = int(input("Nhập tổng tiền hóa đơn ban đầu(VD:600000): "))
discount = sum * 0.1
if sum >= 500000:
    sum -= discount
    
print("--- Hóa đơn của khách hàng ---")
print(f"Số tiền giảm: {discount}")
print(f"Tổng tiền là: {sum}")