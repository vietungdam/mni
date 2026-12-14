BANG_GIA = [
    (10, 3500),
    (20, 4000),
    (None, 4500),
]


def chuan_hoa_bien_so(bien_so_text):
    if not isinstance(bien_so_text, str):
        raise ValueError("Biển số không hợp lệ")
    bs = bien_so_text.strip().upper()
    # Dạng 2 chữ số, 1 chữ cái, "-", 3 chữ số, ".", 2 chữ số; ví dụ 51K-123.45
    if len(bs) != 10:
        raise ValueError("Biển số không hợp lệ")
    if not (bs[0:2].isdigit() and bs[2].isalpha() and bs[3] == "-" and bs[4:7].isdigit() and bs[7] == "." and bs[8:10].isdigit()):
        raise ValueError("Biển số không hợp lệ")
    return bs


def dinh_dang_tien(so_tien):
    return f"{int(so_tien):,}".replace(",", ".")


def tien_sac(kwh, bang_gia=BANG_GIA):
    if not isinstance(kwh, int) or isinstance(kwh, bool) or kwh < 1 or kwh > 200:
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
    return _tinh_de_quy(kwh, bang_gia, 0)


def _tinh_de_quy(con_lai, bang_gia, idx):
    if con_lai <= 0 or idx >= len(bang_gia):
        return 0
    han_muc, don_gia = bang_gia[idx]
    if han_muc is None or con_lai <= han_muc:
        return con_lai * don_gia
    return han_muc * don_gia + _tinh_de_quy(con_lai - han_muc, bang_gia, idx + 1)
