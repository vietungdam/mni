from tram_sac import TramSac
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het


def dinh_dang_ds(ds):
    return ", ".join(ds) if ds else "trống"


def in_menu():
    print("===== VOLTGO - QUẢN LÝ TRẠM SẠC =====")
    print("1. Xe đến trạm")
    print("2. Gọi xe vào trụ sạc")
    print("3. Xe rời hàng chờ")
    print("4. Xem hàng chờ")
    print("5. Đặt lịch sạc")
    print("6. Huỷ lịch sạc")
    print("7. Hoàn tác lịch")
    print("8. Làm lại lịch")
    print("9. Tính tiền sạc")
    print("10. Đo hiệu năng")
    print("0. Thoát")


def main():
    tram = TramSac()
    lich = LichSac()
    in_menu()

    while True:
        chon = input("Chọn chức năng (0-10): ").strip()
        if chon == "0":
            print("Tạm biệt!")
            break
        elif chon == "1":
            bs = input("Biển số: ")
            pin = input("Phần trăm pin: ")
            try:
                loai, bs_chuan = tram.xe_den(bs, pin)
                if loai == "uu_tien":
                    print(f"Đã xếp {bs_chuan} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bs_chuan} vào hàng thường.")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif chon == "2":
            bs = tram.goi_xe()
            if bs is None:
                print("Không có xe đang chờ.")
            else:
                print(f"Mời xe {bs} vào trụ sạc.")
        elif chon == "3":
            bs = input("Biển số: ")
            try:
                if tram.roi_hang(bs):
                    from tien_sac import chuan_hoa_bien_so
                    print(f"Xe {chuan_hoa_bien_so(bs)} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif chon == "4":
            u_ds = tram.hang_uu_tien.to_list()
            t_ds = tram.hang_thuong.to_list()
            g_ds = list(tram.gan_day)
            print(f"Ưu tiên ({len(u_ds)}): {dinh_dang_ds(u_ds)}")
            print(f"Thường ({len(t_ds)}): {dinh_dang_ds(t_ds)}")
            print(f"Vừa gọi: {dinh_dang_ds(g_ds)}")
        elif chon == "5":
            bs = input("Biển số: ")
            try:
                bs_chuan = lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs_chuan}.")
                print(f"Lịch sạc: {dinh_dang_ds(lich.ds_lich)}")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif chon == "6":
            bs = input("Biển số: ")
            try:
                if lich.huy_lich(bs):
                    from tien_sac import chuan_hoa_bien_so
                    print(f"Đã huỷ lịch của {chuan_hoa_bien_so(bs)}.")
                else:
                    print("Lỗi: Không có lịch của xe này")
                print(f"Lịch sạc: {dinh_dang_ds(lich.ds_lich)}")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif chon == "7":
            bs = lich.hoan_tac()
            if bs is None:
                print("Không có thao tác để hoàn tác.")
            else:
                print(f"Đã hoàn tác thao tác của {bs}.")
            print(f"Lịch sạc: {dinh_dang_ds(lich.ds_lich)}")
        elif chon == "8":
            bs = lich.lam_lai()
            if bs is None:
                print("Không có thao tác để làm lại.")
            else:
                print(f"Đã làm lại thao tác của {bs}.")
            print(f"Lịch sạc: {dinh_dang_ds(lich.ds_lich)}")
        elif chon == "9":
            kwh_text = input("Số kWh: ").strip()
            try:
                kwh = int(kwh_text)
                tong = tien_sac(kwh)
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tong)}đ")
            except ValueError:
                print("Lỗi: Số kWh phải là số nguyên từ 1 đến 200")
        elif chon == "10":
            ket_qua = do_goi_het((20000, 40000, 80000))
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
            for n, ms_l, ms_lq, ms_dq in ket_qua:
                print(f"{n} | {ms_l} | {ms_lq} | {ms_dq}")
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        print()


if __name__ == "__main__":
    main()
