product_db = [
    {
        "product_id": "P01",
        "product_name": "Coca Cola",
        "price": 15000,
        "quantity": 15
    },
    {
        "product_id": "P02",
        "product_name": "Pepsi",
        "price": 12000,
        "quantity": 20
    },
    {
        "product_id": "P03",
        "product_name": "Sprite",
        "price": 20000,
        "quantity": 18
    }
]

def display_products(products):
    for index, item in enumerate(products, start=1):
        print(
            f"STT: {index} | "
            f"ID: {item['product_id']} | "
            f"Tên: {item['product_name']} | "
            f"Giá: {item['price']} | "
            f"Số lượng: {item['quantity']}"
        )

def add_product(products):
    product_id = input("Nhập mã sản phẩm: ").upper()

    for item in products:
        if item["product_id"] == product_id:
            print("Mã sản phẩm đã tồn tại.")
            return

    product_name = input("Nhập tên sản phẩm: ")

    while True:
        try:
            price = float(input("Nhập giá: "))
            if price <= 0:
                print("Giá phải lớn hơn 0.")
                continue
            break
        except ValueError:
            print("Giá phải là số.")

    while True:
        try:
            quantity = int(input("Nhập số lượng: "))
            if quantity <= 0:
                print("Số lượng phải lớn hơn 0.")
                continue
            break
        except ValueError:
            print("Số lượng phải là số.")

    new_product = {
        "product_id": product_id,
        "product_name": product_name,
        "price": price,
        "quantity": quantity
    }

    products.append(new_product)
    print("Thêm sản phẩm thành công.")


def update_product(products):
    product_id = input("Nhập mã sản phẩm cần sửa: ").upper()
    for item in products:
        if item["product_id"].upper() == product_id:

            item["product_name"] = input("Nhập tên mới: "
)

            while True:
                try:
                    price = float(
                        input("Nhập giá mới: ")
                    )
                    if price <= 0:
                        print("Giá phải lớn hơn 0")
                        continue
                    item["price"] = price
                    break
                except ValueError:
                    print("Giá phải là số")

            while True:
                try:
                    quantity = int(
                        input("Nhập số lượng mới: ")
                    )
                    if quantity <= 0:
                        print("Số lượng phải lớn hơn 0")
                        continue
                    item["quantity"] = quantity
                    break
                except ValueError:
                    print("Số lượng phải là số.")

            print("Cập nhật thành công")
            return

    print("Không tìm thấy sản phẩm")
                
    
    
while True:
    print("""
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm
3. Cập nhật sản phẩm
4. Thoát
====================================
""")

    choice = int(input("Nhập lựa chọn: "))

    match choice:
        case 1:
            display_products(product_db)
        case 2:
            add_product(product_db)
        case 3:
            update_product(product_db)
        case 4:
            print("Kết thúc chương trình.")
            break
        case _:
            print("Vui lòng nhập lại")