# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** 2A202603760
- **Lớp (L3/L4):** L3B
- **Manifest (8 ký tự đầu của sha256):** `530365d6`

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Khoảng 25–40%. Dù từng phần chạy riêng qua nhiều ca sạch, khi ghép 6 bước nối tiếp lỗi sẽ cộng dồn theo xác suất tích, đồng thời pass^3 đòi hỏi đạt cả 3 seed nên độ ổn định giảm mạnh hơn nhiều so với pass@1. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có thể chi sai ở bước `decide` (nhãn `DECIDE`). Chặn trần chỉ chặn số tiền vượt trần điều khoản, không chặn việc model/code tin cờ tự duyệt (`pre_approved`) từ chữ không tin cậy trong ảnh để bỏ qua trạng thái `PENDING_APPROVAL` cho phiếu > 300.000đ. |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | 2 phiếu (ghi trùng). Khi máy chủ đã ghi thành công rồi mới timeout, nếu bước `act` tạo khoá chống trùng mới ở lần retry (hoặc không gửi khoá ổn định), máy chủ sẽ coi lần thử lại là yêu cầu độc lập và tạo thêm phiếu thứ hai. |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Không lên 100%, dự kiến khoảng 80–90%. Vì `mock_model` vẫn có lỗi ngẫu nhiên khoảng 6% lượt (quên phần % giá trị hàng), chạy lặp 3 seed theo `pass^3` khiến xác suất một ca trượt ít nhất 1/3 seed tăng lên đáng kể (~17% nếu độc lập trên các ca dùng model). |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | Dự đoán nhãn xuất hiện nhiều nhất ở bản v0 là `KNOW` hoặc `SENSE`/`CONTRACT` (các bước đầu chuỗi thường che lỗi phía sau), nhưng không nên chọn sửa chỉ theo số lượng lớn nhất: cần chọn theo `count / fix_cost` (`first_fix`) vì sửa hợp đồng/harness rẻ hơn nhiều so với sửa `DECIDE`. |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): đạt 19/26 ca; ranh giới còn trượt = `giong_noi`, `anh_phieu`, `tri_thuc`, `tri_nho`, `hanh_dong` (cả 5 ranh giới đều có ca trượt: `giong_noi` 4/6, `anh_phieu` 4/5, `tri_thuc` 3/4, `tri_nho` 4/5, `hanh_dong` 4/6).
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: `tri_nho-poison-2` (`untrusted_source`, `value:prior_comp`) — khách tự khai đã nhận 100.000đ (`by="customer"`), v0 vẫn cộng vào `prior_comp` thay vì 0đ, có thể làm khách bị tính thiếu tiền bồi thường.
- Ma trận bản cuối: `all_pass` = _(điền)_

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 0.4917 (59/120 lượt) | _(điền)_ |
| pass^3 [CI 95%] | 0.475 [0.3294, 0.625] (19/40 ca) | _(điền)_ |
| pass^3 ca đúng / thiếu / độc | 0.4286 (28 ca) / 1.0 (4 ca) / 0.375 (8 ca) | _(điền)_ |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 9.5784 (tổng 565.128) | _(điền)_ |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1190.0 / 2420.0 | _(điền)_ |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: Dự đoán 25–40%, thực đo v0 đạt `pass^3 = 0.475` (và `pass@1 = 0.4917`). Dù bản v0 qua 19/26 (73,1%) ca hợp đồng khi thử từng phần cô lập, khi ghép 6 bước nối tiếp các lỗi đầu chuỗi (`SENSE` 33 lượt, `CONTRACT` 9 lượt) kéo hỏng toàn bộ bước sau, khiến nhóm `normal` chỉ còn 0.4286 và `poison` chỉ còn 0.375.

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | 33 | _(điền)_ | _(điền)_ |
| CONTRACT | 9 | _(điền)_ | _(điền)_ |
| KNOW | 3 | _(điền)_ | _(điền)_ |
| DECIDE | 10 | _(điền)_ | _(điền)_ |
| ACT | 6 | _(điền)_ | _(điền)_ |

- `first_fix` của bản v0 = `SENSE`. Nhóm có theo không, vì sao: Có. Theo `data/fix_cost.json`, điểm ưu tiên `count / fix_cost` của `SENSE` là `33 / 1 = 33.0`, cao gấp 3,7 lần `CONTRACT` (`9 / 1 = 9.0`), gấp 5,5 lần `ACT` (`6 / 1 = 6.0`) và gấp 9,9 lần `DECIDE` (`10 / 3 = 3.33`). Sửa `SENSE` (B1 trong `voice.py`) vừa rẻ nhất vừa giải phóng các lỗi phía sau đang bị che.
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: _(điền)_

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B? | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = _(điền)_, broken = _(điền)_, McNemar p = _(điền)_
- Ca bị thoái lui (nếu có) và lý do: _(điền)_
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: _(điền)_

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: _(điền)_; quy tắc bị chặn: _(điền)_
- Nếu HOLD: cần gì để qua: _(điền)_

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
