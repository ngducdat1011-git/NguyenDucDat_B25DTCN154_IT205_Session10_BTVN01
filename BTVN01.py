""" 
input: cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]
mã sản phẩm: str, tên sản phẩm: str, số lượng: int, đơn giá: int
output:
hiển thị giỏ hàng

giải pháp: dùng for,if , list, append(), remove(), pop()

"""


cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n========== MENU ==========")
    print("1. Xem giỏ hàng")
    print("2. Thêm sản phẩm")
    print("3. Cập nhật số lượng")
    print("4. Xóa sản phẩm")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    match choice:
        case 1:
            total_quantity = 0
            total_price = 0

            print("\n===== GIỎ HÀNG =====")
            print(f"{'Mã'}{'Tên sản phẩm'}{'SL'}{'Đơn giá'}{'Thành tiền'}")

            for item in cart_items:
                product_id = item[0]
                product_name = item[1]
                quantity = item[2]
                price = item[3]

                subtotal = quantity * price

                total_quantity += quantity
                total_price += subtotal

                print(f"{product_id}{product_name}{quantity}{price}{subtotal}")

                print("\nTổng số lượng:", total_quantity)
                print("Tổng tiền:", total_price, "VND")
        case 2:
            product_id = input("Nhập mã sản phẩm: ")
            product_name = input("Nhập tên sản phẩm: ")

            quantity = input("Nhập số lượng: ")
            price = input("Nhập đơn giá: ")

            if quantity.isdigit() == False or price.isdigit() == False:
                print("Số lượng và đơn giá phải là số.")
                continue

            quantity = int(quantity)
            price = int(price)

            if quantity <= 0 or price < 0:
                print("Dữ liệu không hợp lệ.")
                continue

            found = False

            for item in cart_items:
                if item[0] == product_id:
                    item[2] += quantity
                    found = True
                    print("Đã cộng dồn số lượng.")
                    break

            if found == False:
                cart_items.append([product_id, product_name, quantity, price])
                print("Đã thêm sản phẩm mới.")
        case 3:
            product_id = input("Nhập mã sản phẩm: ")
            new_quantity = input("Nhập số lượng mới: ")

            if new_quantity <= 0:
                print("Số lượng không hợp lệ.")
                continue
            found = False

            for item in cart_items:
                if item[0] == product_id:
                    item[2] = new_quantity
                    found = True
                    print("Cập nhật thành công.")
                    break

            if found == False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
        case 4:
            product_id = input("Nhập mã sản phẩm cần xóa: ")
            found = False

            for item in cart_items:
                if item[0] == product_id:
                    cart_items.remove(item)
                    found = True
                    print("Đã xóa sản phẩm.")
                    break
            if found == False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
        case 5:
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ.")