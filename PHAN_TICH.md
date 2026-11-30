# PHÂN TÍCH

## 1. Điều kiện vòng lặp

Với danh sách 4 đơn, điều kiện `i < len(orders) - 1` tương đương `i < 3`. Biến `i` chạy các giá trị 0, 1, 2. Đơn ở vị trí 3 là DH1004 không bao giờ được xét.

## 2. Lỗi vòng lặp vô hạn

Khi tìm DH0903 trong danh sách tuần trước, ban đầu `i = 0`, `checked = 0`.

| Lượt | i | checked | Đơn đang xét |
|---|---:|---:|---|
| 1 | 0 | 1 | DH0901 |
| 2 | 1 | 1 | DH0902 |
| 3 trở đi | 1 | 1 | DH0902 |

Tại vị trí 1, đơn DH0902 có trạng thái Đã hủy. Lệnh `continue` chuyển sang lượt lặp tiếp theo và bỏ qua lệnh `i += 1`. Vì vậy `i` luôn bằng 1, điều kiện vòng lặp luôn đúng và chương trình không dừng.

## 3. Cách sửa vòng lặp

Lệnh `continue` làm bỏ qua lệnh `i += 1`. Có thể viết lại phần thân vòng lặp như sau:

```python
checked += 1

if orders[i]["status"] != "Đã hủy" and orders[i]["code"] == code:
    return i, checked

i += 1
```

Như vậy, mỗi đơn đều được tính vào `checked`, đơn đã hủy không được trả về và `i` luôn tăng nếu chưa tìm thấy kết quả.

## 4. Đếm đơn đã hủy

Trong mã hiện tại, đơn đã hủy không được cộng vào `checked` vì lệnh `continue` chạy trước `checked += 1`. Điều này sai quy ước. Mỗi đơn được đọc đều phải tính là 1, kể cả đơn đã hủy.

## 5. Tra đơn đã hủy

Tra DH0902 phải trả về `(None, 3)`. Đơn này đã hủy nên được coi như không tồn tại. Không được trả về vị trí 1.

## 6. Số đơn đã xét

- Tốt nhất: 1 đơn, khi mã cần tìm nằm ở vị trí đầu tiên và không bị hủy.
- Xấu nhất: n đơn, khi mã nằm ở cuối danh sách, không tồn tại hoặc là đơn đã hủy.
- Trường hợp xấu nhất xảy ra khi phải duyệt hết danh sách mới kết luận được kết quả.

## 7. Ba bộ dữ liệu kiểm thử

Bộ 1 - Mã có trong danh sách:

```python
orders = [
    {"code": "DH01", "status": "Đang giao"},
    {"code": "DH02", "status": "Đã giao"}
]
find_order(orders, "DH02")
```

Kết quả mong đợi: `(1, 2)`.

Bộ 2 - Mã không có trong danh sách:

```python
orders = [
    {"code": "DH01", "status": "Đang giao"},
    {"code": "DH02", "status": "Đã giao"}
]
find_order(orders, "DH99")
```

Kết quả mong đợi: `(None, 2)`.

Bộ 3 - Danh sách rỗng:

```python
find_order([], "DH01")
```

Kết quả mong đợi: `(None, 0)`.
