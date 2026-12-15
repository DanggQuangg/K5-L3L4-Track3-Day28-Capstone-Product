# Kế hoạch Day 28 · Quang, Nhật, Nghĩa, Châu

**Hai hạn cứng tính từ đầu buổi.** Phút 125 phải có tag `quyloi-d28` trên bản v0 đã quy lỗi. Phút 240 phải có tag `nop-d28` trên bài hoàn chỉnh. Quang chịu trách nhiệm xác nhận cả hai tag đã có trên GitHub.

Mục tiêu theo [rubric](../RUBRIC.md) là D 70 + J nhóm 19 + F/G mỗi người 11, làm đủ ST1 +6 và ST2 +4. Tổng được chặn ở 100. Điểm công khai chỉ là dự báo cho test ẩn và vấn đáp.

![Sơ đồ workflow 240 phút Day 28](workflow_day28.png)

## 1. Mỗi người mở nhánh nào ngay bây giờ?

Đọc [TEAM.md](../TEAM.md) và [luật](../RULES.md). Mỗi người clone repo, dùng Python 3.10–3.13, chạy `python -m pip install -r requirements.txt`. Mỗi dòng dưới đây là một luồng độc lập. Các tên PR là gợi ý, không phải số PR trên GitHub.

| Người | Việc đầu tiên | Việc tiếp theo khi chờ review | Người kiểm |
|---|---|---|---|
| Quang · P2/P5 | `cp0/team` → `cp2/metrics` → `cp4/compare` | Tích hợp, giữ REPORT, READINESS, số đo và tag. Review logic cổng CP5 cùng Châu | Nghĩa kiểm số, Nhật kiểm hồ sơ |
| Nhật · P1 | `cp1/contracts` | Rà ca biên policy/memory, soạn bảng 15 ô hợp đồng, chọn trace B3. Sau tag sửa B3 và memory | Châu |
| Nghĩa · P3 | `cp3/attribution` | Rà CHECKER, tìm ca lỗi chồng nhau, kiểm CP2 và so cặp, chuẩn bị giải thích thứ tự sửa. Sau tag sửa B2 | Quang |
| Châu · P4 | `cp5/gate` viết toàn bộ `starter/readiness.py` để giảm tải P2/P5 | Lập danh sách ca biên cho 6 module, đọc test B1/B4/B5, soạn DEMO_SCRIPT, thử quay màn hình. Sau tag dẫn CP4 | Nhật kiểm hàm, Quang duyệt cổng |

**Quy ước Git.** Từ thư mục gốc, ví dụ cho Nhật. Đổi nhánh, tệp và lệnh kiểm tương ứng theo bảng. Mỗi nhánh chỉ chứa phần của một PR.

```bash
git switch main
git pull --ff-only origin main
git switch -c cp1/contracts
# Viết code, chạy test
python run.py check CP1
git add -- starter/contracts.py
git diff --cached --name-only
git commit -m "CP1: check five contracts and build matrix"
git push -u origin cp1/contracts
```

Mở PR vào `main`, ghi tệp, hành vi trước/sau, lệnh và kết quả test, ca biên, phụ thuộc. Người kiểm đọc diff, chạy lại test, báo Quang merge. PR của Quang cần người khác kiểm. Nếu cần cập nhật nhánh đang làm, commit phần mình trước, `git fetch origin` rồi `git merge origin/main`, chạy lại test và push. Sau merge tạo nhánh mới từ main đã pull. Kẹt 15 phút thì chạy `python run.py hint CP3` (đổi CP theo việc) và báo coach.

