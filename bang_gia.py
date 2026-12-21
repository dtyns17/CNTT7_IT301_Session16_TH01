"""Bảng giá rau củ trong ngày của Bách Hóa Xanh."""


def make_items():
    """Có sẵn. Dữ liệu mẫu theo thứ tự nhập hàng."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000],
            ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Kiểm tra và chuyển giá thành số nguyên hợp lệ."""
    message = "Giá phải là số nguyên từ 1000 đến 500000"
    try:
        price = int(str(text).strip())
    except (TypeError, ValueError):
        raise ValueError(message)

    if price < 1000 or price > 500000:
        raise ValueError(message)
    return price


def find_index(items, name):
    """Tìm vị trí theo tên, không phân biệt hoa thường và bỏ khoảng trắng."""
    target = str(name).strip().casefold()
    for index, item in enumerate(items):
        if item[0].strip().casefold() == target:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng hợp lệ vào cuối danh sách."""
    clean_name = str(name).strip()
    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")

    if find_index(items, clean_name) != -1:
        raise ValueError("Mặt hàng đã có: " + clean_name)

    price = check_price(price_text)
    items.append([clean_name, price])
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng; trả về tên, giá cũ và giá mới."""
    clean_name = str(name).strip()
    index = find_index(items, clean_name)
    if index == -1:
        raise ValueError("Không có mặt hàng " + clean_name)

    new_price = check_price(price_text)
    old_price = items[index][1]
    items[index][1] = new_price
    return items[index][0], old_price, new_price


def sort_by_price(items):
    """Selection sort trên bản sao sâu; giá tăng dần, cùng giá theo tên."""
    result = [[item[0], item[1]] for item in items]
    n = len(result)

    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            current_key = (result[j][1], result[j][0].casefold())
            minimum_key = (result[min_index][1], result[min_index][0].casefold())
            if current_key < minimum_key:
                min_index = j

        if min_index != i:
            result[i], result[min_index] = result[min_index], result[i]

    return result


def cheapest(items, k_text):
    """Trả về k mặt hàng rẻ nhất theo thứ tự tăng dần."""
    try:
        k = int(str(k_text).strip())
    except (TypeError, ValueError):
        k = 0

    n = len(items)
    if k < 1 or k > n:
        raise ValueError("Số mặt hàng phải từ 1 đến " + str(n))

    return sort_by_price(items)[:k]
