# PHÂN TÍCH VÀ THIẾT KẾ - LONG CHAU COUNTER CLI

## 1. Phân tích Input / Output

### Chức năng 1: Xem quầy thuốc

Input:

- Không có.

Output:

- Danh sách thuốc theo thứ tự.
- Size: số thuốc hiện có.
- Capacity: số ô lưu trữ.
- Copies: tổng số phần tử đã chép khi mở rộng mảng.

Bẫy:

- Ô None không được hiển thị.
- Chỉ duyệt từ 0 đến size - 1.

### Chức năng 2: Nhập thuốc

Input:

- Mã thuốc: chuỗi ký tự.
- Tên thuốc: chuỗi ký tự.
- Số hộp: số nguyên dương.

Output:

- Nếu mã đã tồn tại: cộng thêm số hộp.
- Nếu mã chưa tồn tại: thêm thuốc mới vào cuối.

Bẫy:

- Mã thuốc không đúng định dạng: từ chối.
- Số hộp không phải số nguyên dương: từ chối.
- Tên thuốc trống khi thêm mới: từ chối.
- Nếu mã đã tồn tại thì không yêu cầu tên mới.

### Chức năng 3: Tra cứu thuốc

Input:

- Mã thuốc cần tìm.

Output:

- Nếu tìm thấy: vị trí, tên thuốc, số hộp và số lần so sánh.
- Nếu không tìm thấy: thông báo không có thuốc và số lần so sánh.

### Chức năng 4: Bán thuốc

Input:

- Mã thuốc.
- Số hộp muốn bán.

Output:

- Nếu mã tồn tại và số lượng hợp lệ: trừ số hộp.
- Nếu mã không tồn tại: thông báo lỗi.
- Nếu số lượng bán lớn hơn tồn kho: từ chối bán.

### Chức năng 5: Thoát

Input:

- Lựa chọn 5.

Output:

- Thông báo kết thúc chương trình.

---

## 2. Luồng chương trình

1. Khởi tạo quầy bằng make_shelf().
2. Hiển thị menu.
3. Nhận lựa chọn từ người dùng.
4. Nếu chọn 1: hiển thị danh sách thuốc.
5. Nếu chọn 2: nhập và kiểm tra thông tin thuốc.
6. Nếu chọn 3: tìm thuốc theo mã.
7. Nếu chọn 4: kiểm tra tồn kho và bán thuốc.
8. Nếu chọn 5: kết thúc chương trình.
9. Nếu lựa chọn sai: thông báo lỗi và quay lại menu.

---

## 3. Phân tích mảng động

Capacity ban đầu = 1.

Khi size == capacity:

- Tạo mảng mới có capacity gấp đôi.
- Chép toàn bộ phần tử cũ sang mảng mới.
- Cộng số phần tử được chép vào copies.
- Thay vùng lưu trữ cũ bằng vùng mới.

Bảng trạng thái:

| Lần thêm | Size | Capacity | Copies |
| -------- | ---: | -------: | -----: |
| 1        |    1 |        1 |      0 |
| 2        |    2 |        2 |      1 |
| 3        |    3 |        4 |      3 |
| 4        |    4 |        4 |      3 |
| 5        |    5 |        8 |      7 |
| 6        |    6 |        8 |      7 |
| 7        |    7 |        8 |      7 |
| 8        |    8 |        8 |      7 |
| 9        |    9 |       16 |     15 |

Tổng số lần chép khi thêm n phần tử:

1 + 2 + 4 + 8 + ... < 2n

Vì vậy tổng số lần chép là O(n).

Chi phí trung bình mỗi lần append là O(1), còn gọi là O(1) khấu hao (amortized).

---

## 4. Phân tích tìm kiếm

find() sử dụng tìm kiếm tuyến tính.

- Mã ở đầu: 1 lần so sánh.
- Mã ở cuối: size lần so sánh.
- Không tìm thấy: size lần so sánh.

Độ phức tạp:

- Trường hợp tốt nhất: O(1).
- Trường hợp xấu nhất: O(n).

---

## 5. Độ phức tạp các hàm

| Hàm    | Trường hợp          | Độ phức tạp |
| ------ | ------------------- | ----------- |
| append | Không đổi vùng      | O(1)        |
| append | Đổi vùng            | O(n)        |
| append | Trung bình khấu hao | O(1)        |
| find   | Tìm kiếm            | O(n)        |
| items  | Duyệt danh sách     | O(n)        |
