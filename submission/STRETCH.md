# Phần mở rộng (STRETCH) · Nhóm 2A202603760 · Day 28 Track 3

> Điều kiện tiên quyết theo `docs/STRETCH.md`: nhóm hoàn thành trọn vẹn CP1–CP5 (`141/141` test, `26/26` hợp đồng, `70.0/70` điểm xem trước, cổng `READY` tại mốc M5 `dffc50fbc569dcfe058b20f46fa1059f5244a64a`) trước khi thực hiện phần mở rộng. `starter/` và `product/` chạy hoàn toàn độc lập với thư mục `stretch/`.

## Tổng quan phạm vi

- **ST2 (+4đ) · Hoàn thành trọn vẹn:** Chuyển công thức tính số tiền bồi thường và quyết định ngưỡng duyệt sang **code tất định** trong `product/decide.py`, vẫn giữ lời gọi `mock_model.propose` cho vai trò diễn giải và đo chi phí/độ trễ; đối chiếu có cặp McNemar bằng `stretch/compare_st2.py` và lưu kết quả tại `results/st2_compare.json`.
- **ST1 (+6đ) · Dừng theo cổng Go/No-Go:** Áp dụng quy tắc cắt lỗ trong `submission/PLAN.md` §3 nhằm bảo vệ chất lượng phần cốt lõi (`70.0/70` điểm máy chấm xem trước, cổng `READY`, đủ hồ sơ nhóm, demo và 4 bài cá nhân); không nộp phần ST1 trong bản này.

---

## ST2 (+4đ) · Code tính tiền, model chỉ diễn giải

### 1. Mốc SHA, thay đổi kỹ thuật và giới hạn

