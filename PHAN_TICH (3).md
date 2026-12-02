# Phân tích lỗi: điểm thưởng chuỗi ngày điểm danh

## 1. Ba câu hỏi kiểm tra cho streak_points (mã hiện tại)

| Câu hỏi | Trả lời | Đúng / Sai | Dòng lệnh |
|---|---|---|---|
| 1. Cơ sở trả đúng chưa? | Khi n == 1 trả về 0 là sai (lẽ ra 100), và thiếu trường hợp cơ sở n == 0 trả về 0 | Sai | if n == 1: return 0 |
| 2. Phần ghép đúng chưa? | Cộng thêm n thay vì điểm của ngày thứ n là 100 * n | Sai | return streak_points(n - 1) + n |
| 3. Có tiến về cơ sở không? | Với n > 1 có giảm dần, nhưng thiếu điều kiện dừng cho n == 0 và n < 0 nên gọi với n <= 0 sẽ lặp vô hạn (RecursionError) | Sai | streak_points(n - 1) |

## 2. Chạy tay streak_points(3)

| Lời gọi | Gọi tiếp | Giá trị trả về |
|---|---|---|
| streak_points(3) | streak_points(2) | 600 (300 + 300) |
| streak_points(2) | streak_points(1) | 300 (100 + 200) |
| streak_points(1) | streak_points(0) | 100 (0 + 100) |
| streak_points(0) | Không gọi tiếp (trường hợp cơ sở) | 0 |

## 3. streak_points(0) và cách sửa trường hợp cơ sở
- Khi n = 0 (chưa điểm danh), tổng điểm thưởng là 0.
- Sửa điều kiện cơ sở thành if n == 0: return 0 (và thêm if n < 0: raise ValueError(...)), bỏ if n == 1: return 0 để n = 1 tính đúng qua streak_points(0) + 100 * 1 = 100.

## 4. Phần ghép đúng
- Ngày thứ n được cộng 100 * n điểm, nên công thức ghép là streak_points(n - 1) + 100 * n.

## 5. Ba câu hỏi kiểm tra cho count_digits
- Cơ sở: Mã gốc trả về 0 khi n < 10 là sai; số có 1 chữ số (1 đến 9) phải trả về 1.
- Phần ghép: 1 + count_digits(n // 10) là đúng vì chia nguyên cho 10 bỏ 1 chữ số cuối và cộng thêm 1.
- Tiến về cơ sở: n // 10 giảm dần về < 10 sau hữu hạn bước với số nguyên dương n.

## 6. Số lần gọi đệ quy và Big-O
- streak_points(n): Có n + 1 lời gọi đệ quy (từ n về 0), độ phức tạp thời gian O(n), không gian ngăn xếp O(n).
- count_digits(n): Có floor(log10(n)) + 1 lời gọi đệ quy, độ phức tạp thời gian O(log n), không gian ngăn xếp O(log n).

## 7. Bộ dữ liệu thử

| Hàm | Đầu vào | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|---|
| streak_points | 0 | 0 | 0 |
| streak_points | 1 | 100 | 100 |
| streak_points | 3 | 600 | 600 |
| streak_points | 30 | 46500 | 46500 |
| count_digits | 7 | 1 | 1 |
| count_digits | 45000 | 5 | 5 |
| count_digits | 1250000 | 7 | 7 |
