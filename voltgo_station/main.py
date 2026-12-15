"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def _doc_kwh(raw):
    chuoi = raw.strip()
    if not chuoi or not chuoi.isdigit():
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
    kwh = int(chuoi)
    if kwh < 1 or kwh > 200:
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
    return kwh


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        chon = input("Chọn chức năng (0-10): ").strip()
        try:
            if chon == "1":
                bs = input("Biển số: ")
                pin = input("Phần trăm pin: ")
                loai, bs_chuan = tram.xe_den(bs, pin)
                ten_hang = "hàng ưu tiên" if loai == "uu_tien" else "hàng thường"
                print(f"Đã xếp {bs_chuan} vào {ten_hang}.")
            elif chon == "2":
                bs = tram.goi_xe()
                if bs is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {bs} vào trụ sạc.")
            elif chon == "3":
                bs = input("Biển số: ")
                bs_chuan = chuan_hoa_bien_so(bs)
                if tram.roi_hang(bs_chuan):
                    print(f"Xe {bs_chuan} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
            elif chon == "4":
                so_uu_tien, so_thuong = tram.so_xe_cho()
                print(f"Ưu tiên ({so_uu_tien}): {noi(tram.hang_uu_tien.to_list())}")
                print(f"Thường ({so_thuong}): {noi(tram.hang_thuong.to_list())}")
                print(f"Vừa gọi: {noi(list(tram.gan_day))}")
            elif chon == "5":
                bs_chuan = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bs_chuan)
                print(f"Đã đặt lịch cho {bs_chuan}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "6":
                bs_chuan = chuan_hoa_bien_so(input("Biển số: "))
                if lich.huy_lich(bs_chuan):
                    print(f"Đã huỷ lịch của {bs_chuan}.")
                else:
                    print("Lỗi: Không có lịch của xe này")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "7":
                bs = lich.hoan_tac()
                if bs is not None:
                    print(f"Đã hoàn tác thao tác của {bs}.")
                else:
                    print("Không có thao tác để hoàn tác.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "8":
                bs = lich.lam_lai()
                if bs is not None:
                    print(f"Đã làm lại thao tác của {bs}.")
                else:
                    print("Không có thao tác để làm lại.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "9":
                kwh = _doc_kwh(input("Số kWh: "))
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
            elif chon == "10":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, ms_list, ms_linked, ms_deque in do_goi_het([20000, 40000, 80000]):
                    print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")
            elif chon == "0":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError as err:
            print(f"Lỗi: {err}")
        print()


if __name__ == "__main__":
    main()
