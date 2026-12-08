
from quay_thuoc import make_shelf, receive, sell


def show_shelf(shelf):
    for i, drug in enumerate(shelf.items(), start=1):
        print(f"{i}. {drug[0]} | {drug[1]} | {drug[2]} hộp")

    print(
        f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, "
        f"đã chép {shelf.copies} lần"
    )


def add_drug(shelf):
    code = input("Mã thuốc: ")
    name = input("Tên thuốc: ")
    quantity = input("Số hộp: ")

    try:
        action, drug = receive(shelf, code, name, quantity)

        if action == "thêm":
            print(f"Đã thêm mới {drug[0]}: còn {drug[2]} hộp.")
        else:
            print(f"Đã cộng thêm {drug[0]}: còn {drug[2]} hộp.")

    except ValueError as error:
        print(f"Lỗi: {error}")


def search_drug(shelf):
    code = input("Mã thuốc cần tìm: ").strip().upper()

    index = shelf.find(code)

    if index is None:
        print(f"Không có thuốc này (so sánh {shelf.checks} mã).")
        return

    drug = shelf.get(index)

    print(
        f"Vị trí {index + 1}: {drug[1]}, còn {drug[2]} hộp "
        f"(so sánh {shelf.checks} mã)."
    )


def sell_drug(shelf):
    code = input("Mã thuốc cần bán: ")
    quantity = input("Số hộp cần bán: ")

    try:
        drug = sell(shelf, code, quantity)

        print(f"Đã bán thuốc {drug[0]}: còn {drug[2]} hộp.")

    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    shelf = make_shelf()

    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")

    while True:
        print("1. Xem quầy thuốc")
        print("2. Nhập thuốc")
        print("3. Tra cứu thuốc")
        print("4. Bán thuốc")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_shelf(shelf)

        elif choice == "2":
            add_drug(shelf)

        elif choice == "3":
            search_drug(shelf)

        elif choice == "4":
            sell_drug(shelf)

        elif choice == "5":
            print("Đã đóng quầy. Chúc sức khỏe!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )

        print("\n[menu chính]")


if __name__ == "__main__":
    main()
