
"""Chương trình menu dòng lệnh quét vé Lotte Cinema."""

from quet_ve import (
    make_show,
    scan,
    refund,
    arrived_line,
    not_arrived
)


def show_menu():
    """In menu chính."""
    print()
    print("===== LOTTE CINEMA - SOÁT VÉ =====")
    print("1. Quét vé")
    print("2. Hoàn vé")
    print("3. Thống kê suất chiếu")
    print("4. Thoát")


def main():
    """Vòng lặp menu chính."""

    tickets = make_show()
    scanned = set()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-4): ").strip()

        # Chức năng 1: Quét vé
        if choice == "1":
            code = input("Mã vé: ")

            try:
                seat = scan(tickets, scanned, code)
                print(f"Mời vào, ghế {seat}.")

            except ValueError as e:
                print(f"Lỗi: {e}")

        # Chức năng 2: Hoàn vé
        elif choice == "2":
            code = input("Mã vé: ")

            try:
                seat = refund(tickets, scanned, code)
                print(f"Hoàn vé thành công, ghế {seat} đã được mở bán lại.")

            except ValueError as e:
                print(f"Lỗi: {e}")

        # Chức năng 3: Thống kê
        elif choice == "3":
            print("1. Số khách đã vào")
            print("2. Vé chưa vào")

            sub_choice = input("Chọn: ").strip()

            if sub_choice == "1":
                print(arrived_line(tickets, scanned))

            elif sub_choice == "2":
                result = not_arrived(tickets, scanned)

                if result:
                    print("Vé chưa vào: " + ", ".join(result))
                else:
                    print("Vé chưa vào: không có")

            else:
                print("Lựa chọn không hợp lệ")

        # Chức năng 4: Thoát
        elif choice == "4":
            print(arrived_line(tickets, scanned))
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()
