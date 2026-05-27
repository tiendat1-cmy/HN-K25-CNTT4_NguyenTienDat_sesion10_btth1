cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]
while True:
    choice = input('''SHOPEE CART MANAGEMENT SYSTEM
--------------------------------------
1. Xem chi tiêt giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn sô lượng
3. Cập nhật sô lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chưong trinh
-------------------------------------
Mời bạn chọn chức năng (1-5): ''')
    match choice :
        case '1' :
            print(" === CHI TIẾT GIỎ HÀNG ===")
            print(f"{'STT ': <6} | {'Mã SP':<10} | {'Tên Sản Phẩm': <30} | {'SL' : <15} | {'Đơn Giá':<15} | {'Thành tiền' : <15}")
            print('-' * 65)
            total_price = 0
            total_quantity = 0
            for index,i in enumerate(cart_items,start=1) :
                product_id = i[0]
                product_name =i[1]
                quantity = i[2]
                price = i[3]

                subtotal = quantity * price
                total_quantity += quantity
                total_price += subtotal
                print(f"{index : <6} | {product_id: <10} | {product_name:<30} | {quantity : <15} | {price :<15,} | {subtotal : <15}")
            print('-' * 65)
            print(f"=> Tổng số lượng sản phẩm trong giỏ :{total_quantity}")
            print(f"Tổng tiền thanh toán {total_price}")
        case '2' :
            product_id = input("Nhập mã sản phẩm: ").strip()
            product_name = input("Nhập tên sản phẩm: ").strip()
            quantity = int(input("Nhập số lượng sản phẩm:"))
            price = int(input("Nhập đơn giá: "))

            if quantity <= 0 or price < 0 :
                print("Lỗi không được nhập số lượng và đơn giá âm !")
                continue
            found = False
            for i in cart_items :
                if i[0] == product_id: 
                    i[2] += quantity
                    found = True
                    print("Đã cập nhập số lượng trong giỏ hàng")
                    break
            if not found :
                cart_items.append([product_id,product_name,quantity,price])
                print("Thêm mới sản phảm thành công !")
        case '3' :
            product_id = input("Nhập mã sản phẩm cần thay đổi").strip()
            new_quantity = int(input("Nhập số lượng cần thay đổi"))
            if new_quantity < 0 :
                print("Lỗi số lượng phải lớn hơn 0")
                continue
            found = False
            for i in cart_items :
                if i[0] == product_id :
                    i[2] = new_quantity
                    found = True
                    print("Cập nhập số lượng thành công ")
                    break
            if found == False :
                print("Không tìm thấy sản phẩm")
        case '4' :
            product_id = input("Nhập mã sản phẩm bạn muốn xóa: ")
            found = False
            for i in cart_items :
                if i[0] == product_id :
                    cart_items.remove(i)
                    found = True
                    print("Xóa sản phẩm thành công ")
                    break
            if found == False :
                print("Mã sản phảm không tồn tại ")
        case '5' :
            print("Thoát chương trình")
            break
        case _ :
            print("\nNhập lựa chọn không phải số từ 1-5 hoặc nhập chữ.Vui lòng nhập lại !")
            continue
