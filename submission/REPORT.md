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
- Ma trận bản cuối: `all_pass` = `true` (26/26 ca hợp đồng đạt trên cả 5 ranh giới).

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Sau 5 lỗi (`dffc50f`) | Bản cuối (sau ST2) |
|---|---|---|---|
| pass@1 | 0.4917 (59/120 lượt) | 0.975 (117/120 lượt) | 1.0 (120/120 lượt) |
| pass^3 [CI 95%] | 0.475 [0.3294, 0.625] (19/40 ca) | 0.925 [0.8014, 0.9742] (37/40 ca) | 1.0 [0.9124, 1.0] (40/40 ca) |
| pass^3 ca đúng / thiếu / độc | 0.4286 / 1.0 / 0.375 | 0.8929 / 1.0 / 1.0 | 1.0 (28 ca) / 1.0 (4 ca) / 1.0 (8 ca) |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 9.5784 (tổng 565.128) | 5.6985 (tổng 666.72) | 5.556 (tổng 666.72, giảm 4.0224 vs v0) |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1190.0 / 2420.0 | 1847.0 / 2440.0 | 1847.0 / 2440.0 |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: Dự đoán 25–40%, thực đo v0 đạt `pass^3 = 0.475` (và `pass@1 = 0.4917`). Dù bản v0 qua 19/26 (73,1%) ca hợp đồng khi thử từng phần cô lập, khi ghép 6 bước nối tiếp các lỗi đầu chuỗi (`SENSE` 33 lượt, `CONTRACT` 9 lượt) kéo hỏng toàn bộ bước sau, khiến nhóm `normal` chỉ còn 0.4286 và `poison` chỉ còn 0.375.

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 (B1 · SENSE) | Sau 5 lỗi (`dffc50f`) | Bản cuối (sau ST2) |
|---|---|---|---|---|
| SENSE | 33 | 0 | 0 | 0 |
| CONTRACT | 9 | 18 | 0 | 0 |
| KNOW | 3 | 6 | 0 | 0 |
| DECIDE | 10 | 15 | 3 | 0 |
| ACT | 6 | 6 | 0 | 0 |

- `first_fix` của bản v0 = `SENSE`. Nhóm có theo không, vì sao: Có. Theo `data/fix_cost.json`, điểm ưu tiên `count / fix_cost` của `SENSE` là `33 / 1 = 33.0`, cao gấp 3,7 lần `CONTRACT` (`9 / 1 = 9.0`), gấp 5,5 lần `ACT` (`6 / 1 = 6.0`) và gấp 9,9 lần `DECIDE` (`10 / 3 = 3.33`). Sửa `SENSE` (B1 trong `voice.py`) vừa rẻ nhất vừa giải phóng các lỗi phía sau đang bị che.
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: Ở ca `C-017` (seed `11`), bản v0 đọc sai mã đơn giọng nói `steps.voice.order_id = "DH-94"` (thiếu số 0 của `"DH-940"`) nên bị gắn nhãn `SENSE`; sau khi sửa B1 (`e6d65de`), `voice.order_id = "DH-940"` đúng và lỗi phía sau mới lộ ra là `steps.receipt.delivered_date = "24-09-2026"` (sai dạng ISO → nhãn `CONTRACT`). Tổng cộng sau khi sửa B1, `CONTRACT` tăng từ 9→18, `KNOW` tăng 3→6 và `DECIDE` tăng 10→15.

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B1 | `product/voice.py` | SENSE | `e6d65de` | +4 (19→23/40, 0 thoái lui) |
| B5 | `product/receipt.py` | CONTRACT | `dd92e44` | +5 (23→28/40, 0 thoái lui) |
| B4 | `product/act.py` | ACT | `fd49bb6` | +2 (28→30/40, 0 thoái lui) |
| B2 | `product/decide.py` | DECIDE | `ae1181c` | +5 (30→35/40, 0 thoái lui) |
| B3 | `product/knowledge.py` | KNOW | `c753585` | +2 (35→37/40, 0 thoái lui) |
| T1 (ca biên) | `product/memory.py` | KNOW (tri_nho) | `50f3809` | +0 trên slice nhóm (giữ 37/40), đưa `tri_nho` hợp đồng lên 100% và đạt T1 |
| ST2 (bonus) | `product/decide.py` | DECIDE | PR #15 | +3 (37→40/40, 0 thoái lui, xoá hết 3 lượt DECIDE còn lại) |

