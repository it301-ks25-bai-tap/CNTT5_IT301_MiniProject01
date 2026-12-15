# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (Điền họ tên sinh viên)
- **Lớp:** CNTT5
- **Link repository:** https://github.com/it301-ks25-bai-tap/CNTT5_IT301_MiniProject01
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** AMD64 Family 25 Model 97 Stepping 2, Windows 11, Python 3.12.10

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` tự cài bằng `Node` (`head`, `tail`) | `enqueue` $O(1)$, `dequeue` $O(1)$ | Vào cuối ra đầu đều $O(1)$ không cần dịch mảng; đáp ứng ràng buộc C-02 | `list` dùng `pop(0)` vì mỗi lần lấy đầu phải dồn phần tử tốn $O(n)$ |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` + biến đếm `_lien_tiep` | `goi_xe` $O(1)$, `so_xe_cho` $O(1)$ | Tách rõ 2 mức ưu tiên, đếm 3 xe liên tiếp rồi nhường 1 xe thường trong $O(1)$ | Một hàng duy nhất rồi sắp xếp/duyệt tìm xe ưu tiên tốn $O(n)$ |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang` (duyệt tuyến tính) | Tìm và gỡ node $O(n)$ | Ít xảy ra hơn gọi xe; cập nhật `prev.next` và `tail` không cần tạo danh sách mới | Tạo hàng mới chép lại các xe còn lại tốn thêm $O(n)$ bộ nhớ |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` `ds_lich` + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich` $O(n)$ kiểm tra trùng, `hoan_tac`/`lam_lai` $O(1)$ hoặc $O(n)$ khi chèn giữa | `LinkedStack` lưu thao tác gần nhất ở đỉnh $O(1)$, dễ khôi phục hoặc xoá nhánh `_lam_lai` | Lưu toàn bộ bản sao `ds_lich` mỗi lần thao tác tốn $O(n)$ bộ nhớ mỗi bước |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` $O(1)$ | Tự động giữ tối đa 5 xe gần nhất, tự đẩy xe cũ nhất ở đầu trái khi đầy | `list` tự kiểm tra `len > 5` rồi `pop(0)` rườm rà hơn |
| Tính tiền theo bậc (FR-08) | Đệ quy trên `list` cặp `(gioi_han, don_gia)` | `tien_sac` $O(B)$ với $B$ là số bậc | Cấu trúc bảng giá chia bậc tự nhiên theo từng phần còn lại; $B$ nhỏ nên độ sâu đệ quy rất thấp | Vòng lặp `for`/`while` hoặc `sum()` bị cấm theo đặc tả FR-08 |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| `LinkedQueue.enqueue` | $O(1)$ | Chỉ tạo 1 `Node` mới và gắn trực tiếp vào `self.tail`. |
| `LinkedQueue.dequeue` | $O(1)$ | Chỉ lấy `self.head.value` và dịch `self.head` sang nút kế tiếp. |
| `LinkedQueue.roi_hang` | $O(n)$ | Trường hợp xấu nhất phải duyệt hết $n$ nút từ `head` tới `tail` để tìm giá trị cần bỏ. |
| `LichSac.huy_lich` | $O(n)$ | Phải tìm vị trí biển số và gọi `list.pop(vi_tri)` làm dịch các phần tử phía sau. |
| `LichSac.hoan_tac` (thao tác huỷ) | $O(n)$ | Phải gọi `list.insert(vi_tri, bien_so)` để trả xe về đúng vị trí cũ nên phải dời mảng. |
| `TramSac.xe_den` | $O(n)$ | Phải duyệt kiểm tra trùng biển số trong cả hai hàng chờ trước khi `enqueue`. |
| `TramSac.goi_xe` | $O(1)$ | Chỉ kiểm tra điều kiện đếm, gọi `dequeue()` ở đầu hàng và `append()` vào `deque(maxlen=5)`. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 46.0 | 6.2 | 1.3
40000 | 181.6 | 13.4 | 2.5
80000 | 683.7 | 30.5 | 4.9
```

Nhận xét: Khi `n` tăng gấp đôi (từ `20.000` lên `40.000` và `80.000`), thời gian của `list.pop(0)` tăng khoảng **3,8–4,0 lần** (từ `46,0 ms` lên `181,6 ms` và `683,7 ms`), đúng với độ phức tạp $O(n^2)$ do mỗi lần `pop(0)` phải dồn toàn bộ phần tử còn lại sang trái. Trong khi đó, `LinkedQueue.dequeue()` và `deque.popleft()` chỉ tăng khoảng **2,0–2,3 lần**, phù hợp với độ phức tạp $O(n)$ cho $n$ lần lấy đầu ($O(1)$ mỗi lần). Vì vậy, VoltGo bắt buộc dùng `LinkedQueue` (hoặc `collections.deque`) thay cho `list.pop(0)` để tránh nghẽn khi lượng xe tăng lớn.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| `ai_tong_kwh` | Đúng | $O(n)$ | Duyệt đúng một lượt qua `ds_phien` và cộng dồn trường `"kwh"`, trả về `0` khi rỗng. |
| `ai_bo_phien_xong` | Sai | $O(n^2)$ | Gọi `ds_phien.remove(phien)` ngay khi đang lặp làm thay đổi danh sách gốc và bỏ sót phần tử đứng ngay sau phần tử bị xoá. |
| `ai_dem_luot` | Đúng kết quả nhưng kém hiệu năng | $O(n^2)$ | Mỗi vòng lặp lại tạo list `[cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` để quét lại toàn bộ đầu vào. |
