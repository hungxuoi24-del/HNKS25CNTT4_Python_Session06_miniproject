qty_laptop = 0
qty_phone = 0
qty_tablet = 0

while True:
    print("\n----- MENU -----")
    print("1. Xem báo có tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    # Chức năng 1
    if choice == "1":
        print(f"\nlaptop: {qty_laptop}")
        for laptop in range(qty_laptop):
            print("*", end = "")
        print()

        print(f"phone: {qty_phone}")
        for phone in range(qty_phone):
            print("*", end = "")
        print()

        print(f"tablet: {qty_tablet}")
        for tablet in range(qty_tablet):
            print("*", end = "")
        print()

    # Chức năng 2        
    elif choice == "2":
        print("\n1. Laptop")
        print("2. Phone") 
        print("3. Tablet")
        product = input("Bạn muốn nhập hàng nào: ")
        
        # kiểm tra số lượng nhập có hợp lệ 0
        while True:
            quantity = int(input("Nhập số lượng cần thêm: "))

            if quantity < 0:
                print("Số lượng không hợp lệ! Nhập lại: ")
            else:
                break
        
        # xem người dùng muốn nhập loại nào và cập nhật vào kho
        if product == "1":
            qty_laptop += quantity
            print("Nhập hàng thành công")
        elif product == "2":
            qty_phone += quantity
            print("Nhập hàng thành công")
        elif product == "3": 
            qty_tablet += quantity
            print("Nhập hàng thành công")
        else:
            print("Lựa chọn không hợp lệ")

    # Chức năng 3
    elif choice == "3":
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")
        product = input("Nhập mặt hàng muốn xuất: ")

        # kiểm tra số lượng hàng muốn xuất
        while True:
            quantity = int(input("Nhập số lượng hàng muốn xuất: "))

            if quantity < 0:
                print("Số lượng không hợp lệ! nhập lại")
            else:
                break
        
        # Cập nhật hàng trong kho khi người dùng chọn xuất hàng
        if product == "1":
            if quantity > qty_laptop:
                print("Không đủ hàng trong kho!")
            else:
                qty_laptop -= quantity
                print("Xuất hàng thành công")
        
        elif product == "2":
            if quantity > qty_phone:
                print("Không đủ hàng trong kho!")
            else:
                qty_phone -= quantity
                print("Xuất hàng thành công")

        elif product == "3":
            if quantity > qty_tablet:
                print("Không đủ hàng trong kho!")
            else:
                qty_tablet -= quantity
                print("Xuất hàng thành công")

    # chức năng 4
    elif choice == "4":
        if qty_laptop < 10:
            print(f"CẢNH BÁO: Mặt hàng sắp hết chỉ còn {qty_laptop}")
        if qty_phone < 10:
            print(f"CẢNH BÁO: Mặt hàng sắp hết chỉ còn {qty_phone}")
        if qty_tablet < 10:
            print(f"CẢNH BÁO: Mặt hàng sắp hết chỉ còn {qty_tablet}")

    # chức năng 5
    elif choice == "5":
        print("Thoát chương trình")
        break

    else:
        print("Lỗi! vui lòng nhập lại lựa chọn của bạn: ")
    