from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_mot_phan_tu():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    try:
        q.dequeue()
        assert False
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"

    q.enqueue("51K-111.11")
    assert q.size() == 1
    assert q.dequeue() == "51K-111.11"
    assert q.head is None and q.tail is None and q.size() == 0


def test_queue_roi_hang_cac_vi_tri():
    q = LinkedQueue()
    assert q.roi_hang("51K-000.00") is False
    for bs in ["51K-111.11", "51K-222.22", "51K-333.33"]:
        q.enqueue(bs)
    assert q.roi_hang("51K-222.22") is True
    assert q.to_list() == ["51K-111.11", "51K-333.33"]
    assert q.roi_hang("51K-111.11") is True
    assert q.head.value == "51K-333.33"
    assert q.roi_hang("51K-333.33") is True
    assert q.head is None and q.tail is None and q.size() == 0


def test_stack_bien():
    s = LinkedStack()
    try:
        s.pop()
        assert False
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"
    try:
        s.peek()
        assert False
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"
    s.push(10)
    s.push(20)
    assert s.peek() == 20 and s.size() == 2
    s.clear()
    assert s.is_empty() is True


def test_lich_sac_dat_trung_va_huy():
    ls = LichSac()
    ls.dat_lich("51K-123.45")
    try:
        ls.dat_lich("51k-123.45")
        assert False
    except ValueError as e:
        assert str(e) == "Xe đã có lịch sạc"
    assert ls.huy_lich("51K-999.99") is False
    assert ls.huy_lich("51K-123.45") is True
    assert ls.ds_lich == []


def test_lich_sac_hoan_tac_lam_lai():
    ls = LichSac()
    assert ls.hoan_tac() is None
    ls.dat_lich("51K-111.11")
    ls.dat_lich("51K-222.22")
    ls.huy_lich("51K-111.11")
    assert ls.ds_lich == ["51K-222.22"]
    assert ls.hoan_tac() == "51K-111.11"
    assert ls.ds_lich == ["51K-111.11", "51K-222.22"]
    assert ls.lam_lai() == "51K-111.11"
    assert ls.ds_lich == ["51K-222.22"]


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    ls = LichSac()
    ls.dat_lich("51K-111.11")
    ls.hoan_tac()
    ls.dat_lich("51K-333.33")
    assert ls.lam_lai() is None
    assert ls.ds_lich == ["51K-333.33"]