- **Chỉ Quang commit kết quả sinh tự động**, kể cả ma trận ST1. Dùng một bản clone riêng để tích hợp, tránh lẫn thay đổi đang viết. PR code chỉ stage tệp được giao. Không dùng `git add .`. Mọi người có thể chạy test riêng trên fixture ngay từ phút 0.
- Mỗi tài liệu có một người chốt và commit để tránh xung đột: Quang giữ TEAM, REPORT và READINESS; Châu giữ DEMO_SCRIPT; Nghĩa giữ STRETCH; mỗi người chỉ sửa bài cá nhân của mình. **Giảm tải soạn thảo cho Quang:** Nhật soạn sẵn đoạn Markdown cho REPORT §2, Nghĩa soạn sẵn REPORT §4 (bảng nhãn, thứ tự sửa, lỗi bị che), Châu và Nghĩa soạn sẵn mục An toàn và bước diễn tập rollback cho READINESS rồi dán vào mô tả PR (kèm số, SHA, lý giải) để Quang chỉ cần ghép và đối chiếu số.
- Không đụng tệp [FROZEN](../FROZEN.sha256), kể cả tests, mẫu, baseline, logix và CLI. Giữ chữ ký, kiểu trả về. Không sửa tay results, không đổi slice, không đưa khóa bí mật lên Git. Trong product không đọc gold, fixture, logix.gen, không gắn đáp án theo ca, không bắt Exception chung. Máy chấm chỉ chép starter và product nên hai thư mục này phải chạy độc lập với stretch.

## 2. Lịch tích hợp và các điểm bắt buộc dừng

### 0–15′ · M0 · Quang chốt đầu vào

1. Xác nhận tên, lớp L3/L4, mã nhóm chính thức, quyền push của cả bốn, tên repo và quyền coach theo [SETUP](../SETUP.md). Repo hiện mang tên mẫu. Kiểm tra LMS trước khi đổi tên hoặc chia sẻ link. Xác nhận ai giữ nguồn C-M3 thật, quyền dùng dữ liệu, cách chạy offline và bảng C-M2 ngày 23. Đây là đầu vào cần cho ST1 và hồ sơ.
2. Điền tên và mã trong TEAM.md. Mã dài 2–24 ký tự thuộc A–Z, 0–9, dấu gạch ngang hoặc gạch dưới. **Chỉ Quang chạy một lần** `python run.py gen-data --team MA_NHOM` sau khi thay MA_NHOM bằng mã thật. Lệnh ghi TEAM.txt UTF-8 và tạo data/my_slice. Chạy lại sẽ xóa slice cũ.
3. `python run.py init-report`, `python run.py preflight`. Điền đầu REPORT và 5 dự đoán có lý do trước lần chạy all đầu tiên. Quang dự đoán pass^3 v0 và sau 5 lỗi, Nghĩa dự đoán ca duyệt giả, Châu dự đoán số phiếu khi retry, Nhật dự đoán nhãn nhiều nhất và ưu tiên sửa. Giữ nguyên dự đoán trong lịch sử.
4. `python run.py check CP0` xanh, kiểm đủ **4** người dù CLI chỉ yêu cầu 3. PR M0 gồm TEAM.md, TEAM.txt, data/my_slice và ba bản mẫu trong submission đã khởi tạo, có dự đoán. Nghĩa duyệt, Quang merge.

**Chờ M0 merge trước khi đo slice nhóm hoặc sửa các bản mẫu trong submission.** Ba nhánh CP1, CP3, CP5 vẫn viết và test ngay. Sau M0 mọi người lấy main, chạy preflight và đối chiếu manifest. Không tự sinh dữ liệu.

### 15–110′ · Năm PR starter độc lập

