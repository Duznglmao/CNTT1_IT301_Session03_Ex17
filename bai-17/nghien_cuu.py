"""Nghiên cứu mở rộng: sinh mã bằng itertools.product so với generate_codes. Chạy: python nghien_cuu.py"""
import itertools
import timeit

from sinh_ma import clean_chars, generate_codes

CHARS = "0123456789"


def product_codes(chars, length):
    pool = clean_chars(chars)
    codes = []
    for tup in itertools.product(pool, repeat=length):
        code = "".join(tup)
        if all(a != b for a, b in zip(code, code[1:])):
            codes.append(code)
    return codes


def do_ms(func, *args):
    return min(timeit.repeat(lambda: func(*args), number=3, repeat=3)) / 3 * 1000


def main():
    print("So sánh generate_codes và product + lọc, bộ ký tự", CHARS)
    print("Độ dài | Số mã | Giống nhau? | generate_codes (ms) | product + lọc (ms) | Số bộ product xét")
    for length in (3, 4, 5):
        a = generate_codes(CHARS, length)
        b = product_codes(CHARS, length)
        t_gen = do_ms(generate_codes, CHARS, length)
        t_prod = do_ms(product_codes, CHARS, length)
        print(f"{length} | {len(a)} | {a == b} | {t_gen:.2f} | {t_prod:.2f} | {len(CHARS) ** length}")


if __name__ == "__main__":
    main()
