# NHẬT KÝ SỬ DỤNG AI – VOLTGO STATION

## 1. Quy tắc tuân thủ
- **Nhóm A (`ctdl.py`, `lich_sac.py`, `test_cua_toi.py`)**: Tự cài đặt hoàn toàn (AI-0).
- **Nhóm B (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, `ai_thong_ke.py`)**: Có tham khảo AI cho cấu trúc menu và hàm đệ quy tính tiền (AI-1, AI-2).

## 2. Đánh giá 3 hàm AI trong `ai_thong_ke.py`
| Hàm | Quyết định | Lý do & Dữ liệu thử |
|---|---|---|
| `ai_tong_doanh_thu` | Giữ | Chạy đúng với `[{"trang_thai": "xong", "tien": 50000}, {"trang_thai": "dang_sac", "tien": 30000}]` -> `50000` |
| `ai_xe_sac_nhieu_nhat` | Sửa | Sai khi 1 xe sạc 2 lần (ví dụ 2 phiên 15 kWh = 30 kWh nhưng thua 1 phiên 20 kWh) |
| `ai_trung_binh_kwh` | Sửa | Lỗi `ZeroDivisionError` khi truyền vào `[]` |

## 3. Trường hợp biên đã kiểm chứng
- Nhập `pin = True` hoặc `kwh = True` (trong Python `isinstance(True, int)` là `True` nên cần chặn riêng).
- Gọi 3 xe ưu tiên liên tiếp rồi gọi tiếp khi hàng thường rỗng (vẫn phải gọi xe ưu tiên thứ 4, không trả `None`).
- Hoàn tác thao tác huỷ lịch tại vị trí giữa danh sách rồi làm lại.