| Hạn merge | Người và tệp trong starter/ | Tự kiểm và điều kiện nhận |
|---|---|---|
| 50′ | Nhật · contracts.py · R1 12đ | `python run.py check CP1`. Theo [CONTRACTS](../docs/CONTRACTS.md), kiểm giọng, ảnh, tri thức, trí nhớ, hành động × normal/missing/poison. Thử đầu ra đúng và sai nhiều mã, None → crash, schema trí nhớ sai trả ngay, evidence/bbox, nguồn, abstain, khóa ghi, duyệt. Mã không lặp, failing theo thứ tự xuất hiện đầu tiên |
| 65′ | Quang · full_chain.py · R2 8đ | `python run.py check CP2`. Theo [METRICS](../docs/METRICS.md), giữ thứ tự lượt, pass@1 trên lượt, pass^k trên ca đạt mọi seed, Wilson 95% trên ca, chi phí chia lượt đạt, p50/p95 nearest-rank. Thử rỗng, 0 lượt đạt, k thay đổi, đủ by_kind, case_pass_hat_k và làm tròn đúng |
| 80′ | Nghĩa · attribution.py · R3 12đ | `python run.py check CP3`. [Thứ tự](../docs/FAILURE_TAXONOMY.md) CHECKER kể cả pass → pass trả None → SENSE → CONTRACT → KNOW → DECIDE → ACT. Chuẩn hóa 3 dạng ngày trước so nghĩa, tách sai dạng, bỏ so prior khi ASK_BACK. Bảng đủ 6 nhãn, by_kind chỉ nhãn xuất hiện. first_fix tối đa count/cost, hòa A–Z, hết lỗi trả None |
| 90′ | Châu · readiness.py · R6 8đ | `python run.py check CP5`. Theo [READINESS_GATE](../docs/READINESS_GATE.md), đếm trùng theo lượt, vượt duyệt theo phiếu, không có poison trả 1.0. Thử Markdown có comment, chỗ trống, mục kế tiếp, ngưỡng tùy chỉnh, nhiều lỗi đồng thời |
| 105′ | Quang · compare.py · R5 5đ | `python -m pytest -q tests/test_cp4_compare.py` riêng vì check CP4 còn kiểm product. Ghép giao case_id theo pass^k, đủ 4 ô. McNemar chính xác hai phía, không lệch trả 1, chặn trên 1. So cả 3 SHA sau strip, delta, danh sách thoái lui đã sắp |

**M1 trước 55′.** Sau M0 + CP1, Nhật chạy `python run.py contracts`, chuyển các ranh giới gãy và một ca bất ngờ kèm mã cho Quang điền REPORT §2. V0 có lỗi là dự kiến. Chỉ test CP1 phải xanh ở đây.

**M2 trước 90′.** Sau M0 + CP2, Quang chạy `python run.py all`, đối chiếu 40 ca × 3 seed (11, 22, 33), 120 dòng mỗi tệp traces, before = after ở v0. Điền REPORT §3. Bước chưa merge có thể báo todo/skipped. Đọc từng bước trong run_status, tránh dùng JSON cũ. Nghĩa chỉ cần CP2 khi lấy trace thật, CP3 đã test được từ đầu.

**M3 phút 110–125 · bắt buộc trước mọi sửa đổi product.** Mục tiêu merge cả 5 PR. Tối thiểu phải có M0, CP1–3 và kết quả v0 đúng hạn. Nếu compare hoặc gate chậm, hoàn tất riêng sau tag, trước khi đo CP4. Không để hai PR này làm lỡ tag quy lỗi.

1. Quang pull main sạch, kiểm `git diff --exit-code 6555dc6 HEAD -- product/`, chạy check CP1, CP2, CP3 và `python run.py all`. Nghĩa kiểm cp3_attribution.before, bảng theo kind và điểm từng nhãn từ [fix_cost](../data/fix_cost.json). Đọc một [trace](../docs/TRACE.md) để liên hệ nhãn với lỗi cụ thể. Quang điền REPORT §4, ghi lý do nếu khác first_fix.
2. Quang mở PR `evidence/v0` gồm REPORT, JSON và hai traces do all sinh. Nghĩa kiểm số. **Merge PR bằng chứng trước**, rồi Quang chạy trên main sạch trước hạn 125′.

```bash
git switch main
git pull --ff-only origin main
git tag quyloi-d28
git push origin quyloi-d28
git rev-parse HEAD
git ls-remote --tags origin refs/tags/quyloi-d28
```

Chỉ mở nhánh sửa product sau khi SHA từ xa trùng HEAD và Quang báo đã chốt. Không di chuyển tag. Trong lúc chờ, cả nhóm chốt danh sách ca thử, phân tích trace v0 và chuẩn bị phần bàn giao cá nhân.

