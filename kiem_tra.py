from tra_cuu import find_order


def check(name, actual, expected):
    if actual == expected:
        print(name + ": ĐẠT")
        return True

    print(name + ": KHÔNG ĐẠT")
    print("Mong đợi:", expected)
    print("Thực tế:", actual)
    return False


today = [
    {"code": "DH1001", "status": "Đang giao"},
    {"code": "DH1002", "status": "Đã giao"},
    {"code": "DH1003", "status": "Chờ lấy hàng"},
    {"code": "DH1004", "status": "Đang giao"},
]

week = [
    {"code": "DH0901", "status": "Đã giao"},
    {"code": "DH0902", "status": "Đã hủy"},
    {"code": "DH0903", "status": "Đang giao"},
]

results = [
    check("1. Tìm đơn ở giữa", find_order(today, "DH1002"), (1, 2)),
    check("2. Tìm đơn cuối", find_order(today, "DH1004"), (3, 4)),
    check("3. Không tìm thấy", find_order(today, "DH9999"), (None, 4)),
    check("4. Danh sách rỗng", find_order([], "DH1001"), (None, 0)),
    check("5. Đơn đã hủy", find_order(week, "DH0902"), (None, 3)),
]

print("Kết quả:", sum(results), "/ 5 mục đạt")
