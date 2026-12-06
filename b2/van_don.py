
"""
Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.
"""

SAMPLE_PARCELS = [
    ["JT8402193752", "Nguyễn Hoài An"],
    ["JT5120064380", "Trần Bảo Ngọc"],
    ["JT7301182643", "Lê Quốc Huy"]
]


def make_parcels():
    """Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Làm sạch mã bằng đệ quy."""

    # Trường hợp cơ sở
    if text == "":
        return ""

    char = text[0]

    # Bỏ dấu cách và dấu gạch ngang
    if char == " " or char == "-":
        return clean(text[1:])

    # Đổi chữ thường thành chữ hoa
    return char.upper() + clean(text[1:])


def luhn_sum(digits, double):
    """Tính tổng Luhn bằng đệ quy."""

    # Trường hợp cơ sở
    if digits == "":
        return 0

    # Lấy chữ số cuối
    number = int(digits[-1])

    # Gấp đôi nếu cần
    if double:
        number = number * 2

        if number > 9:
            number = number - 9

    # Cộng với phần còn lại
    return number + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Tính chữ số kiểm tra cho 9 chữ số đầu."""

    if len(body) != 9 or not body.isdigit():
        raise ValueError("Cần đúng 9 chữ số")

    # Chữ số cuối của body sẽ được gấp đôi
    total = luhn_sum(body, True)

    return (10 - total % 10) % 10


def normalize(text):
    """Làm sạch và kiểm tra định dạng mã vận đơn."""

    code = clean(text.strip())

    if len(code) != 12:
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    if code[:2] != "JT":
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    if not code[2:].isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    return code


def is_valid(code):
    """Kiểm tra chữ số kiểm tra của mã vận đơn."""

    digits = code[2:]

    return luhn_sum(digits, False) % 10 == 0


def invalid_codes(codes):
    """Lọc các mã sai bằng đệ quy."""

    # Trường hợp cơ sở
    if len(codes) == 0:
        return []

    code = codes[0].strip()
    invalid = []

    try:
        normalized_code = normalize(code)

        if not is_valid(normalized_code):
            invalid = [code]

    except ValueError:
        invalid = [code]

    # Ghép kết quả theo đúng thứ tự ban đầu
    return invalid + invalid_codes(codes[1:])


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách."""

    # Kiểm tra định dạng mã
    code = normalize(code_text)

    # Kiểm tra chữ số kiểm tra
    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    # Kiểm tra mã đã nhận
    for parcel in parcels:
        if parcel[0] == code:
            raise ValueError(f"Mã {code} đã được nhận")

    # Kiểm tra tên người nhận
    receiver = name.strip()

    if receiver == "":
        raise ValueError("Người nhận không được để trống")

    # Thêm đơn mới vào cuối danh sách
    parcel = [code, receiver]
    parcels.append(parcel)

    return parcel