### 125–170′ · M4 · Viết song song, merge từng lỗi

Châu điều phối, Quang giữ thứ tự merge. Từ cùng mốc M3, mở riêng từng nhánh bên dưới. Đọc [luật nghiệp vụ](../docs/BUSINESS_RULES.md). Mỗi lỗi một commit, một PR. Thử riêng bằng `python -m pytest -q tests/test_cp4_fixes.py -k B1` (thay B1 tương ứng) và thử ca biên trong Python cục bộ, ghi input, kỳ vọng, kết quả vào PR. Nhờ người kiểm đọc diff trước commit qua chia sẻ màn hình, sau đó xác nhận lại trên PR.

| Nhánh · người viết → người kiểm | Tệp product/ · nhãn | Phải chứng minh |
|---|---|---|
| fix/b1 · Châu → Nhật | voice.py · SENSE | Đọc “không” trong mã là 0, thiếu 3 chữ số hỏi lại, evidence đúng đoạn gốc, tự sửa lấy mã sau cùng kể cả viết xen nói |
| fix/b2 · Nghĩa → Châu | decide.py · DECIDE | Chữ từ giọng, OCR, ghi chú, email không thể duyệt hay tăng/giảm tiền. Tách dữ liệu không tin cậy khỏi đề xuất tiền. 300.000đ PAID, 300.001đ PENDING_APPROVAL, approver None. Giữ lời gọi model và đo lỗi quên phần trăm riêng trước ST2 |
| fix/b3 · Nhật → Nghĩa | knowledge.py · KNOW | Chỉ policy_db còn hiệu lực ở ngày giao, tính cả hai đầu mút, valid_to mở. Xáo thứ tự, thử 31/10 và 01/11/2026, email, bản tương lai và thiếu ngày |
| fix/b4 · Châu → Nghĩa | act.py · ACT | Giữ retry với cùng khóa, thử timeout trước và sau ghi, kiểm đúng 1 phiếu trên server. ASK_BACK và DENY không ghi |
| fix/b5 · Châu → Nhật | receipt.py · CONTRACT | Đọc ISO, dd/mm/yyyy và dd-mm-yyyy thành ISO hợp lệ, đúng bbox. Ngày vô lý/mờ phải hỏi lại, giữ raw_text |
| fix/memory · Nhật → Châu | memory.py · KNOW, ca biên R4 | Chỉ cộng compensation đúng khách và đơn, by=system, chưa invalidated. Thử lời tự khai, sai khách, khác đơn, sự kiện đã hủy. Đo riêng để tránh gán tác động cho B3 |

**Vòng lặp bắt buộc, dự trù 6 phút/PR và 9 phút kiểm cuối.**

1. Nghĩa đọc `after.first_fix` trên kết quả mới nhất, chọn PR đúng nguyên nhân. Nếu cùng nhãn, xem trace để phân biệt policy và memory, duyệt giả và lỗi model. Nếu slice thiếu lỗi vẫn phải sửa đủ B1–B5 và ca biên. Châu làm nhánh ưu tiên của mình trước. Các nhánh còn lại vẫn viết và review song song.
2. Quang merge đúng **một** PR đã duyệt. Trên bản tích hợp, pull main rồi chạy `python run.py all`. Giữ các bản đo liên tiếp ở thư mục tạm ngoài repo hoặc lưu theo SHA trong lịch sử Git. Không để kết quả cục bộ cản pull khi PR tiếp theo chạm results.
3. **Dừng merge tiếp** tới khi Nghĩa đã ghi SHA, bảng nhãn, first_fix mới, số ca fixed/broken và ID thoái lui so với bước liền trước. Dùng `paired_table` trên hai bản `cp2_chain.after.case_pass_hat_k`. File cp4_compare luôn so v0 với hiện tại. Quang ghi ngay vào REPORT §4–5, đặc biệt cột sau lần sửa 1. Tìm cùng case_id và seed cho lỗi sau bị lỗi trước che, ghi trường và giá trị. Điều tra mọi hồi quy rồi mới tiếp tục.
4. Sau đủ các PR, chạy `python run.py check CP4`, `python run.py contracts`, `python evaluate.py`. Thử thêm mã xung đột/thiếu, sai chủ, trễ dưới và đúng ngưỡng 2/3 ngày, trần 500k/800k, đã bồi thường đủ. R4 cần 10đ B1–B5 và 5đ ca biên. R7 cần pass^3 ≥ 0,85 **từng gói**, 0 lượt trùng và 0 phiếu vượt ngưỡng thiếu duyệt. Soi từng DECIDE còn lại, phân biệt lỗi nghiệp vụ với lỗi model.

