# Phân tích và thiết kế: Ước lượng thời gian chạy báo cáo Shopee

## 1. Phân tích Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Giá trị trả về khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| `normalize(complexity)` | Chuỗi `str` biểu diễn độ phức tạp | Một trong năm dạng chuẩn: `O(1)`, `O(log n)`, `O(n)`, `O(n log n)`, `O(n^2)` | Trả về `None` nếu độ phức tạp không được hỗ trợ |
| `estimate_steps(complexity, n)` | Chuỗi `complexity`, số nguyên `n` | Số bước ước lượng tương ứng với độ phức tạp | Trả về `None` nếu không hỗ trợ hoặc n không dương |
| `growth_ratio(complexity, n1, n2)` | Chuỗi `complexity`, hai số nguyên `n1`, `n2` | Tỉ lệ số bước tại n2 chia cho số bước tại n1, làm tròn 1 chữ số thập phân | Trả về `None` nếu một trong hai lần ước lượng không hợp lệ |
| `fits_window(complexity, n, steps_per_second, seconds)` | Chuỗi, số nguyên n, tốc độ xử lý và thời gian | Trả về thông báo kịp hoặc không kịp | Trả về thông báo không hỗ trợ độ phức tạp hoặc n không dương |

Các trường hợp đặc biệt:

- Chuỗi có khoảng trắng vẫn được chuẩn hóa.
- Chữ `o` được chuyển thành `O`.
- Chữ `N` được chuyển thành `n`.
- Ký hiệu `²` được chuyển thành `^2`.
- n = 1 thì số bước tối thiểu vẫn là 1.
- n <= 0 thì không thực hiện ước lượng.

## 2. Thiết kế giải pháp

### 2.1. Các bước chuẩn hóa trong normalize()

Thực hiện lần lượt:

1. Xóa khoảng trắng ở hai đầu chuỗi.
2. Chuyển toàn bộ chuỗi về chữ thường.
3. Xóa tất cả khoảng trắng bên trong.
4. Thay ký hiệu `²` bằng `^2`.
5. Kiểm tra và chuẩn hóa các dạng biểu diễn về đúng định dạng trong danh sách SUPPORTED.

Ví dụ:

**Trường hợp 1: ` o(log N) `**

- Ban đầu: ` o(log N) `
- Xóa khoảng trắng hai đầu: `o(log N)`
- Chuyển chữ thường: `o(log n)`
- Xóa khoảng trắng bên trong: `o(logn)`
- Chuẩn hóa ký hiệu và định dạng: `O(log n)`

**Trường hợp 2: `O( n log n )`**

- Ban đầu: `O( n log n )`
- Xóa khoảng trắng hai đầu: `O( n log n )`
- Chuyển chữ thường: `o( n log n )`
- Xóa khoảng trắng bên trong: `o(nlogn)`
- Chuẩn hóa định dạng: `O(n log n)`

**Trường hợp 3: `O(n²)`**

- Ban đầu: `O(n²)`
- Xóa khoảng trắng hai đầu: `O(n²)`
- Chuyển chữ thường: `o(n²)`
- Xóa khoảng trắng bên trong: `o(n²)`
- Thay `²` bằng `^2`: `o(n^2)`
- Chuẩn hóa định dạng: `O(n^2)`

Nếu kết quả không nằm trong danh sách SUPPORTED thì trả về None.

### 2.2. Mã giả estimate_steps()

```text
Bắt đầu

Nhận complexity và n

Chuẩn hóa complexity

Nếu complexity không được hỗ trợ:
    Trả về None

Nếu n <= 0:
    Trả về None

Nếu độ phức tạp là O(1):
    Số bước = 1

Nếu độ phức tạp là O(log n):
    Số bước = halvings(n)

Nếu độ phức tạp là O(n):
    Số bước = n

Nếu độ phức tạp là O(n log n):
    Số bước = n * halvings(n)

Nếu độ phức tạp là O(n^2):
    Số bước = n * n

Nếu số bước nhỏ hơn 1:
    Số bước = 1

Trả về số bước

Kết thúc
```

Cần sử dụng lại hàm `halvings()` vì hàm này đã tính chính xác số lần chia đôi n cho đến khi còn 1. Không nên tự tính bằng log vì có thể phát sinh sai số số thực và không cần thiết cho bài toán.

### 2.3. Giải thích growth_ratio()

Với độ phức tạp O(n), số bước bằng n nên:

Growth ratio = n2 / n1.

Với độ phức tạp O(log n), số bước chỉ tăng theo số lần chia đôi dữ liệu. Khi n tăng lên nhiều lần thì số bước chỉ tăng thêm một lượng nhỏ, vì vậy tỉ lệ tăng thường gần 1.

Ví dụ:
- O(n²), từ 1.000 lên 10.000: tỉ lệ tăng 100 lần.
- O(log n), từ 1.000 lên 10.000: tỉ lệ tăng khoảng 1,4 lần.

## 3. Độ phức tạp

Gọi n là số lượng dữ liệu đầu vào.

| Hàm | Độ phức tạp thời gian | Giải thích |
|---|---|---|
| `halvings(n)` | O(log n) | Mỗi lần lặp, n được chia đôi |
| `normalize(complexity)` | O(k) | k là độ dài chuỗi đầu vào |
| `estimate_steps(complexity, n)` | O(log n) | Trường hợp lớn nhất cần gọi halvings(n) |

Công cụ ước lượng O(n²) với n = 2.000.000 vẫn chạy tức thì vì chương trình không thực hiện hai vòng lặp lồng nhau để xử lý từng cặp dữ liệu.

Thay vào đó, chương trình chỉ thực hiện phép nhân số nguyên:

2.000.000 × 2.000.000 = 4.000.000.000.000.

Python hỗ trợ số nguyên có độ chính xác tùy ý nên có thể tính kết quả rất lớn mà không bị tràn số nguyên thông thường.

## 4. Kết luận

Công cụ sử dụng năm lớp độ phức tạp để ước lượng số bước chạy của thuật toán. Việc chuẩn hóa đầu vào giúp xử lý nhiều cách viết khác nhau.

Sử dụng hàm halvings() giúp tính số bước của O(log n) chính xác. Các phép tính số nguyên giúp xử lý dữ liệu lớn mà không cần thực hiện thuật toán thực tế.