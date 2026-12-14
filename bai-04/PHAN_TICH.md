# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bài đang đọc | choice = "1" (str) | Đang đọc: <mã bài> | Không có lỗi nghiệp vụ. |
| 2. Mở bài | choice = "2", text (str - nhận chữ thường, khoảng trắng thừa) | Đang đọc: <mã bài chuẩn hóa> | Sai định dạng: Lỗi: Mã bài phải có dạng A và 3 chữ số. Trùng bài đang đọc: Lỗi: Bạn đang đọc bài <mã>. |
| 3. Quay lại | choice = "3" (str) | Đang đọc: <mã bài gần nhất trong back> | back rỗng: Lỗi: Không có bài để quay lại. |
| 4. Tiến tới | choice = "4" (str) | Đang đọc: <mã bài trên đỉnh forward> | forward rỗng: Lỗi: Không có bài để tiến tới. |
| 5. Xem lịch sử | choice = "5", lựa chọn menu phụ "1" hoặc "2" (str) | Danh sách mã bài đứng trước là bài sẽ tới trước (cách nhau dấu phẩy), hoặc (trống). | Nhập menu phụ sai: Lỗi: Lựa chọn lịch sử không hợp lệ. |
| 6. Thoát | choice = "6" (str) | Thoát chương trình. | Không có. |
| Menu chính sai | choice ngoài "1".."6" (str) | Không đổi trạng thái, lặp lại menu. | Nhập menu chính sai: Lỗi: Chức năng không hợp lệ. |

## 2. Luồng chương trình

1. Khởi tạo reader = Reader() với current = "A100", back = deque(maxlen=5), forward = [].
2. Lặp vô hạn hiển thị menu chính (1-6) và đọc chuỗi lựa chọn choice:
   - Nếu choice == "1": In ra bài đang đọc (reader.current).
   - Nếu choice == "2": Đọc mã bài text, gọi visit(reader, text) trong khối try/except ValueError. Thành công thì in "Đang đọc: <mã>"; lỗi thì in "Lỗi: <thông báo>".
   - Nếu choice == "3": Gọi go_back(reader) trong khối try/except ValueError. Thành công thì in "Đang đọc: <mã>"; lỗi thì in "Lỗi: <thông báo>".
   - Nếu choice == "4": Gọi go_forward(reader) trong khối try/except ValueError. Thành công thì in "Đang đọc: <mã>"; lỗi thì in "Lỗi: <thông báo>".
   - Nếu choice == "5": Hiển thị menu phụ (1: back, 2: forward) và đọc lựa chọn. Hợp lệ thì gọi history(reader, which) rồi in kết quả (hoặc "(trống)" nếu rỗng); sai thì in lỗi menu phụ.
   - Nếu choice == "6": Dừng vòng lặp (break) và kết thúc chương trình.
   - Các trường hợp khác: In "Lỗi: Chức năng không hợp lệ" và tiếp tục vòng lặp.

## 3. Trạng thái sau từng thao tác

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Khởi tạo Reader() | A100 | [] | [] |
| Chọn 3 (Quay lại - Lỗi) | A100 | [] | [] |
| Chọn 2, nhập a201 | A201 | ['A100'] | [] |
| Chọn 2, nhập A202 | A202 | ['A100', 'A201'] | [] |
| Chọn 2, nhập A202 (Lỗi) | A202 | ['A100', 'A201'] | [] |
| Chọn 3 (Quay lại - thử bẫy 1) | A201 | ['A100'] | ['A202'] |
| Chọn 2, nhập A203 (Bẫy 1: xóa forward) | A203 | ['A100', 'A201'] | [] |

## 4. deque(maxlen) và Big-O

Vì sao xóa phần tử đầu list mỗi lần đầy là chậm và dễ sai:
- Chậm: list lưu trữ liên tiếp trong bộ nhớ. Khi dùng pop(0) hoặc del list[0], toàn bộ các phần tử phía sau phải dịch sang trái một vị trí, tốn độ phức tạp O(N).
- Dễ sai: Phải tự viết điều kiện kiểm tra độ dài thủ công. Nếu cắt nhầm đầu cuối (dùng pop() thay vì pop(0)) hoặc sai thứ tự trước/sau khi thêm, bài vừa đọc gần nhất sẽ bị xóa nhầm.

Cơ chế của deque(maxlen=5):
- deque dùng cấu trúc danh sách liên kết đôi các khối bộ nhớ. Khi kích thước đã đạt tối đa 5 phần tử, lệnh back.append(item) sẽ tự động đẩy bỏ phần tử cũ nhất ở đầu trái và chèn phần tử mới vào đầu phải trong một bước, đảm bảo bài vừa đọc luôn được giữ lại.

Big-O của các thao tác:
- visit: O(1) vì check_code kiểm tra cố định 4 ký tự, back.append() ở cuối deque tốn thời gian hằng số và forward.clear() giải phóng danh sách nhanh.
- go_back: O(1) vì forward.append() ở cuối list và back.pop() ở cuối deque đều tốn thời gian hằng số.
- go_forward: O(1) vì back.append() ở cuối deque và forward.pop() ở đỉnh list đều tốn thời gian hằng số.
- history: O(K) với K là số phần tử hiện có (K <= 5 với back) do phải duyệt và đảo ngược bản sao danh sách mà không làm thay đổi trạng thái gốc.