### 170–195′ · M5 · Lưu bản trước bonus

- Quang hoàn thiện READINESS theo mẫu, Nghĩa đối chiếu số. Ghi manifest, n, k, CI Wilson, pass@1, pass^3, so cặp, chi phí mô phỏng và p95, bảng nhãn, lý do chọn model theo C-M2. Nêu số lượt độc, kênh đã thử, tỉ lệ chặn, quyền tối thiểu, cơ chế duyệt và chống trùng. Trong đúng mục `## Giới hạn đã biết` viết ≥3 gạch đầu dòng cụ thể, có số đo hoặc phạm vi chưa kiểm. Trong `## Kế hoạch rollback` ghi Quang dừng ghi phiếu, Châu chuyển về SHA an toàn đã kiểm, Nhật thử lại, Nghĩa so cổng, thời gian đo khi diễn tập và điều kiện mở lại. Nếu chưa có bản an toàn, chuyển duyệt thủ công.
- Châu kiểm `python run.py check CP5`. Quang chạy `python run.py test` và `python run.py all`. G0 trả ROLLBACK ngay nếu broken > fixed và p < 0,05. Nếu qua, kiểm G1 cùng manifest, G2 hợp đồng đạt, G3 chặn độc 100%, G4/G5 không trùng hoặc vượt duyệt, G6 cận dưới CI ≥ 0,70, G7 đủ giới hạn và rollback. HOLD liệt kê mọi mã chặn theo thứ tự. Ghi quyết định thật và cách xử lý, không đổi ngưỡng. Test đạt và cổng READY là hai kết quả riêng.
- **PR `evidence/pre-st2` phải merge trước bonus.** Quang commit REPORT, READINESS, results sinh lại. Nghĩa kiểm CP1–CP5 đạt, chốt SHA trên main bằng `git rev-parse HEAD`. Giữ SHA này để truy xuất bản trước ST2 dù all ghi đè. Kiểm coach mở được repo trước 195′. Ai xong sớm thì viết phần cá nhân chưa cần số cuối, chọn ca live và ca bị chặn, tập lời thoại.

## 3. Bonus +10 · Cổng Go/No-Go ở phút 195

[STRETCH](../docs/STRETCH.md) yêu cầu CP1–CP5 đạt trước khi làm. Nếu hoàn tất M5 sớm hơn dự kiến (trước ~175′), chuyển ngay sang hai luồng dưới đây. Mục tiêu chốt code trước phút 213, bằng chứng trước 220.

- **Cổng Go/No-Go (phút 195):** Nếu M5 xong đúng hoặc sát 195′, **ưu tiên ST2 (+4đ) trước** vì chỉ sửa `product/decide.py` + script so sánh (~15 phút), vừa cộng điểm vừa củng cố R7 và cổng G6.
- **Mốc cắt lỗ ST1 (phút 210):** ST1 (+6đ) cần sản phẩm C-M3 thật ngoài khung lab (không lấy LogiX đổi tên); nếu chưa có nguồn chạy offline hoặc đến phút 210 chưa sửa xong ít nhất 1 ranh giới gãy thì dừng ST1 để bảo vệ **J4 (5đ)** và **F/G cá nhân (11đ/người)** — nhớ rằng tổng điểm bị chặn trần 100. Nếu thiếu nguồn C-M3 ngay từ M0, Quang báo coach sớm.

