# Phân tích và thiết kế: sinh mã quà tặng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `clean_chars` | chuỗi bộ ký tự nhân viên gõ | list ký tự đã bỏ khoảng trắng, in hoa, gỡ trùng, xếp tăng dần | chuỗi rỗng hoặc toàn khoảng trắng: list rỗng; ký tự lặp chỉ còn một lần (bẫy 1) |
| `count_codes` | chuỗi + số nguyên length | số mã (số nguyên, có thể rất lớn) | length = 0: trả về 1 (bẫy 2); bộ rỗng: 0; một ký tự mà length ≥ 2: 0 (bẫy 3) |
| `generate_codes` | chuỗi + số nguyên length | list mọi mã, xếp tăng dần theo thứ tự từ điển | length = 0: `[""]`; bộ rỗng hoặc một ký tự với length ≥ 2: list rỗng |
| `codes_message` | chuỗi + số nguyên length | "Đã sinh N mã, ví dụ: m1, m2, m3" | length ≤ 0 hoặc bộ rỗng: "Cấu hình mã không hợp lệ."; N > 100000: "Có N mã, vượt giới hạn 100000 mã mỗi lần sinh."; N = 0: "Không sinh được mã nào với cấu hình này." |

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

| Hàm | Cơ sở | Phần ghép | Tiến về cơ sở | Độ sâu lớn nhất |
|---|---|---|---|---|
| `count_codes` | length = 0 trả 1; length = 1 trả n | số mã dài L-1 nhân thêm (n-1) | mỗi lời gọi giảm length đi 1 | bằng length; cấu hình lớn nhất trong bài là 12 tầng |
| `generate_codes` | length = 0 trả `[""]` | lấy các mã dài L-1, mỗi mã nối thêm từng ký tự khác ký tự cuối | mỗi lời gọi giảm length đi 1 | bằng length; vì đếm trước nên chỉ sinh khi ≤ 100000 mã, độ sâu thực tế nhỏ hơn 12 |
| `clean_chars` | (vòng lặp, không đệ quy) | | | |
| `codes_message` | (rẽ nhánh, không đệ quy) | | | |

Vì sao viết bằng vòng lặp/không đệ quy: `clean_chars` chỉ là biến đổi từng ký tự rồi đưa `set` và `sorted` làm việc gỡ trùng, xếp thứ tự — không có bài toán con cùng dạng nhỏ dần nên đệ quy chỉ thêm phí. `codes_message` chỉ kiểm tra điều kiện rồi gọi hai hàm khác, độ sâu lời gọi tối đa 1 tầng. Vòng lặp nối ký tự bên trong `generate_codes` cũng vậy: duyệt qua bộ ký tự đã biết, không phải chia bài toán.

## 3. Công thức đệ quy cho số mã; liệt kê tay độ dài 2

Gọi S(L) là số mã dài L, bộ ký tự sạch có n ký tự. Mã dài L sinh bằng cách lấy mã dài L-1 nối thêm một ký tự, nhưng không được trùng ký tự cuối, còn đúng n-1 lựa chọn: S(L) = S(L-1) × (n-1), với S(0) = 1, S(1) = n.

Kiểm tra với "AB12" (n = 4), liệt kê tay độ dài 2: ký tự đầu có 4 cách {1, 2, A, B}; mỗi cách nối được 3 ký tự còn lại:
12, 1A, 1B / 21, 2A, 2B / A1, A2, AB / B1, B2, BA — tổng 12 mã, đúng bằng S(2) = 4×3 = 12; suy ra S(1) = 4 và S(3) = 12×3 = 36 khớp `count_codes("AB12", 3)`.

## 4. Quá trình generate_codes("AB1", 2); vì sao thứ tự tăng dần

Bộ sạch là ['1', 'A', 'B']. Lời gọi nhỏ hơn `generate_codes("1AB", 1)` trả về các mã dài 1 theo thứ tự bộ ký tự: ['1', 'A', 'B']. Vòng ngoài duyệt lần lượt:

