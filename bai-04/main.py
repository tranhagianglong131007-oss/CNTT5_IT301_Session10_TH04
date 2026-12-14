"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                print(f"Đang đọc: {reader.current}")
            case "2":
                raw_code = input("Mã bài: ")
                try:
                    current_code = visit(reader, raw_code)
                    print(f"Đang đọc: {current_code}")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            case "3":
                try:
                    current_code = go_back(reader)
                    print(f"Đang đọc: {current_code}")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            case "4":
                try:
                    current_code = go_forward(reader)
                    print(f"Đang đọc: {current_code}")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            case "5":
                print("1. Lịch sử quay lại")
                print("2. Lịch sử tiến tới")
                sub_choice = input("Chọn loại lịch sử (1-2): ").strip()

                match sub_choice:
                    case "1":
                        items = history(reader, "back")
                        print("Lịch sử quay lại:", ", ".join(items) if items else "(trống)")
                    case "2":
                        items = history(reader, "forward")
                        print("Lịch sử tiến tới:", ", ".join(items) if items else "(trống)")
                    case _:
                        print("Lựa chọn không hợp lệ.")
            case "6":
                print("Cảm ơn bạn đã đọc VnExpress!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()