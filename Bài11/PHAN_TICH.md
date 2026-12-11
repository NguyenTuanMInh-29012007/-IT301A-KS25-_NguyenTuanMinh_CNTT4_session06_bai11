# Phân tích và thiết kế: dọn danh sách đơn tại chỗ

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| remove_cancelled | list[tuple[str, str]] | số đơn hủy đã xóa tại chỗ | List rỗng trả về 0; không có đơn hủy trả 0 |
| keep_last | list[tuple[str, str]], int | số đơn cũ bị bỏ để giữ k đơn cuối | k <= 0 thì xóa sạch, trả độ dài ban đầu; k >= len thì giữ nguyên trả 0 |
| cleanup_message | list[tuple[str, str]], int | Đã xóa ... đơn hủy, bỏ ... đơn cũ, còn ... đơn. | Không |

## 2. Bản cũ: vì sao bỏ sót, số tham chiếu phải dịch

- Xóa khi đang duyệt hoặc tạo list mới: làm lệch chỉ số khi duyệt, gây bỏ sót phần tử hoặc đổi id của list 
  + So sánh chuỗi thô (order[1] == "CANCELLED"): bỏ sót các biến thể như " cancelled " hoặc "Cancelled" nếu không chuẩn hóa qua is_cancelled, hoặc đồng bộ về cùng 1 dạng upper + strip
- Vì sao tham chiếu phải dịch: các biến bên ngoài trỏ tới cùng một object list; dồn phần tử hợp lệ về đầu rồi cắt đuôi giữ nguyên địa chỉ bộ nhớ đó

## 3. Cách dọn một lượt; chạy tay ví dụ

Ví dụ: [('GF1', 'DONE'), ('GF2', 'CANCELLED'), ('GF3', ' cancelled '), ('GF4', 'DONE')].

| Bước | Chỉ số đọc | Chỉ số ghi | List |
|---|---|---|---|
| Khởi tạo | 0 | 0 | [GF1, GF2, GF3, GF4] |
| Đọc GF1 (DONE) | 0 | 0 -> 1 | [GF1, GF2, GF3, GF4] |
| Đọc GF2 (CANCELLED) | 1 | 1 (bỏ qua) | [GF1, GF2, GF3, GF4] |
| Đọc GF3 ( cancelled ) | 2 | 1 (bỏ qua) | [GF1, GF2, GF3, GF4] |
| Đọc GF4 (DONE) | 3 | 1 -> 2 | [GF1, GF4, GF3, GF4] |
| Cắt đuôi orders[2:] = [] | hết | 2 | [GF1, GF4] |

## 4. keep_last có ghi đè không

- Có ghi đè tại chỗ, nhưng an toàn vì lấy lát cắt cuối keep = orders[removed:] trước, ghi đè lên orders[:k] = keep, rồi cắt phần dư del orders[k:]
  + Không làm đổi id(orders) và vẫn giữ đúng thứ tự k đơn mới nhất

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| orders (7 đơn) -> remove_cancelled | 3, còn 4 đơn (GF1, GF4, GF5, GF7) | 3, còn 4 đơn (GF1, GF4, GF5, GF7) |
| orders (4 đơn) -> keep_last(..., 3) | 1, còn 3 đơn (GF4, GF5, GF7), is là True | 1, còn 3 đơn (GF4, GF5, GF7), is là True |
| big (200000 đơn) -> cleanup_message(..., 1000) | Đã xóa 66667 đơn hủy, bỏ 132333 đơn cũ, còn 1000 đơn \| GF198500 | Đã xóa 66667 đơn hủy, bỏ 132333 đơn cũ, còn 1000 đơn \| GF198500 |

## 6. Độ phức tạp

| Cách | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Bản cũ | O(n^2)  | O(n) nếu tạo list mới |
| remove_cancelled | O(n) | O(1) |
| keep_last | O(n) | O(k) do lát cắt tạm keep = orders[removed:] |