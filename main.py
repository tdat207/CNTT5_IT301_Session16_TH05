"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        try:
            if choice == "1":
                print("1. Selection sort")
                print("2. Bubble sort")
                print("3. Insertion sort")
                sort_choice = input("Chọn thuật toán (1-3): ").strip()
                if sort_choice not in ("1", "2", "3"):
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
                    continue

                algorithm = ALGORITHMS[int(sort_choice) - 1]
                rows, count = sort_products(products, algorithm)
                for code, name, price in rows:
                    print(f"{code} | {name} | {price} nghìn")

                print(f"Số phép so sánh: {count}")
            elif choice == "2":
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                price = input("Giá (nghìn đồng): ")
                code = add_product(products, code, name, price)
                print(f"Đã thêm {code}")
            elif choice == "3":
                print("n | selection (ms) | bubble (ms) | insertion (ms)")
                for n, selection_ms, bubble_ms, insertion_ms in bench((500, 1000, 2000)):
                    print(f"{n} | {selection_ms:.2f} | {bubble_ms:.2f} | {insertion_ms:.2f}")
            elif choice == "4":
                print("Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
