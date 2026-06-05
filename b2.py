import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def show_labels():
    """
    Hiển thị tem nhãn sản phẩm.
    """
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = "Mã: {code} | Tên: {name} | Giá: {price} VND | Rating: {rating}*"

    for product in product_list:
        try:
            data = product.split("-")

            code = data[0]
            name = data[1]
            price = int(data[2])
            rating = data[3]

            info = {
                "code": f"{code:<10}",
                "name": f"{name:<20}",
                "price": f"{price:,}",
                "rating": rating
            }

            print(template.format_map(info))

        except IndexError:
            print(f"Bỏ qua sản phẩm {data[0]} do sai cấu trúc dữ liệu")

        except ValueError:
            print(f"Bỏ qua sản phẩm {data[0]} do dữ liệu không hợp lệ")


def product_key(product):
    """
    Tạo key để sắp xếp.
    Rating giảm dần, giá tăng dần.
    """
    try:
        data = product.split("-")

        price_text = data[2]
        rating_text = data[3]

        if not price_text.isdigit():
            return (9999, 999999999)

        price = int(price_text)
        rating = float(rating_text)

        return (-rating, price)

    except:
        return (9999, 999999999)


def sort_products():
    """
    Sắp xếp sản phẩm.
    """
    product_list.sort(key=product_key)

    print("\n--- SẮP XẾP SẢN PHẨM ---")

    for i, product in enumerate(product_list, start=1):
        print(f"{i}. {product}")


def calculate_total():
    """
    Tính tổng giá trị kho bằng reduce.
    """
    prices = []

    for product in product_list:
        try:
            data = product.split("-")

            if len(data) < 4:
                print(f"Bỏ qua sản phẩm {data[0]} do sai cấu trúc dữ liệu")
                continue

            if not data[2].isdigit():
                print(f"Bỏ qua sản phẩm {data[0]} do giá không hợp lệ")
                continue

            prices.append(int(data[2]))

        except:
            pass

    if len(prices) == 0:
        total = 0
    else:
        total = functools.reduce(lambda a, b: a + b, prices)

    return total


def show_total():
    """
    Hiển thị tổng giá trị kho.
    """
    total = calculate_total()

    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND")


def main():
    """
    Chương trình chính.
    """
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm")
        print("2. Sắp xếp sản phẩm thông minh")
        print("3. Tính tổng giá trị kho hàng")
        print("4. Đóng hệ thống")
        print("================================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            show_labels()

        elif choice == "2":
            sort_products()

        elif choice == "3":
            show_total()

        elif choice == "4":
            print("Hệ thống đã đóng.")
            break

        else:
            print("Lựa chọn không hợp lệ!")


main()