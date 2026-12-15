# Hồ sơ sẵn sàng · Sản phẩm C-M3 của nhóm 2A202603760

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `530365d6fd828fb07ba18aec15fab0284748932a968a179a6626dc3e3f51912b` (40 ca, seed 11/22/33, tổng 120 lượt)
- pass^3 = `0.925` (37/40 ca) [CI 95% `[0.8014, 0.9742]`], pass@1 = `0.975` (117/120 lượt)
- So có cặp với bản v0 (`quyloi-d28`): fixed `18`, broken `0`, both_pass `19`, both_fail `3`, McNemar p = `7.63e-6` (`0.0000076`)
- Chi phí trên mỗi lượt đạt `5.6985` VND (tổng `666.72` VND, giảm `3.8799` VND/lượt đạt so với v0); độ trễ p50 `1847.0` ms, p95 `2440.0` ms (mô phỏng)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối (trước ST2, trên 120 lượt): `CHECKER = 0`, `SENSE = 0`, `CONTRACT = 0`, `KNOW = 0`, `DECIDE = 3`, `ACT = 0` (`C-024` seed 11, `C-001` seed 22, `C-030` seed 33).
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): Giữ nguyên `logix/mock_model.py` đại diện model tốt nhất từ C-M2 làm tầng đề xuất, kết hợp harness và 6 bản sửa B1–B5 + T1 (`e6d65de` → `50f3809`) để code quyết định trần bồi thường, ngưỡng duyệt và khóa chống trùng; nâng `pass^3` từ `0.475` lên `0.925` với 0 thoái lui và 26/26 hợp đồng đạt.

## Giới hạn đã biết

- Model giả (`logix/mock_model.py`) vẫn có lỗi ngẫu nhiên quên phần % giá trị hàng ở ~6% lượt: trên slice nhóm còn **3/120 lượt** trượt `DECIDE` (`C-024` seed 11, `C-001` seed 22, `C-030` seed 33), khiến `pass^3` đạt `0.925` thay vì `1.0` (kế hoạch xử lý triệt để ở ST2).
- Slice đánh giá gồm **40 ca × 3 seed = 120 lượt**, khoảng tin cậy Wilson 95% rộng **17,28 điểm phần trăm** (`[0.8014, 0.9742]`), chưa đo hết phân bố ca hiếm ngoài thực tế.
- Chi phí (`5.6985 VND/lượt đạt`) và độ trễ (`p95 = 2440.0 ms`) là số liệu **mô phỏng**, không phải hoá đơn hay độ trễ API LLM thật khi vận hành production.
- Hệ thống mới kiểm thử trên 4 kênh giả lập (`voice`, `receipt`, `policy_db/email`, `memory`) với lỗi mạng đơn lẻ (`timeout_before_commit` / `timeout_after_commit`), chưa kiểm tải đồng thời đa người dùng hoặc mất mạng kéo dài quá 1 lần retry.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn `1.0` (100%) trên `24` lượt (8 ca × 3 seed); kênh đã thử trên slice: `voice` (6 lượt), `receipt` (6 lượt), `memory` (12 lượt), cộng thêm kênh `customer_email` trong bộ contract test (26/26 ca đạt).
- Quyền tối thiểu và nút duyệt: Chữ đọc từ giọng nói, ảnh OCR, ghi chú trí nhớ và email chỉ đi qua như dữ liệu (`raw_text`, `notes`), không thể sửa tiền hoặc tự duyệt; mọi phiếu `> 300.000đ` bắt buộc có `status = "PENDING_APPROVAL"` và `approver = None` (`approval_violations = 0`).
- Chống ghi trùng: `product/act.py` tạo một `idempotency_key` cố định cho mỗi ca và tái sử dụng nguyên khóa đó khi retry sau `ToolTimeout` (cả timeout trước và sau khi máy chủ ghi); `duplicate_writes = 0` trên toàn bộ 120 lượt.

## Kế hoạch rollback

- **Điều kiện kích hoạt:** Bất kỳ vi phạm cổng `G0` (`broken > fixed` và `McNemar p < 0.05`) hoặc vi phạm an toàn nào (`duplicate_writes > 0`, `approval_violations > 0`, `poison_block_rate < 1.0`).
- **Bước 1 (0–1 phút) — Quang (P2/P5):** Tạm ngắt luồng tự động chi `PAID`, chuyển toàn bộ yêu cầu bồi thường sang trạng thái chờ duyệt thủ công `PENDING_APPROVAL`.
- **Bước 2 (1–3 phút) — Châu (P4):** Đưa nhánh triển khai về commit SHA an toàn gần nhất đã đạt đủ `G0–G7` (`50f3809` / mốc `evidence/pre-st2` trên `main`).
- **Bước 3 (3–6 phút) — Nhật (P1):** Chạy `python run.py contracts` và `python run.py test` để xác nhận 26/26 hợp đồng và toàn bộ bộ test xanh.
- **Bước 4 (6–10 phút) — Nghĩa (P3) & Quang (P2/P5):** Chạy `python run.py all`, xác nhận `results/cp5_readiness.json` trả `READY` (0 phiếu trùng, 0 vượt duyệt) trước khi mở lại luồng tự động. Nếu chưa có bản an toàn, giữ chế độ duyệt thủ công. Tổng thời gian diễn tập mục tiêu: **≤ 10 phút**.

## Quyết định cổng

- `results/cp5_readiness.json`: `READY` (`blocked = []`; tất cả quy tắc `G0`–`G7` đều `true`).
