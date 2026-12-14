def ai_tong_doanh_thu(ds_phien):
    # Hàm do AI viết: tính tổng doanh thu các phiên đã xong
    tong = 0
    for p in ds_phien:
        if p.get("trang_thai") == "xong":
            tong += p.get("tien", 0)
    return tong


def ai_xe_sac_nhieu_nhat(ds_phien):
    # Hàm do AI viết: tìm biển số có tổng kWh lớn nhất (lỗi nếu ds rỗng hoặc dùng dict)
    if not ds_phien:
        return None
    best_bs = None
    best_kwh = -1
    for p in ds_phien:
        if p.get("kwh", 0) > best_kwh:
            best_kwh = p.get("kwh", 0)
            best_bs = p.get("bien_so")
    return best_bs


def ai_trung_binh_kwh(ds_phien):
    # Hàm do AI viết: chia cho 0 nếu ds rỗng
    return sum(p["kwh"] for p in ds_phien) / len(ds_phien)


def bo_phien_xong(ds_phien):
    ket_qua = []
    for phien in ds_phien:
        if phien.get("trang_thai") != "xong":
            ket_qua.append(phien)
    return ket_qua
