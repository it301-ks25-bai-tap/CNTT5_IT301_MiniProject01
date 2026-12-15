# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity AI (Gemini) | Phiên làm bài trực tiếp trên Antigravity (giảng viên đã cho phép dùng AI trên lớp) | Hoàn thiện `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, bản sửa `bo_phien_xong` trong `ai_thong_ke.py` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | Giữ | `[{"bien_so": "51K-111.11", "kwh": 10}, {"bien_so": "51K-222.22", "kwh": 25}]` $\rightarrow$ `35`; `[]` $\rightarrow$ `0` | Chạy đúng yêu cầu với độ phức tạp $O(n)$, không làm biến đổi đầu vào. |
| `ai_bo_phien_xong` | Sửa (thành `bo_phien_xong`) | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"}]` $\rightarrow$ hàm AI trả về sai `[{"bien_so": "51K-222.22", ...}]` và sửa luôn `ds_phien` gốc | `remove()` trong lúc `for` làm nhảy cóc phần tử kế tiếp và vi phạm yêu cầu không sửa đầu vào; bản sửa `bo_phien_xong` lọc sang list mới trong $O(n)$. |
| `ai_dem_luot` | Loại bỏ (hoặc viết lại nếu dùng thực tế) | `["51K-111.11", "51K-222.22", "51K-111.11"]` $\rightarrow$ `[("51K-111.11", 2), ("51K-222.22", 1)]` | Kết quả đúng nhưng lồng list comprehension và `.count()` trong vòng `for` khiến độ phức tạp lên tới $O(n^2)$, rất chậm khi danh sách lớn. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Trường hợp biên tự kiểm chứng cho `ai_thong_ke.py`:** Khi thử `ai_bo_phien_xong` với hai phiên `"xong"` đứng liên tiếp nhau (`[{"trang_thai": "xong"}, {"trang_thai": "xong"}]`), phần tử đầu bị `remove()` khiến phần tử thứ hai dồn lên vị trí `0` nên vòng `for` bước sang vị trí `1` và bỏ sót nó; bản sửa `bo_phien_xong` dùng list comprehension tạo danh sách mới nên giữ đúng toàn bộ phần tử chưa xong trong $O(n)$.
- **Trường hợp biên tự kiểm chứng cho `tram_sac.py` và `main.py`:** Kiểm tra nhập pin bằng chuỗi âm `"-5"`, chữ `"abc"`, để trống `""`, hoặc kiểu `bool` (`True`/`False`) để đảm bảo đều ném `ValueError("Pin phải là số nguyên từ 0 đến 100")` thay vì lọt qua `int(...)` hoặc bị hiểu nhầm thành số `0`/`1`; kiểm tra số `kWh` ở chức năng `9` với `0` và `201` để chắc chắn báo `Lỗi: Số kWh phải là số nguyên từ 1 đến 200` mà không dừng chương trình.