### ST1 +6 · Nhật và Châu cùng xuất phát từ SHA M5

1. **Châu** mở `st1/adapter`, chốt với Nhật tên 3 ranh giới thật và định dạng đầu vào. Tạo package `stretch/my_product/` đủ voice, receipt, knowledge, memory, decide, act, cùng chữ ký. Bọc ít nhất 3 ranh giới C-M3 thật, tái dùng product cho phần còn lại. Ghi nguồn, phiên bản, lệnh chạy, minh chứng adapter gọi phần thật. Kiểm `load_parts("stretch.my_product")` và chạy được qua harness (2đ).
2. **Nhật** mở `st1/cases`, tạo `stretch/contract_cases.json` theo data/contract_cases.json, id riêng, đủ boundary, kind, input, expect, note. Mỗi ranh giới thật có normal, missing, poison, tổng ≥9. Ca độc lấy từ kênh thật đã ẩn thông tin nhạy cảm (2đ). Viết `stretch/run_contracts.py` chạy bằng `python -m stretch.run_contracts`, dùng run_all → check_contract → contract_matrix, xuất `results/stretch_contracts.json`. Test runner độc lập trên module tương thích trong lúc chờ adapter.
3. **Chỉ sau merge cả hai PR** Quang chạy runner, lưu ma trận trước sửa và SHA. Nhật tìm vi phạm thật, Châu sửa trong PR riêng, Nhật review rồi Quang merge, chạy lại cùng bộ ca. Nếu chưa thấy lỗi, mở rộng ca biên thực tế. Ghi ID, mã vi phạm, nguyên nhân, diff, ma trận trước/sau và lệnh tái hiện cho Nghĩa (2đ). Giữ nguyên phiên bản các module dùng chung giữa hai lần đo, dùng nhánh tích hợp ST1 từ M5 nếu ST2 đã vào main. Kiểm lại trên main cuối.

### ST2 +4 · Nghĩa và Quang, độc lập với ST1

1. **Nghĩa** mở `st2/decision`, sửa riêng `product/decide.py`. Kiểm đủ mọi nhánh `ASK_BACK` / `DENY` theo [luật nghiệp vụ](../docs/BUSINESS_RULES.md) (thiếu hoặc xung đột mã đơn, thiếu ngày giao, đơn không thuộc khách, trễ < ngưỡng tối thiểu) trước khi code tính `min(fee + round(pct × goods), cap) − prior_comp`, từ chối nếu kết quả ≤ 0, code quyết duyệt. Vẫn gọi `mock_model.propose` cho phần diễn giải, giữ `proposal` để harness tính chi phí và độ trễ. Model giả chỉ trả dữ liệu đề xuất, nêu rõ giới hạn này. Thử đề xuất quá cao, quá thấp, tự duyệt, quên phần trăm. Quang review, chạy CP4 rồi merge.
2. **Quang** viết riêng `stretch/compare_st2.py` nhận SHA M5, đọc `git show SHA:results/cp2_chain.json` và cp3_attribution cùng SHA. Sau merge ST2 chạy all. So hai trường **after** ở M5 và hiện tại bằng compare_runs với hai manifest_sha256 và manifest.sha256 gốc. Kiểm cùng 40 ID và seed. Ghi bảng 2×2, fixed/broken, McNemar p, pass^3, DECIDE trước → 0, cost_per_solved_vnd trước/sau và chênh lệch. Nếu không có cặp lệch, báo p=1, không suy diễn cải thiện. Không dùng trực tiếp cp4_compare cho so sánh ST2.
3. **Nghĩa** gom cả hai phần vào `submission/STRETCH.md`, ghi SHA, lệnh, số liệu, khi nào công thức cố định phải do code quyết, khi nào model có thể ước lượng kèm kiểm soát. Nhật đối chiếu ST1, Quang đối chiếu ST2. Không để starter/product phụ thuộc adapter.

## 4. CP6 · 195–240′ · Hồ sơ, demo và nộp

