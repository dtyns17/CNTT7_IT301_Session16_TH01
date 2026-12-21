# PHÂN TÍCH – BÁCH HÓA XANH PRICE BOARD CLI

## 1. Mục tiêu và cấu trúc dữ liệu

Chương trình quản lý bảng giá rau củ. Mỗi mặt hàng được biểu diễn bằng một list gồm hai phần tử:

`[tên_mặt_hàng, giá_đồng_kg]`

Danh sách `items` giữ nguyên thứ tự nhập hàng. Khi hiển thị bảng giá, chương trình tạo một bản sao độc lập rồi sắp xếp bản sao đó.

Quy tắc so sánh:
1. Giá tăng dần.
2. Nếu giá bằng nhau, tên tăng dần theo thứ tự từ điển, không phân biệt hoa thường (`casefold()`).

Tên được bỏ khoảng trắng hai đầu trước khi thêm hoặc tìm kiếm. Tên trùng được xác định bằng `casefold()`.

## 2. Phân tích Input/Output từng chức năng

### Chức năng 1 – Xem bảng giá
- Input: lựa chọn menu `1`, không cần dữ liệu khác.
- Xử lý: gọi `sort_by_price(items)` để tạo bản sao và Selection sort bản sao.
- Output: danh sách mặt hàng theo giá tăng dần; cùng giá thì theo tên.
- Bẫy: xem nhiều lần không làm thay đổi thứ tự nhập hàng; các mặt hàng cùng giá luôn có thứ tự tên.

### Chức năng 2 – Thêm mặt hàng
- Input: tên và giá dạng chuỗi.
- Thành công: tên không rỗng, chưa tồn tại, giá là số nguyên trong đoạn 1.000–500.000.
- Output thành công: `Đã thêm <tên>`.
- Bẫy tên rỗng: `Lỗi: Tên mặt hàng không được để trống`.
- Bẫy trùng tên, không phân biệt hoa thường: `Lỗi: Mặt hàng đã có: <tên đã nhập sau khi bỏ khoảng trắng>`.
- Bẫy giá sai: `Lỗi: Giá phải là số nguyên từ 1000 đến 500000`.
- Nếu có lỗi, danh sách không bị thêm hoặc thay đổi.

### Chức năng 3 – Đổi giá
- Input: tên mặt hàng và giá mới.
- Thành công: tìm thấy mặt hàng và giá mới hợp lệ.
- Output: `Đã đổi giá <tên lưu trong bảng>: <giá cũ> -> <giá mới>`.
- Không tìm thấy: `Lỗi: Không có mặt hàng <tên đã nhập sau khi bỏ khoảng trắng>`.
- Giá sai: dùng thông báo giá không hợp lệ như chức năng 2.
- Nếu lỗi, giá cũ được giữ nguyên.

### Chức năng 4 – Xem k món rẻ nhất
- Input: `k` dạng chuỗi.
- Điều kiện: k là số nguyên từ 1 đến số mặt hàng hiện tại.
- Output: k mặt hàng đầu tiên của bản sao đã sắp xếp.
- Bẫy k không hợp lệ: `Lỗi: Số mặt hàng phải từ 1 đến <n>`.
- Không thay đổi danh sách gốc.

### Chức năng 5 – Thoát
- Input: lựa chọn `5`.
- Output: `Đang có <n> mặt hàng. Tạm biệt!` rồi kết thúc vòng lặp.

### Lựa chọn menu không hợp lệ
Nếu nhập khác `1`, `2`, `3`, `4`, `5`, in:
`Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`
Sau đó tiếp tục hiển thị menu.

## 3. Luồng chương trình (mã giả)

```text
BẮT ĐẦU
    items = make_items()
    LẶP:
        hiển thị menu
        nhập choice

        NẾU choice = 1:
            rows = sort_by_price(items)
            hiển thị rows
        NẾU choice = 2:
            nhập name, price
            thử add_item
            nếu lỗi ValueError thì in "Lỗi: ..."
        NẾU choice = 3:
            nhập name, price mới
            thử update_price
            nếu lỗi ValueError thì in "Lỗi: ..."
        NẾU choice = 4:
            nhập k
            thử cheapest và hiển thị kết quả
            nếu lỗi ValueError thì in "Lỗi: ..."
        NẾU choice = 5:
            in số mặt hàng
            THOÁT vòng lặp
        TRƯỜNG HỢP KHÁC:
            in thông báo lựa chọn không hợp lệ
KẾT THÚC
```

## 4. Selection sort trên bản chép