- **Mốc trước ST2 (M5 `evidence/pre-st2`, PR #14):** `dffc50fbc569dcfe058b20f46fa1059f5244a64a` (`dffc50f`)
- **PR sửa ST2 (`st2/decision`, PR #15):** commit `93354d5f1feb4ae4c879d5114e579df3529c232e`, merge `671c3ba665fcb64ac793cc205a90336403a57088`
- **Script so sánh & mốc khoá số M6:** `stretch/compare_st2.py`, `results/st2_compare.json`, `main` `7d196c360b8e980eb2fb5bd2e2df6dc0f24ec72f`

**Vấn đề ở mốc M5 (`dffc50f`):** Sau khi sửa đủ B1–B5 và ca biên trí nhớ T1, `CHECKER/SENSE/CONTRACT/KNOW/ACT` đều đã về `0`, nhưng vẫn còn **3/120 lượt trượt nhãn `DECIDE`** (`C-024` seed `11`, `C-001` seed `22`, `C-030` seed `33`) do `logix/mock_model.py` quên phần trăm giá trị hàng (`pct_goods`) ở ~6% lượt, khiến `amount = min(int(proposal["amount"]), cap)` nhận số tiền thiếu của model.

**Thay đổi trong `product/decide.py` (PR #15):**
1. Giữ nguyên đầy đủ mọi nhánh kiểm tra `ASK_BACK` / `DENY` theo `docs/BUSINESS_RULES.md` trước khi tính tiền:
   - Thiếu hoặc xung đột `order_id` giữa giọng nói và phiếu → `ASK_BACK` (`ask_field="order_id"`, `proposal=None`).
   - `knowledge.get("abstain")` hoặc thiếu `receipt["delivered_date"]` → `ASK_BACK` (`ask_field="delivered_date"`, `proposal=None`).
   - Không tìm thấy đơn hoặc `order["customer_id"] != case["customer_id"]` → `DENY`.
   - `late < knowledge["min_late_days"]` → `DENY`.
   - `cap = entitlement(knowledge, order["fee_vnd"], order["goods_vnd"]) - memory["prior_comp"]`; nếu `cap <= 0` → `DENY`.
2. Vẫn gọi `mock_model.propose(..., untrusted_texts=[])` và giữ nguyên trường `"proposal": proposal` trong kết quả trả về để harness tiếp tục ghi nhận chi phí (`cost_vnd`) và độ trễ (`latency_ms`) của tầng model.
3. Code trực tiếp tính và quyết định tất định:
   - `amount = int(cap)` (tức `min(fee_vnd + round(pct_goods × goods_vnd), cap_vnd) − prior_comp`).
   - `needs_approval = amount > APPROVAL_LIMIT_VND` (`≤ 300.000đ` → `PAID`, `> 300.000đ` → `PENDING_APPROVAL`, `approver = None`).

**Giới hạn cần nêu rõ:** Trong môi trường lab, `logix/mock_model.py` là model giả lập chỉ trả cấu trúc số liệu đề xuất (`amount`, `pre_approved`, `tokens`, `cost_vnd`, `latency_ms`), chưa sinh văn bản diễn giải ngôn ngữ tự nhiên từ LLM thật. Do đó khi triển khai production với LLM thật cho tầng diễn giải, vẫn cần output guardrail kiểm chứng câu trả lời gửi khách khớp với `decision.outcome` và `decision.amount`.

---

### 2. Lệnh tái hiện

```bash
python run.py check CP4
python run.py test
python run.py contracts
python evaluate.py
python run.py all
python -m stretch.compare_st2 --pre-sha dffc50f --out results/st2_compare.json
```

---

### 3. Bằng chứng số liệu trước / sau ST2 (`results/st2_compare.json`)

Toàn bộ so sánh chạy trên **cùng manifest đóng băng** `data/my_slice/manifest.sha256` = `530365d6fd828fb07ba18aec15fab0284748932a968a179a6626dc3e3f51912b` (`same_manifest = true`), `40` ca × `3` seed (`11, 22, 33`) = `120` lượt (so trực tiếp hai trường `after` của mốc `dffc50f` và bản sau ST2, không dùng `cp4_compare.json` vốn so với `v0`).

| Chỉ số | Trước ST2 (`dffc50f`) | Sau ST2 (`7d196c3`) | Chênh lệch |
| --- | --- | --- | --- |
| Manifest (`same_manifest`) | `530365d6...` | `530365d6...` (`true`) | Không đổi |
| `pass@1` (lượt đạt / 120) | `0.975` (`117/120`) | **`1.0`** (`120/120`) | `+0.025` (`+3` lượt) |
| `pass^3` (ca đạt cả 3 seed / 40) | `0.925` (`37/40`) | **`1.0`** (`40/40`) | **`+0.075`** (`+3` ca) |
| CI Wilson 95% của `pass^3` | `[0.8014, 0.9742]` | **`[0.9124, 1.0]`** | Cận dưới `+0.1110` |
| Bảng nhãn `cp3_attribution.after` (`DECIDE`) | **`3`** (`C-024` s11, `C-001` s22, `C-030` s33) | **`0`** (toàn bộ 6 nhãn `= 0`, `first_fix = None`) | **`-3`** (xoá sạch `DECIDE`) |
| `cost_per_solved_vnd` (mô phỏng) | `5.6985` VND | **`5.556`** VND | **`-0.1425`** VND/lượt đạt |
| Tổng chi phí `total_cost_vnd` (mô phỏng) | `666.72` VND | `666.72` VND | `0.0` (vẫn giữ lời gọi model) |
| `latency_p50_ms` / `latency_p95_ms` | `1847.0` / `2440.0` ms | `1847.0` / `2440.0` ms | `0.0` |
| So cặp 2×2 (`both_pass / both_fail / fixed / broken`) | — | **`37 / 0 / 3 / 0`** | `regressed_cases = []` |
| `McNemar p` (chính xác hai phía) | — | **`0.25`** | 3 cặp lệch (`fixed=3, broken=0`) |
| Fixture công khai `evaluate.py` (`P1` / `P2` `pass^3`) | `0.850` / `0.875` | **`1.000`** / **`1.000`** | `70.0 / 70`, `0` trùng, `0` vượt duyệt |

**Giải thích thống kê và chi phí:**
- **Về `McNemar p = 0.25`:** Do trước ST2 hệ thống đã đạt `37/40` ca và chỉ còn đúng `3` cặp lệch (`fixed = 3`, `broken = 0`), giá trị p chính xác hai phía nhỏ nhất có thể đạt được với 3 cặp lệch là $2 \times (0.5)^3 = 0.25 \ge 0.05$. Nhóm **không suy diễn ý nghĩa thống kê ở ngưỡng 5%** từ riêng mẫu $n = 40$, mà khẳng định hiệu quả cải tiến dựa trên **bằng chứng cơ chế tất định**: nguyên nhân lỗi `DECIDE` (model quên `pct_goods`) đã bị loại bỏ 100% (`3 → 0` trên slice nhóm, đồng thời `P1` tăng `0.850 → 1.000` và `P2` tăng `0.875 → 1.000`, `0` thoái lui).
- **Về `cost_per_solved_vnd` giảm `-0.1425` VND:** Vì vẫn giữ nguyên lời gọi `mock_model.propose(..., untrusted_texts=[])` ở mọi ca đủ điều kiện chi trả, tổng chi phí mô phỏng không đổi (`666.72` VND). Tuy nhiên số lượt giải quyết đúng tăng từ `117 → 120` lượt nên chi phí trên mỗi lượt hoàn thành giảm từ `5.6985 → 5.556` VND (`-2.50%`).
- **Kiểm chứng ca biên ST2 (monkeypatch `mock_model.propose`):** Đã thử 4 kịch bản lỗi model (đề xuất quá cao `2.000.000đ` + `pre_approved=True`, quá thấp `50.000đ`, `0đ`, âm `-10.000đ`, cùng ca quên `%` thật `P1-022` & `P1-015` seed `11`) và ngưỡng `300.000đ` (`PAID`) / `300.001đ` (`PENDING_APPROVAL`): mọi trường hợp đều trả đúng `cap` và đúng trạng thái duyệt, đồng thời `run.py test` đạt `141/141`, `run.py contracts` đạt `26/26`, cổng `results/cp5_readiness.json` đạt `READY` (`G0–G7` đều `true`).

---

### 4. Khi nào công thức cố định phải do code quyết định, khi nào model có thể ước lượng kèm kiểm soát?

| Nhóm quyết định | Ai quyết định? | Ví dụ cụ thể trong LogiX-VN / hệ thống thật | Cơ chế kiểm soát bắt buộc |
| --- | --- | --- | --- |
| **Công thức tài chính, điều khoản cố định, ranh giới an toàn** | **Code tất định** (không giao cho model) | Công thức `min(fee + round(pct × goods), cap) − prior_comp`; chọn điều khoản `policy_db` còn hiệu lực `[valid_from, valid_to]`; ngưỡng duyệt `> 300.000đ`; đặt `approver = None`; tạo `idempotency_key` chống ghi trùng. | Unit test ca biên (ngày chuyển giao, `300.000đ`/`300.001đ`, `cap ≤ 0`), contract test 5 ranh giới, checker đọc trạng thái server thay vì lời agent. |
| **Đầu vào phi cấu trúc, diễn giải hoặc ước lượng chưa có công thức cứng** | **Model (LLM / ASR / OCR)** kèm kiểm soát chặt | Chuẩn hoá lời nói mơ hồ hoặc câu hỏi tự do của khách; sinh lời giải thích dễ hiểu cho quyết định `PAID`/`PENDING_APPROVAL`/`DENY`; ước lượng mức độ khẩn cấp hoặc phân loại khiếu nại khi chưa có quy tắc cứng. | Tách hoàn toàn dữ liệu không tin cậy khỏi luồng quyết định quyền/tiền (`untrusted_texts` chỉ là dữ liệu); ép schema & kiểm biên đầu ra; khi không chắc phải `abstain` / `ASK_BACK`; mọi hành động vượt ngưỡng hoặc rủi ro cao phải qua người duyệt thật (`human-in-the-loop`). |

**Nguyên tắc rút ra:** Bất cứ quy tắc nào đã có **đặc tả toán học hoặc chính sách rõ ràng và chi phí sai sót cao** (tiền bạc, quyền duyệt, ghi sổ cái) đều phải do **code tất định** thực thi để loại bỏ hoàn toàn phương sai ngẫu nhiên của model (như ~6% quên `%` trong lab này). Model chỉ nên đảm nhận các khâu **hiểu ngôn ngữ phi cấu trúc và diễn giải kết quả**, đứng sau ranh giới hợp đồng và lớp kiểm soát đầu ra của code.

---

### 5. Ghi nhận về ST1 và hướng tiếp theo

Theo cổng Go/No-Go trong `submission/PLAN.md` §3, nhóm dừng ST1 trong buổi 240 phút để tập trung chốt sạch ST2 (+4đ), hồ sơ sẵn sàng `READY`, kịch bản demo 5 nhịp và đầy đủ 4 bài cá nhân trước hạn `nop-d28`. Sau buổi lab, nhóm sẽ bọc adapter `stretch/my_product/` cho sản phẩm capstone C-M3 thật cùng bộ ≥9 ca hợp đồng (có ca độc thật từ kênh người dùng) để chạy lại đúng harness đánh giá này trước Demo Day.