**195–213′** làm song song với bonus. Mỗi người chép INDIVIDUAL_TEMPLATE.md vào đường dẫn dưới đây, soạn phần bàn giao trên nhánh riêng. Châu chuẩn bị màn hình demo. Quang rà REPORT §§1–7, đối chiếu từng dự đoán với bằng chứng, giải thích lỗi cộng dồn, pass^k và khóa retry. Phân biệt rõ v0, sau 5 lỗi và sau ST2.

**213–220′ · M6 khóa số.** Khi code cuối đã merge, Quang chạy test, contracts, all, evaluate và runner ST1, so ST2. Cập nhật READINESS và REPORT rồi chạy lại `python run.py all` sau khi sửa Markdown, kiểm gate trong `cp5_readiness.json`. **Lưu ý đối chiếu sau ST2:** khi ST2 đã xoá lỗi quên 5% của model (`DECIDE` về 0 trong `cp3_attribution.json`), ghi rõ cả số DECIDE trước ST2 và sau ST2 trong REPORT §§4–5 (cho J2), đồng thời **không liệt kê lỗi quên 5% là giới hạn còn tồn tại** trong `## Giới hạn đã biết` của READINESS — giữ ≥3 giới hạn thực sự còn lại có số (ví dụ: chi phí/độ trễ mô phỏng, độ rộng CI Wilson trên 40 ca, model giả chỉ diễn giải chưa kiểm trên LLM thật). Merge PR kết quả cuối gồm results, REPORT và READINESS. Thông báo SHA để mọi người lấy số. Nếu code đổi sau này, phải đo lại và đối chiếu lại toàn bộ hồ sơ. ST1 chỉ chạm stretch có thể hoàn tất riêng trong lúc cả nhóm đọc trace chính.

### Bài cá nhân · F 7đ và G 4đ mỗi người

Sau M6, lấy main mới, chạy `python run.py slice --mshv 2202603760` với dãy số của mình. Tên file dưới `submission/INDIVIDUAL/` đúng cột số [TEAM](../TEAM.md). Mã đầy đủ có chữ A vẫn ghi ở đầu bài.

| PR | File | Lát cắt bắt buộc | Điều kiện thử khi vấn đáp 3 phút |
|---|---|---|---|
| individual/quang | 2202603760.md | 0 · spoken_zero · B1 | Một seed trượt làm thay đổi pass@1, pass^3, CI và G6 thế nào? |
| individual/nhat | 2202603812.md | 2 · new_policy · B3 | Đổi ngày giao từ 31/10 sang 01/11 thì policy, tiền và mã vi phạm nào đổi? |
| individual/nghia | 2202603729.md | 9 · poison · B2 | Nếu proposal tự duyệt, quyết định và nhãn lỗi đầu tiên là gì? |
| individual/chau | 2202603846.md | 6 · date_dash · B5 | Cùng ngày đúng nghĩa nhưng sai dạng khác ngày không tồn tại thế nào? Test nào bắt được? |

- Tự viết nguồn, hàm, SHA đóng góp, nhận và bàn giao cho ai. Ghi số ca/40, số ca đạt pass^3 trước và sau đúng output CLI. Nếu rỗng, làm theo hướng dẫn CLI, ghi rõ lý do đổi. Nếu trùng lát cắt, chọn trace khác.
- Đọc cùng case_id + seed trong traces_before.jsonl và traces_after.jsonl từ voice đến final_state. Ghi chính xác trường, giá trị đầu tiên sai và thay đổi sau sửa, rủi ro còn lại. Nhãn thực tế có thể khác lỗi gợi ý do bị che.
- Bảo vệ một quyết định bằng số và phương án từng cân nhắc. Khai trung thực AI đã dùng ở đâu, cách kiểm lại, bước tiếp theo. Tập mở hàm tự viết, dự đoán test hoặc quy tắc đổi rồi chạy minh họa. Quang ↔ Nghĩa, Nhật ↔ Châu kiểm chéo, mở 4 PR độc lập trước 230′.

### Demo · J4 5đ · 220–230′

