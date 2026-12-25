# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output


| Chức năng        | Dữ liệu nhập (kiểu)                                | Kết quả khi hợp lệ                           | Thông báo trong các bẫy                                          |
| ------------------ | ------------------------------------------------------ | ------------------------------------------------ | -------------------------------------------------------------------- |
| `make_show()`    | Không có                                             | Trả về dict mã vé → ghế                    | Không có                                                           |
| `scan()`         | `tickets`(dict),`scanned`(set),`code_text<`(str) | Trả về ghế, thêm mã vé vào`scanned<`    | Vé không thuộc suất chiếu; vé đã quét                       |
| `refund()`       | `tickets`(dict),`scanned`(set),`code_text<`(str) | Trả về ghế, xóa vé khỏi`tickets<`        | Vé không thuộc suất chiếu; vé đã quét, không hoàn được |
| `arrived_line()` | `tickets`(dict),`scanned`(set)                     | Trả về chuỗi`Đã vào k/n khách`          | Không có                                                           |
| `not_arrived()`  | `tickets`(dict),`scanned`(set)                     | Trả về danh sách mã vé và ghế chưa quét | Không có                                                           |

## 2. Luồng chương trình

1. Khởi tạo tickets bằng make_show() và scanned là set rỗng.
2. Hiển thị menu và nhận lựa chọn từ người dùng.
3. Nếu chọn:
   - 1 – Quét vé: Kiểm tra mã vé, nếu hợp lệ thì thêm vào scanned và trả về ghế.
   - 2 – Hoàn vé: Kiểm tra mã vé, nếu chưa quét thì xóa khỏi tickets.
   - 3 – Thống kê: Hiển thị số khách đã vào hoặc danh sách vé chưa vào.
   - 4 – Thoát: In số khách đã vào và kết thúc chương trình.
4. Nếu lựa chọn không hợp lệ, thông báo lỗi và quay lại menu.

## 3. Sau từng thao tác

| Thao tác            | `<span>scanned</span>` | Số vé của suất | Kết quả                                 |
| -------------------- | ------------------------ | ------------------ | ----------------------------------------- |
| Ban đầu            | {}                       | 8                  | Có 8 vé                                 |
| Quét`LT1001`      | `{"LT1001"}`           | 8                  | Khách ngồi ghế F07                     |
| Quét`LT1002`      | `{"LT1001", "LT1002"}` | 8                  | Khách ngồi ghế F08                     |
| Quét lại`LT1001` | Không đổi             | 8                  | Báo vé đã quét                       |
| Hoàn`LT1003`      | Không đổi             | 7                  | Hoàn vé ghế G01 thành công           |
| Hoàn`LT1001`      | Không đổi             | 7                  | Báo vé đã quét, không hoàn được |

## 4. Dict, set và Big-O



- Dict (tickets): Lưu mã vé và ghế tương ứng. Tra cứu, thêm hoặc xóa vé trung bình \(O(1)\).
- Set (scanned): Lưu các mã vé đã quét. Kiểm tra và thêm mã vé trung bình \(O(1)\).
- Python dict giữ nguyên thứ tự thêm phần tử, giúp not_arrived() trả về vé theo thứ tự bán.
- 

| Hàm               | Độ phức tạp thời gian      |
| ------------------ | ------------------------------- |
| `make_show()`    | \(O(1)\)– số vé cố định   |
| `scan()`         | \(O(1)\)trung bình             |
| `refund()`       | \(O(1)\)trung bình             |
| `arrived_line()` | \(O(1)\)                        |
|  `not_arrived()` | \(O(n)\)– duyệt toàn bộ vé |
