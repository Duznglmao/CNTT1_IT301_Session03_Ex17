"""Sinh mã quà tặng cho chiến dịch khuyến mãi của ví MoMo."""


LIMIT = 100000


def clean_chars(chars):
    """List ký tự dùng để sinh mã: bỏ khoảng trắng, đổi sang chữ in hoa, mỗi ký tự một lần, xếp tăng dần."""
    return sorted(set(chars.upper().replace(" ", "")))


def count_codes(chars, length):
    """Số mã dài length ký tự lấy từ chars (đã làm sạch), hai ký tự đứng cạnh nhau không trùng nhau."""
    n = len(clean_chars(chars))
    if length == 0:
        return 1
    if length == 1:
        return n
    return count_codes(chars, length - 1) * (n - 1)


def generate_codes(chars, length):
    """List mọi mã dài length ký tự theo quy tắc của count_codes, xếp tăng dần theo thứ tự từ điển."""
    pool = clean_chars(chars)
    if length == 0:
        return [""]
    codes = []
    for shorter in generate_codes("".join(pool), length - 1):
        last = shorter[-1] if shorter else ""
        for c in pool:
            if c != last:
                codes.append(shorter + c)
    return codes


def codes_message(chars, length):
    """Thông báo cho bộ phận khuyến mãi."""
    if length <= 0 or not clean_chars(chars):
        return "Cấu hình mã không hợp lệ."
    total = count_codes(chars, length)
    if total > LIMIT:
        return f"Có {total} mã, vượt giới hạn {LIMIT} mã mỗi lần sinh."
    if total == 0:
        return "Không sinh được mã nào với cấu hình này."
    codes = generate_codes(chars, length)
    return f"Đã sinh {total} mã, ví dụ: {codes[0]}, {codes[1]}, {codes[2]}"


if __name__ == "__main__":
    print(codes_message("AB12", 3))
    print(generate_codes("AB12", 2))
    print(codes_message(" b a 1 a ", 2))
    print(codes_message("7", 3))
    print(codes_message("0123456789", 12))
    print(codes_message("", 4))
    print("Số mã dài 8 từ chữ A-Z và số 0-9:", count_codes("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", 8))
