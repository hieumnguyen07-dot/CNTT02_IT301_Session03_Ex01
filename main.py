
from don_hang import (
    add_order,
    count_orders_by_district,
    find_order_by_code,
    format_order_line,
    format_vnd,
    make_orders,
    total_cod,
)


def print_menu():
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def parse_cod_input(raw_cod):
    cleaned = raw_cod.strip()
    if not cleaned:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm.")

    if cleaned[0] in ("-", "+"):
        sign = -1 if cleaned[0] == "-" else 1
        digits = cleaned[1:]
    else:
        sign = 1
        digits = cleaned

    if not digits or not digits.isdigit():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm.")

    value = sign * int(digits)
    if value < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm.")
    return value


def main():
    orders = make_orders()

    while True:
        print_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nĐã lưu ca làm việc. Tạm biệt!")
            break

        if choice not in {"1", "2", "3", "4", "5"}:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == "1":
            for index, order in enumerate(orders, start=1):
                print(f"{index}. {format_order_line(order)}")
            tong_tien = format_vnd(total_cod(orders))
            print(f"Tổng: {len(orders)} đơn, thu hộ {tong_tien}đ")

        elif choice == "2":
            try:
                ma_nhap = input("Nhập mã đơn: ")
                nguoi_nhan_nhap = input("Nhập tên người nhận: ")
                quan_nhap = input("Nhập tên quận: ")
                tien_nhap = input("Nhập tiền thu hộ: ")
            except (EOFError, KeyboardInterrupt):
                print("\nĐã lưu ca làm việc. Tạm biệt!")
                break

            try:
                tien_so = parse_cod_input(tien_nhap)
                added = add_order(orders, ma_nhap, nguoi_nhan_nhap, quan_nhap, tien_so)
            except ValueError as exc:
                print(f"Lỗi: {exc}")
            else:
                print(f"Đã thêm đơn {added[0]}. Hiện có {len(orders)} đơn.")

        elif choice == "3":
            try:
                ma_tra_cuu = input("Nhập mã đơn: ")
            except (EOFError, KeyboardInterrupt):
                print("\nĐã lưu ca làm việc. Tạm biệt!")
                break

            found, comparisons = find_order_by_code(orders, ma_tra_cuu)
            ma_chuan = ma_tra_cuu.strip().upper()
            if found is not None:
                print(f"Tìm thấy: {format_order_line(found)} (đã so sánh {comparisons} mã).")
            else:
                print(f"Không tìm thấy đơn {ma_chuan} (đã so sánh {comparisons} mã).")

        elif choice == "4":
            try:
                quan_tra_cuu = input("Nhập tên quận: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nĐã lưu ca làm việc. Tạm biệt!")
                break

            so_luong = count_orders_by_district(orders, quan_tra_cuu)
            print(f"Quận {quan_tra_cuu} có {so_luong} đơn.")

        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break


if __name__ == "__main__":
    main()
