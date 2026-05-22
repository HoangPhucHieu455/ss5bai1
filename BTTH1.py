total_money = int(input("Nhập vào tổng số tiền hóa đơn : "))
print("________HÓA ĐƠN THANH TOÁN RIKKEI STORE  ______")
if total_money < 500000 :
    print("khách hàng không được giảm giá ")
    print(f"Tổng số tiền khách phải trả là : {total_money}")
elif total_money >= 500000 :
    print("khách hàng được giảm giá 10 % !")
    print(f"Số tiền khách được giảm giá là : {int(total_money*0.1)}")
    print(f"Tổng số tiền khách phải trả  là : {int(total_money-(total_money*0.1))}")