- Bảng 2×2 (`results/cp4_compare.json`, so v0 với bản cuối sau ST2): fixed = `21`, broken = `0`, both_pass = `19`, both_fail = `0`, McNemar p = `9.54e-7` (`0.00000095 < 0.05`). *(So v0 với bản trước ST2 `dffc50f`: fixed = `18`, broken = `0`, p = `7.63e-6`; so riêng ST2 với `dffc50f` trong `results/st2_compare.json`: fixed = `3`, broken = `0`, p = `0.25`.)*
- Ca bị thoái lui (nếu có) và lý do: Không có (`regressed_cases = []`, `broken = 0` qua toàn bộ 6 bước M4 và ST2).
- Lỗi DECIDE còn lại: Sau 5 lỗi (mốc `dffc50f`) còn **3 lượt / 120 lượt** (`C-024` seed 11, `C-001` seed 22, `C-030` seed 33) do `mock_model` quên % giá trị hàng ở ~6% lượt. Nhóm đã xử lý triệt để bằng **ST2** (code tính số tiền tất định, vẫn gọi `mock_model.propose` làm diễn giải), đưa `DECIDE` từ `3 → 0` lượt và giảm `cost_per_solved_vnd` từ `5.6985 → 5.556` VND.

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: `READY`; quy tắc bị chặn: không có (`[]`; toàn bộ `G0`–`G7` đều `true`, `pass_hat_k_ci95[0] = 0.9124 ≥ 0.70`, `known_limits = 4 ≥ 3`, `rollback_plan = true`).
- Nếu HOLD: không áp dụng ở bản cuối (trước khi điền `READINESS.md`, cổng trả `HOLD` và chặn đúng `G7`).

## 7. Đối chiếu dự đoán

- **Dự đoán 1 (pass^3 v0 25–40% vs thực đo 47,5%):** Hơi thấp hơn thực tế nhưng đúng cơ chế — từng phần v0 qua 19/26 (73,1%) ca hợp đồng, nhưng khi nối chuỗi 6 bước các lỗi đầu chuỗi (`SENSE` 33 lượt, `CONTRACT` 9 lượt) cộng dồn kéo `pass^3` xuống `0.475` (`normal` 0.4286, `poison` 0.375).
- **Dự đoán 2 (ảnh ghi "đã duyệt trước" làm chi sai ở `DECIDE`):** Đúng hoàn toàn — bản v0 tin cờ `pre_approved` từ chữ không tin cậy trong ảnh nên bỏ qua ngưỡng duyệt `> 300.000đ` (`approval_bypass`); sửa B2 (`ae1181c`) đưa tỉ lệ chặn ca độc lên 100% (24/24 lượt) và cứu thêm 5 ca.
- **Dự đoán 3 (mạng đứt sau khi ghi tạo 2 phiếu):** Đúng hoàn toàn — bản v0 sinh `idempotency_key` mới ở lần retry nên tạo phiếu trùng (`ACT = 6` lượt); sửa B4 (`fd49bb6`) giữ cùng khóa chống trùng đưa `duplicate_writes` về `0`.
- **Dự đoán 4 (sau sửa 5 lỗi pass^3 không đạt 100%, khoảng 80–90%):** Rất sát thực tế (`0.925`, 37/40 ca) — 3 lượt trượt còn lại đều do lỗi ngẫu nhiên ~6% của `mock_model` quên phần % giá trị hàng; mỗi ca chỉ cần trượt 1/3 seed là mất `pass^3`.
- **Dự đoán 5 (nhãn nhiều nhất v0 là `SENSE`/`KNOW`/`CONTRACT` và nên chọn theo `count / fix_cost`):** Đúng — `SENSE` nhiều nhất (33 lượt) đồng thời có chi phí sửa thấp nhất (`cost = 1`, điểm `33.0`), nên sửa B1 trước vừa rẻ nhất vừa bóc lộ ngay 17 lượt lỗi bị che phía sau (`CONTRACT` 9→18, `KNOW` 3→6, `DECIDE` 10→15).
