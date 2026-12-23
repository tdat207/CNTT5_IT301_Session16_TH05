"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    clean_code = code.strip().upper()
    digits = clean_code[3:]
    if len(clean_code) != 6 or not clean_code.startswith("DMX") or not digits.isascii() or not digits.isdigit():
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    for product in products:
        if product[0] == clean_code:
            raise ValueError(f"Mã đã có: {clean_code}")

    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")

    clean_price = price_text.strip()
    error = "Giá phải là số nguyên từ 10 đến 100000"
    if not clean_price.isascii() or not clean_price.isdigit():
        raise ValueError(error)

    try:
        price = int(clean_price)
    except ValueError:
        raise ValueError(error) from None

    if not 10 <= price <= 100000:
        raise ValueError(error)

    products.append([clean_code, clean_name, price])

    return clean_code


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    entries = []
    for product in products:
        key = (product[2], product[0])
        entries.append((key, product[:]))

    count = 0
    size = len(entries)

    if algorithm == "selection":
        for index in range(size - 1):
            min_index = index
            for current in range(index + 1, size):
                count += 1
                if entries[current][0] < entries[min_index][0]:
                    min_index = current

            if min_index != index:
                entries[index], entries[min_index] = entries[min_index], entries[index]
    elif algorithm == "bubble":
        for end in range(size - 1, 0, -1):
            swapped = False
            for index in range(end):
                count += 1
                if entries[index][0] > entries[index + 1][0]:
                    entries[index], entries[index + 1] = entries[index + 1], entries[index]
                    swapped = True

            if not swapped:
                break
    else:
        for index in range(1, size):
            current = entries[index]
            previous = index - 1
            while previous >= 0:
                # Tính cả phép so sánh khiến lượt chèn dừng.
                count += 1
                if entries[previous][0] <= current[0]:
                    break

                entries[previous + 1] = entries[previous]
                previous -= 1

            entries[previous + 1] = current

    result = []
    for key, product in entries:
        result.append(product)

    return result, count


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    result = []
    rng = random.Random(5)
    for size in sizes:
        products = []
        for index in range(size):
            code = f"DMX{index:04d}"
            price = rng.randint(10, 100000)
            products.append([code, "Sản phẩm mẫu", price])

        times = []
        for algorithm in ALGORITHMS:
            seconds = timeit.timeit(
                "sort_products(products, algorithm)",
                globals={"sort_products": sort_products, "products": products, "algorithm": algorithm},
                number=1,
            )
            times.append(seconds * 1000)

        result.append((size, times[0], times[1], times[2]))

    return result