- prefix '1': ký tự cuối là '1' nên bỏ '1', nối 'A' → "1A", nối 'B' → "1B"
- prefix 'A': nối '1' → "A1", bỏ 'A', nối 'B' → "AB"
- prefix 'B': nối '1' → "B1", nối 'A' → "BA", bỏ 'B'

Kết quả ['1A', '1B', 'A1', 'AB', 'B1', 'BA']. Thứ tự tăng dần là tự nhiên theo quy nạp: mã dài 1 đã xếp tăng dần vì bộ ký tự đã xếp; khi thêm chữ số sau, các mã cùng prefix nằm liền nhau theo đúng thứ tự prefix, và trong một prefix các ký tự nối thêm được duyệt theo thứ tự bộ ký tự. Vì ký tự ở vị trí đầu luôn quyết định thứ tự từ điển trước vị trí sau, danh sách cuối cùng không cần sắp xếp lại.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ |
|---|---|---|
| `count_codes` | O(L) bước đệ quy (cộng thêm O(L·n) cho clean_chars mỗi tầng) | O(L) call stack |
| `generate_codes` | O(S·L) với S = n·(n-1)^(L-1) mã, mỗi mã xây dựng qua L tầng — xét theo n, L là O(n^L) | O(S·L) chứa cả list kết quả |

Vì sao đếm trước khi sinh: cấu hình "0123456789" độ dài 12 có 313.810.596.090 mã. Sinh rồi mới đếm sẽ cố chứa hơn 300 tỷ chuỗi trong bộ nhớ và treo máy, còn `count_codes` chỉ nhân L-1=11 lần theo công thức, chạy dưới một mili giây và biết ngay phải từ chối. Đây chính là bẫy 4.

## Nghiên cứu mở rộng

itertools.product: trả về tích Đề các của bộ ký tự lặp `repeat=length` lần, tức mọi bộ (tuple) ordered dài L lấy từ bộ, theo thứ tự từ điển với phần tử cuối "quay" nhanh nhất (với "AB", repeat 2: AA, AB, BA, BB). Nó là lazy iterator: mỗi lần lặp chỉ đưa ra từng bộ một thay vì dựng cả list, nên xét được không gian hàng tỷ bộ mà bộ nhớ không tăng theo, và có thể break giữa chừng. Với bài này product sinh cả các bộ trùng ký tự cạnh nhau nên phải lọc lại bằng `all(a != b for a, b in zip(code, code[1:]))`.

| Độ dài | Số mã | Giống nhau? | generate_codes (giây) | product + lọc (giây) | Số bộ product xét |
|---|---|---|---|---|---|
| 3 | 810 | có | 0,00005 | 0,00040 | 1000 |
| 4 | 7290 | có | 0,00035 | 0,00468 | 10000 |
| 5 | 65610 | có | 0,00366 | 0,04562 | 100000 |

Phiên bản Python và máy đo: Python 3.14.10, laptop i5-13420H; số đo từ `nghien_cuu.py` (timeit, 3 lượt, lấy nhỏ nhất). Hai cách cho kết quả giống nhau từng phần tử vì cùng thứ tự duyệt.

Cách chọn cho hệ thống và lý do: tôi dùng `generate_codes`. Product phải xét n^L bộ trong khi chỉ n·(n-1)^(L-1) bộ hợp lệ — càng dài càng lãng phí (độ dài 5: 100000 bộ xét để lấy 65610, chậm gấp ~12 lần), và kiểu "sinh hết rồi lọc" đi ngược luật đếm trước khi sinh của bài (cấu hình lớn sẽ sinh hàng tỷ bộ trước khi biết là vượt giới hạn). `generate_codes` chỉ tạo mã hợp lệ ngay từ đầu nên không bao giờ xét bộ vô ích.

Nguồn đã đọc:

1. Python Documentation — itertools.product — https://docs.python.org/3/library/itertools.html#itertools-product (thứ tự phát sinh, lazy iterator)
2. Python Glossary — generator/iterator — https://docs.python.org/3/glossary.html#term-generator-iterator-function (vì sao trả từng phần tử thay vì cả list)
