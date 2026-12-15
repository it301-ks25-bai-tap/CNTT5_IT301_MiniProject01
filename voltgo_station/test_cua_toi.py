"""Phần 1 (AI-0): bộ test tự viết cho ctdl.py và lich_sac.py (FR-04).

Chỉ dùng assert và try/except (không dùng pytest.raises).
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_lay_het_roi_them_lai():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0

    for fn in (q.dequeue, q.peek):
        da_bat_loi = False
        try:
            fn()
        except IndexError:
            da_bat_loi = True
        assert da_bat_loi is True

    # Thêm 1 phần tử rồi lấy ra: head và tail phải về None
    q.enqueue("A")
    assert q.size() == 1
    assert q.peek() == "A"
    assert q.dequeue() == "A"
    assert q.is_empty() is True
    assert q.head is None and q.tail is None
    assert q.size() == 0

    # Thêm lại sau khi đã lấy hết
    q.enqueue("B")
    q.enqueue("C")
    assert q.to_list() == ["B", "C"]
    assert q.size() == 2
    assert q.dequeue() == "B"
    assert q.dequeue() == "C"


def test_queue_roi_hang_cac_vi_tri_bien():
    q = LinkedQueue()
    assert q.roi_hang("X") is False

    # Duy nhất 1 phần tử
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.head is None and q.tail is None
    assert q.size() == 0

    # Đầu, giữa, cuối, trùng lặp, không tồn tại
    for x in ["A", "B", "C", "B", "D"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True      # đầu
    assert q.to_list() == ["B", "C", "B", "D"]
    assert q.roi_hang("D") is True      # cuối -> tail phải lùi về "B"
    assert q.to_list() == ["B", "C", "B"]
    assert q.tail.value == "B"
    q.enqueue("E")                      # kiểm tra nối tiếp sau khi bỏ tail
    assert q.to_list() == ["B", "C", "B", "E"]
    assert q.roi_hang("B") is True      # chỉ bỏ node đầu tiên khớp
    assert q.to_list() == ["C", "B", "E"]
    assert q.roi_hang("KHONG_CO") is False
    assert q.size() == 3


def test_stack_rong_va_clear():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    for fn in (s.pop, s.peek):
        da_bat_loi = False
        try:
            fn()
        except IndexError:
            da_bat_loi = True
        assert da_bat_loi is True

    s.push(10)
    s.push(20)
    assert s.size() == 2
    assert s.peek() == 20
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0

    s.push(30)
    assert s.pop() == 30
    assert s.is_empty() is True


def test_lich_sac_hoan_tac_lam_lai_khi_rong():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-999.99") is False


def test_lich_sac_dat_trung_va_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Đặt trùng không được làm mất nhánh _lam_lai hoặc ghi lịch sử
    da_bat_loi = False
    try:
        lich.dat_lich("51K-111.11")
    except ValueError:
        da_bat_loi = True
    assert da_bat_loi is True
    assert lich.lam_lai() == "51K-222.22"

    # Thao tác mới thành công phải xoá sạch _lam_lai
    assert lich.hoan_tac() == "51K-222.22"
    lich.dat_lich("30A-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "30A-333.33"]


def test_lich_sac_huy_va_lam_lai_dung_vi_tri():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
