
SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    return [order[:] for order in SAMPLE_ORDERS]


def format_vnd(amount):
    return f"{amount:,}".replace(",", ".")


def format_order_line(order):
    ma_don, nguoi_nhan, quan, tien_thu_ho = order
    return f"{ma_don} | {nguoi_nhan} | {quan} | {format_vnd(tien_thu_ho)}đ"


def total_cod(orders):
    tong = 0
    for order in orders:
        tong += order[3]
    return tong


def add_order(orders, ma_don, nguoi_nhan, quan, tien_thu_ho):
    if not isinstance(ma_don, str):
        raise ValueError("Mã đơn không được để trống.")
    ma_chuan = ma_don.strip().upper()
    if not ma_chuan:
        raise ValueError("Mã đơn không được để trống.")

    for existing in orders:
        if str(existing[0]).strip().upper() == ma_chuan:
            raise ValueError("Mã đơn đã tồn tại.")

    if not isinstance(nguoi_nhan, str):
        raise ValueError("Tên người nhận không được để trống.")
    ten_chuan = nguoi_nhan.strip()
    if not ten_chuan:
        raise ValueError("Tên người nhận không được để trống.")

    if not isinstance(quan, str):
        raise ValueError("Tên quận không được để trống.")
    quan_chuan = quan.strip()
    if not quan_chuan:
        raise ValueError("Tên quận không được để trống.")

    # Loại trừ bool vì trong Python bool là lớp con của int.
    if isinstance(tien_thu_ho, bool) or not isinstance(tien_thu_ho, int) or tien_thu_ho < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm.")

    don_moi = [ma_chuan, ten_chuan, quan_chuan, tien_thu_ho]
    orders.append(don_moi)
    return don_moi


def find_order_by_code(orders, ma_don):
    ma_tim = ma_don.strip().upper() if isinstance(ma_don, str) else ""
    so_lan_so_sanh = 0

    for order in orders:
        so_lan_so_sanh += 1
        if str(order[0]).strip().upper() == ma_tim:
            return order, so_lan_so_sanh

    return None, so_lan_so_sanh


def count_orders_by_district(orders, ten_quan):
    quan_tim = ten_quan.strip().lower() if isinstance(ten_quan, str) else ""
    so_luong = 0

    for order in orders:
        if str(order[2]).strip().lower() == quan_tim:
            so_luong += 1

    return so_luong