### Các bước giải thuật
- B1: Tạo `result` bằng cách chép từng cặp `[tên, giá]` trong `items`.
- B2: Với vị trí `i` từ 0 đến n-2, đặt `min_index = i`.
- B3: Duyệt các vị trí `j` từ i+1 đến n-1.
- B4: So sánh khóa `(giá, tên.casefold())` của phần tử j với phần tử nhỏ nhất hiện tại.
- B5: Nếu khóa tại j nhỏ hơn, cập nhật `min_index = j`.
- B6: Kết thúc lượt tìm, đổi chỗ `result[i]` và `result[min_index]` nếu cần.
- B7: Lặp đến hết danh sách và trả về `result`.

### Chạy tay với 5 mặt hàng mẫu

Danh sách ban đầu theo thứ tự nhập:

`[Cải ngọt 18000, Cà chua 25000, Hành lá 8000, Khoai tây 32000, Cà rốt 22000]`

| Lượt | Phần tử nhỏ nhất trong đoạn chưa xếp | Danh sách sau lượt |
|---|---|---|
| Ban đầu | – | Cải ngọt 18k, Cà chua 25k, Hành lá 8k, Khoai tây 32k, Cà rốt 22k |
| B1 | Hành lá – 8k | Hành lá 8k, Cà chua 25k, Cải ngọt 18k, Khoai tây 32k, Cà rốt 22k |
| B2 | Cải ngọt – 18k | Hành lá 8k, Cải ngọt 18k, Cà chua 25k, Khoai tây 32k, Cà rốt 22k |
| B3 | Cà rốt – 22k | Hành lá 8k, Cải ngọt 18k, Cà rốt 22k, Khoai tây 32k, Cà chua 25k |
| B4 | Cà chua – 25k | Hành lá 8k, Cải ngọt 18k, Cà rốt 22k, Cà chua 25k, Khoai tây 32k |

Kết quả cuối: Hành lá, Cải ngọt, Cà rốt, Cà chua, Khoai tây.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu sort_by_price]) --> B[Tạo bản sao từng cặp]
    B --> C[Đặt i = 0]
    C --> D{i < n - 1?}
    D -- Không --> K[Trả về bản sao đã xếp]
    K --> L([Kết thúc])
    D -- Có --> E[Đặt min_index = i, j = i + 1]
    E --> F{j < n?}
    F -- Có --> G{Khóa j nhỏ hơn khóa min?}
    G -- Có --> H[Cập nhật min_index = j]
    G -- Không --> I[Tăng j]
    H --> I
    I --> F
    F -- Không --> J[Đổi chỗ i và min_index nếu cần]
    J --> M[Tăng i]
    M --> D
```

## 5. Số phép so sánh và độ phức tạp

Với n phần tử, Selection sort thực hiện:

`(n-1) + (n-2) + ... + 1 = n(n-1)/2`

Do đó:
- Thời gian: O(n²) trong trường hợp tốt, trung bình và xấu.
- Bộ nhớ phụ: O(n) để lưu bản sao.
- Số lần đổi chỗ tối đa: n-1.

Selection sort vẫn phải tìm phần tử nhỏ nhất trong toàn bộ đoạn chưa xếp ở mỗi lượt. Vì vậy, dù dữ liệu ban đầu đã gần hoặc hoàn toàn đúng thứ tự, số phép so sánh vẫn là n(n-1)/2.

Với 2.000 mặt hàng, số phép so sánh là:
`2000 × 1999 / 2 = 1.999.000`.

## 6. Vì sao phải chép từng cặp [tên, giá]?

Nếu chỉ viết `result = items`, hai biến cùng tham chiếu đến một list. Khi đổi chỗ phần tử trong `result`, `items` cũng thay đổi.

Nếu chỉ chép list ngoài bằng `result = items.copy()`, các cặp con vẫn là những list dùng chung. Khi đổi giá qua một cặp trong bản sao, dữ liệu gốc cũng bị đổi.

Vì vậy dùng:
`result = [[item[0], item[1]] for item in items]`

Cách này tạo list ngoài mới và từng cặp con mới. Việc sắp xếp hoặc chỉnh sửa một cặp trong bản sao không ảnh hưởng dữ liệu gốc.

## 7. Tổ chức module

- `bang_gia.py`: chứa dữ liệu mẫu và các hàm nghiệp vụ; không gọi `input()` hoặc `print()`.
- `main.py`: hiển thị menu, nhận dữ liệu, gọi hàm nghiệp vụ và in thông báo.
- `kiem_tra.py`: bộ kiểm tra do giảng viên cung cấp, không chỉnh sửa.
- `PHAN_TICH.md`: tài liệu phân tích và thiết kế.
