laptop_stock = 0
phone_stock = 0
tablet_stock = 0

while True:
    print('1. Xem báo cáo tồn kho')
    print('2. Nhập kho')
    print('3. Xuất kho')
    print('4. Cảnh báo hàng tổn kho thấp')
    print('5. Thoát chương trình')
    
    choose = int(input('nhập lựa chọn của bạn: '))
    
    match choose:
        case 1:
            print("\n--- BÁO CÁO TỒN KHO ---")
            print(f"Laptop ({laptop_stock}): ", end="")
            for j in range(laptop_stock):
                print("*", end="")
            print()
            
            print(f"Điện thoại ({phone_stock}): ", end="")
            for j in range(phone_stock):
                print("*", end="")
            print()
            
            print(f"Máy tính bảng ({tablet_stock}): ", end="")
            for j in range(tablet_stock):
                print("*", end="")
            print()
        case 2:
            print('1. Laptop\n 2.Phone\n 3.Tablet')
            import_choice = int(input('Chọn mặt hàng muốn nhập: '))
            
            if import_choice == 0:
                continue
                
            quantity_increase = int(input('nhập số lượng cần nhập thêm: '))
            if quantity_increase >= 0:
                match import_choice:
                    case 1:
                        laptop_stock += quantity_increase
                        print('nhập thành công')
                    case 2:
                        phone_stock += quantity_increase
                        print('nhập thành công')
                    case 3:
                        tablet_stock += quantity_increase
                        print('nhập thành công')
                    case _:
                        print('lỗi giao dịch')
            else:
                print('số lượng không hợp lệ vui lòng nhập lại!')
                
        case 3:
            print('1. Laptop\n 2.Phone\n 3.Tablet')
            export_choice = int(input('Chọn mặt hàng muốn xuất: '))
                
            if export_choice == 0:
                    continue
                
            quantity_decrease = int(input('nhập số lượng cần xuất thêm: '))
            if quantity_decrease >= 0:
                match export_choice:
                    case 1:
                        if quantity_decrease > laptop_stock:
                            print('không đủ hàng! yêu câu bị hủy')
                        else:
                            laptop_stock -= quantity_decrease
                            print('xuất thành công')
                    case 2:
                        if quantity_decrease > phone_stock:
                            print('không đủ hàng! yêu câu bị hủy')
                        else:
                            phone_stock -= quantity_decrease
                            print('xuất thành công')
                    case 3:
                        if quantity_decrease > tablet_stock:
                            print('không đủ hàng! yêu câu bị hủy')
                        else:
                            tablet_stock -= quantity_decrease
                            print('xuất thành công')
                    case _:
                        print('lỗi giao dịch')
            else:
                print('số lượng không hợp lệ vui lòng nhập lại!')    

        case 4:
            if laptop_stock < 10:
                print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop_stock} sản phẩm).")
            if phone_stock < 10:
                print(f"[CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn {phone_stock} sản phẩm).")
            if tablet_stock < 10:
                print(f"[CẢNH BÁO] Mặt hàng Máy tính bảng sắp hết (Chỉ còn {tablet_stock} sản phẩm).")
        case 5:
            print('Chương trình kết thúc')
            break
        case _:
            print('Không hợp lệ vui lòng nhập lại!')