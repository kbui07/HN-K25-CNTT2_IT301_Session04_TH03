
# PHÂN TÍCH VÀ THIẾT KẾ: MÃ VẬN ĐƠN J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Kiểm tra mã | Chuỗi mã vận đơn | Mã JT... hợp lệ hoặc sai chữ số kiểm tra | Mã vận đơn phải gồm JT và 10 chữ số |
| Tính chữ số kiểm tra | 9 chữ số đầu | In mã đầy đủ gồm JT và 10 chữ số | Lỗi: Cần đúng 9 chữ số |
| Nhận đơn | Mã vận đơn, người nhận | Thêm đơn và thông báo số đơn hiện tại | Mã sai dạng, sai chữ số kiểm tra, mã đã nhận hoặc thiếu người nhận |
| Kiểm tra lô mã | Danh sách mã cách nhau bằng dấu phẩy | In số mã hợp lệ trên tổng số mã | In danh sách mã sai nếu có |
| Xem đơn đã nhận | Không có | In danh sách mã và người nhận | Thông báo khi chưa có đơn |
| Thoát | Lựa chọn 5 | Đóng chương trình | Không có |

### Các trường hợp đặc biệt

- Mã có chữ thường, dấu cách và dấu gạch ngang: Làm sạch trước khi kiểm tra.
- Mã thiếu hoặc thừa ký tự: Báo lỗi định dạng.
- Mã có ký tự không phải chữ số ở phần số: Báo lỗi định dạng.
- Mã đúng định dạng nhưng sai chữ số kiểm tra: Báo lỗi chữ số kiểm tra.
- Danh sách mã rỗng: Kết quả 0/0 mã.
- Danh sách không có mã sai: Không in dòng Mã sai.
- Nhận mã đã tồn tại: Báo mã đã được nhận.
- Người nhận để trống: Báo lỗi người nhận.
- Menu phụ sai: In Lựa chọn không hợp lệ.
- Menu chính sai: In Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

## 2. Luồng chương trình

1. Khởi tạo danh sách đơn đã nhận bằng make_parcels().
2. Hiển thị menu chính.
3. Nhập lựa chọn từ bàn phím.
4. Xử lý theo chức năng:
   - Chức năng 1: Hiển thị menu phụ để kiểm tra mã hoặc tính chữ số kiểm tra.
   - Chức năng 2: Nhập mã và người nhận, kiểm tra dữ liệu rồi nhận đơn.
   - Chức năng 3: Nhập danh sách mã, lọc mã sai và đếm số mã hợp lệ.
   - Chức năng 4: Hiển thị danh sách đơn đã nhận.
   - Chức năng 5: In lời chào và kết thúc chương trình.
5. Nếu dữ liệu không hợp lệ, thông báo lỗi và tiếp tục chương trình.
6. Nếu lựa chọn menu không hợp lệ, hiển thị lại menu.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| clean | Chuỗi rỗng trả về chuỗi rỗng | Xử lý ký tự đầu rồi gọi lại với text[1:] | Mỗi lần bỏ một ký tự |
| luhn_sum | Chuỗi rỗng trả về 0 | Xử lý chữ số cuối rồi gọi lại với digits[:-1], đảo trạng thái double | Mỗi lần bỏ một chữ số |
| invalid_codes | Danh sách rỗng trả về [] | Kiểm tra mã đầu tiên rồi nối với kết quả xử lý phần còn lại | Mỗi lần bỏ một mã |

### Chạy tay luhn_sum("8402193752", False)

Xử lý từ phải sang trái:

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---|---|---|
| 1 | 2 | Không | 2 |
| 2 | 5 | Có | 1 |
| 3 | 7 | Không | 7 |
| 4 | 3 | Có | 6 |
| 5 | 9 | Không | 9 |
| 6 | 1 | Có | 2 |
| 7 | 2 | Không | 2 |
| 8 | 0 | Có | 0 |
| 9 | 4 | Không | 4 |
| 10 | 8 | Có | 7 |

Giải thích:
- Chữ số 5 nhân 2 bằng 10, trừ 9 còn 1.
- Chữ số 3 nhân 2 bằng 6.
- Chữ số 1 nhân 2 bằng 2.
- Chữ số 8 nhân 2 bằng 16, trừ 9 còn 7.

Tổng Luhn:

2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 = 40.

Vì 40 chia hết cho 10 nên mã JT8402193752 hợp lệ.

## 4. Chi phí chép chuỗi khi cắt text[1:]

Khi gọi text[1:], Python tạo một chuỗi mới chứa các ký tự còn lại.

Với chuỗi có n ký tự, số ký tự phải chép qua các lần gọi là:

(n - 1) + (n - 2) + ... + 2 + 1 + 0

Tổng số ký tự:

n * (n - 1) / 2

Độ phức tạp thời gian:

O(n²)

Độ phức tạp bộ nhớ do các chuỗi con được tạo ra cũng có thể đạt O(n²) nếu tính tổng lượng ký tự được cấp phát trong quá trình đệ quy.

Kết luận: Đệ quy giúp thực hành cách xử lý chuỗi nhưng không tối ưu khi chuỗi có độ dài lớn.