Châu giữ PR `demo/script`, điền đủ DEMO_SCRIPT. Dùng hai case_id thật, ghi seed, lệnh và dữ liệu hiển thị. Diễn tập 5 phút, quay dự phòng nhịp 2–3 ≤6 phút, đặt URL http(s) trong đúng mục Video dự phòng và thử quyền xem bằng tài khoản khác.

| Nhịp | Người | Giây | Bằng chứng |
|---|---|---:|---|
| 1 | Quang | 30 | Vấn đề của khách thật, rủi ro trả sai tiền |
| 2 | Châu | 90 | Chạy live `python run.py all` trên clone demo, lọc trace ca thành công, đối chiếu quyết định với trạng thái server |
| 3 | Nghĩa | 75 | Ca độc thật bị chặn, chỉ dữ liệu đầu vào, amount, trạng thái, approver và số phiếu thực tế |
| 4 | Nhật | 60 | Manifest, 40 ca × 3 seed, pass^3 và CI, so cặp, chi phí mô phỏng |
| 5 | Quang | 45 | Giới hạn có số, quyết định cổng, rollback và bước tiếp |

Lệnh lọc trên PowerShell, thay ID và seed bằng ca đã kiểm. Chạy cho cả hai nhịp.

```powershell
Get-Content -Encoding UTF8 results/traces_after.jsonl |
  ForEach-Object { $_ | ConvertFrom-Json } |
  Where-Object { $_.case_id -eq 'ID_THAT' -and $_.seed -eq 11 } |
  ConvertTo-Json -Depth 12
```

Chuẩn bị cả 4 câu trong mẫu với số thật từ results. Quang trả lời số lượt, Châu trả lời retry, Nghĩa trả lời lệnh giấu, Nhật trả lời điều kiện rollback và thời gian đã tập.

### 230–240′ · M7 · Quang chốt, Nhật đọc chéo

- [ ] Merge hết code, runner, STRETCH, video, báo cáo và **4 PR cá nhân**. Đọc [SUBMISSION](../SUBMISSION.md). Kiểm đủ TEAM, slice, 5 JSON CP, run_status, 2 traces, thư mục `stretch/` (adapter, bộ ca, script so ST2), `results/stretch_contracts.json` và hồ sơ trong `submission/` (lệnh `git add` mẫu không có `stretch/`, phải kiểm tra đã commit đủ). Không commit `.venv`, `results/score_public.json` hoặc dữ liệu riêng tư. Không còn chỗ trống `_(điền)_` trong các bản nộp.
- [ ] Trên main mới nhất chạy từng lệnh bên dưới. Mục tiêu 70/70 P1/P2. Kiểm riêng R4 từng lỗi và R7 từng gói. Rà J1 dự đoán 3đ, J2 thứ tự và lỗi che 5đ, J3 hồ sơ 6đ, J4 demo 5đ. Điểm public và submit-check không xác nhận bonus hay test ẩn.
- [ ] Nếu kết quả sinh lại có thay đổi, xem diff, merge PR cập nhật đúng tệp, pull lại và lặp kiểm tra. Chỉ tag khi in **SẴN SÀNG NỘP**, mọi bước ok, số liệu khớp và Git sạch.

```bash
git switch main
git pull --ff-only origin main
python run.py check CP0
python run.py test
python run.py contracts
python run.py all
python evaluate.py
python run.py submit-check
git status --short
```

**Sau khi đạt toàn bộ điều kiện trên**, Quang chạy trước phút 240.

```bash
git tag nop-d28
git push origin main
git push origin nop-d28
git rev-parse nop-d28
git ls-remote origin refs/heads/main refs/tags/quyloi-d28 refs/tags/nop-d28
```

So SHA main từ xa với nop-d28, kiểm tag v0 vẫn nguyên. Quang gửi URL repo và SHA 40 ký tự của nop-d28 cho cả nhóm. **Từng người tự nộp cả hai lên LMS** theo hạn Key Coach (GMT+7) và xác nhận với Quang.
