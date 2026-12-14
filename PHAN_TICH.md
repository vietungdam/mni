# PHÂN TÍCH THIẾT KẾ & ĐỘ PHỨC TẠP – VOLTGO STATION

## 1. Lựa chọn cấu trúc dữ liệu
- **Hàng chờ trạm sạc (`LinkedQueue`)**: Dùng danh sách liên kết đơn có hai con trỏ `head`, `tail` để thao tác `enqueue` và `dequeue` đạt $O(1)$. Loại bỏ `list` vì `pop(0)` tốn $O(n)$ do phải dịch chuyển phần tử.
- **Lịch sử Hoàn tác / Làm lại (`LinkedStack`)**: Dùng ngăn xếp liên kết (`LIFO`) giúp `push`, `pop`, `clear` đạt $O(1)$, phù hợp cơ chế undo/redo tuần tự.
- **Lịch sạc trong ngày (`list`)**: Cần truy xuất và chèn/xoá theo vị trí chỉ mục `vi_tri` khi hoàn tác thao tác huỷ lịch (`insert(vi_tri, bs)`), bảo toàn đúng thứ tự đặt lượt.
- **Danh sách xe vừa gọi (`collections.deque(maxlen=5)`)**: Tự động loại bỏ phần tử cũ nhất khi vượt quá 5 xe với độ phức tạp $O(1)$.

## 2. Bảng độ phức tạp (Big-O) các phương thức chính
| Module / Phương thức | Độ phức tạp | Giải thích |
|---|---|---|
| `LinkedQueue.enqueue` / `dequeue` | $O(1)$ | Cập nhật trực tiếp con trỏ `tail` / `head` |
| `LinkedQueue.roi_hang` | $O(n)$ | Duyệt tuyến tính tìm biển số cần rời hàng |
| `LinkedStack.push` / `pop` / `clear` | $O(1)$ | Thao tác tại đỉnh `head` |
| `TramSac.xe_den` | $O(n)$ | Kiểm tra trùng biển số trong hai hàng chờ |
| `TramSac.goi_xe` | $O(1)$ | Lấy đầu hàng ưu tiên hoặc hàng thường theo bộ đếm |
| `LichSac.hoan_tac` / `lam_lai` | $O(n)$ | Chèn/xoá phần tử tại vị trí giữa trong `ds_lich` |
| `tien_sac` | $O(k)$ | Đệ quy qua $k$ bậc giá ($k=3$ nên thực tế là $O(1)$) |
| `bo_phien_xong` | $O(n)$ | Duyệt qua danh sách $n$ phiên đúng 1 lần |

## 3. Kết quả đo hiệu năng (FR-09) & Nhận xét

| $n$ | `list.pop(0)` (ms) | `LinkedQueue` (ms) | `deque` (ms) |
|---|---|---|---|
| 20000 | 35.5 | 19.5 | 2.2 |
| 40000 | 145.5 | 40.0 | 2.5 |
| 80000 | 676.9 | 63.1 | 5.6 |

- Khi $n$ tăng gấp đôi ($20.000 	o 40.000 	o 80.000$):
  - `list.pop(0)` tăng khoảng **4 lần** (đặc trưng của độ phức tạp tổng $O(n^2)$ cho $n$ lần xoá đầu).
  - `LinkedQueue.dequeue()` và `deque.popleft()` tăng khoảng **2 lần** (tuyến tính $O(n)$ cho $n$ lần xoá đầu).

## 4. Phân tích 3 hàm AI (`ai_thong_ke.py`)
1. `ai_tong_doanh_thu`: **Giữ** – xử lý an toàn bằng `.get()`, lọc đúng phiên `"xong"`.
2. `ai_xe_sac_nhieu_nhat`: **Sửa** – hiện chỉ xét từng phiên đơn lẻ mà không cộng dồn nếu một xe sạc nhiều phiên trong ngày, đồng thời chưa lọc trạng thái `"xong"`.
3. `ai_trung_binh_kwh`: **Sửa** – gây lỗi `ZeroDivisionError` khi `ds_phien` rỗng và truy cập `p["kwh"]` trực tiếp dễ gây `KeyError`.
