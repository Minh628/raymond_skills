# VÒNG LẶP ĐÁNH GIÁ & CHỐNG HỒI QUY (`eval-loop`)

> **Mục tiêu:** Quy trình **Eval-Driven Development (EDD)** thực chiến (100% Polyglot): **Baseline First → Golden Dataset / Out-of-Sample + Look-Ahead Test → Metrics Gate & Regression Diff → Paper/Shadow Soak Test**. Mọi thay đổi prompt, model hay chiến lược đều phải chứng minh bằng số liệu `Before vs After`.

---

## Bước 1 — Baseline First (Đo Mốc Trước Khi Tối Ưu)

**Quy tắc vàng:** Không bao giờ tối ưu prompt, đổi model hay thêm indicator trước khi có số đo **Baseline** trên tập mẫu thật.
1. Chạy phiên bản tối giản nhất (v0) trên tập mẫu; lưu kết quả thô vào `reports/eval_baseline.json` (kèm `ts_utc`, `git_commit`, `model_id`, `prompt_version`).
   - *(Khi tối ưu vòng sau: dùng `search_web` kiểm tra model/giá mới nếu nghẽn chi phí hoặc độ chính xác, và hỏi người dùng bằng `ask_question` trước khi đổi provider).*
2. **Error Taxonomy (Phân loại lỗi thật):** Gom 100% ca sai thành 3–5 nhóm nguyên nhân gốc (VD OCR: *lệch cột bảng 40%, ảnh xoay 25%, sai cộng tiền 20%*; Auto Trade: *nhiễu sideway 55%, phí/slippage 30%*).
3. **Khóa Test & Bảo mật:** Chạy unit test cho Guardrails, Kill-Switch, I/O Schema, Record-Replay Fixtures và Look-Ahead Bias *(Soft Hook `dev-core test-code` & `security-hunt` cho LLM/RAG nếu nhận input công khai)*.
4. **Nguyên tắc 1 biến số:** Sửa nhóm lỗi chiếm tỷ trọng lớn nhất trước; mỗi vòng chỉ đổi **1 biến số chính** (prompt HOẶC model HOẶC tham số) để biết chính xác thứ gì kéo chỉ số lên/xuống.

---

## Bước 2 — Khóa Golden Dataset (OCR/LLM) & Out-of-Sample (Auto Trade)

### 2.1. OCR / Nhận Diện Tài Liệu / LLM Extraction
- Dựng **`datasets/golden/` gồm 20–50 mẫu thật** (đã ẩn danh PII) phủ đủ ca khó: sạch, mờ, xoay 90°, nghiêng, PDF scan không text layer, đa trang, trường trống.
- Mỗi mẫu gồm `<id>.<ext>` + `<id>.expected.json` khớp 100% I/O Contract.
- **Tách tập cố định:** Không sửa `expected.json` để chiều output sai; mọi lỗi mới ngoài thực tế được thêm vào `datasets/golden/` (từ Review Queue) để khóa hồi quy vĩnh viễn.

### 2.2. AI Auto Trade / Quant Bot
- **Tách cứng thời gian:** *In-Sample (IS)* chỉ để tune; *Out-of-Sample (OOS)* khóa kín để kiểm định thật (**cấm tinh chỉnh ngược sau khi nhìn OOS**); *Walk-Forward* cuốn cửa sổ qua nhiều chế độ thị trường và tính đủ **maker/taker fee + slippage bảo thủ**.
- **Unit Test bắt buộc phát hiện Look-Ahead Bias:**
  ```python
  # Minh họa kiểm tra Look-Ahead Bias (áp dụng tương tự TS/Go/Rust/C#)
  def test_no_lookahead_bias(strategy, bars):
      cutoff = len(bars) // 2
      # Lấy tín hiệu tại mốc cutoff trên chuỗi gốc
      sig_full = strategy.compute_signals(bars)[cutoff]
      # Bóp méo toàn bộ nến tương lai sau cutoff; tín hiệu tại cutoff KHÔNG ĐƯỢC thay đổi
      mutated = bars[:cutoff + 1] + corrupt_future_bars(bars[cutoff + 1:])
      sig_mutated = strategy.compute_signals(mutated)[cutoff]
      assert sig_full == sig_mutated, "PHÁT HIỆN LOOK-AHEAD BIAS!"
  ```

---

## Bước 3 — Metrics Gate & Regression Diff (1 Lệnh Duy Nhất)

Viết 1 script eval chạy trong **1 lệnh** (`python tests/run_eval.py --baseline reports/eval_baseline.json` hoặc `npm run eval`) đọc từ `datasets/golden/` + telemetry log để in bảng `Before vs After`:

#### Mẫu Gate (OCR / LLM Extraction)
| Chỉ số | Baseline | Candidate | Delta | Ngưỡng Gate | Kết quả |
|---|---|---|---|---|---|
| **Exact Field Accuracy / F1** | 84.0% | 92.5% | +8.5% | ≥ 90.0% & không tụt | PASS |
| **JSON Schema Valid Rate** | 94.0% | 100.0% | +6.0% | 100.0% | PASS |
| **Arithmetic Check Pass** | 90.0% | 98.0% | +8.0% | ≥ 98.0% | PASS |
| **Latency P95 / Cost per file** | 3.2s / \$0.008 | 2.9s / \$0.009 | -0.3s / +\$0.001 | ≤ 5.0s / ≤ \$0.015 | PASS |

#### Mẫu Gate (Auto Trade — Out-of-Sample đã trừ phí & slippage)
| Chỉ số | Baseline | Candidate | Delta | Ngưỡng Gate | Kết quả |
|---|---|---|---|---|---|
| **Profit Factor / Sharpe** | 1.12 / 0.85 | 1.48 / 1.42 | +0.36 / +0.57 | ≥ 1.30 / ≥ 1.20 | PASS |
| **Max Drawdown (%)** | -14.2% | -7.8% | +6.4% | ≤ -10.0% | PASS |
| **Số lệnh OOS** | 120 | 115 | -5 | ≥ 50 | PASS |
| **Look-Ahead & Guardrails Tests** | PASS | PASS | — | 100% PASS | PASS |

- **No-Regression Rule:** Candidate làm tụt chỉ số tổng hoặc làm gãy ≥ 1 ca vốn đang PASS mà không có lý do chấp nhận → **BLOCK MERGE** (exit code ≠ `0`).

---

## Bước 4 — Paper / Shadow Soak Test (Trước Khi Ra Thật)

Chạy `PAPER` / `SHADOW` liên tục 24–72 giờ (hoặc 1 lô tải thực tế) kiểm đủ 5 mục:
- [ ] **Memory & Resource Stability:** RAM / file descriptor / connection không rò rỉ theo thời gian.
- [ ] **Reconnect & Recovery:** Đã thử ngắt mạng + giả lập `429`/`503` → tự backoff, reconnect sạch, không đặt lệnh/xử lý trùng nhờ `Idempotency-Key`.
- [ ] **Kill-Switch thực chiến:** Kích thử `KILL_SWITCH` & `MAX_DAILY_LOSS` trong `PAPER`/`DRY_RUN` → dừng ngay và bắn cảnh báo.
- [ ] **Audit & Telemetry Log:** Đủ `ts_utc`, `idempotency_key`, `model_id`, `prompt_version`, `cost_usd`, `status` (0 secret/PII).
- [ ] **Canary Live:** Auto Trade bắt đầu với 5–10% vốn dự kiến trước khi tăng dần.

---

## Quality Gate
- [ ] Có file Baseline + bảng `Before vs After` từ lệnh eval chạy thật (exit code `0`).
- [ ] Unit test Guardrails, Decimal, Record-Replay và Look-Ahead Bias (nếu trading) Pass 100%.
- [ ] Hoàn tất Soak Test checklist trước khi lên sản xuất.
- [ ] Chốt 1–2 dòng cuối nêu giới hạn dữ liệu eval & rủi ro thị trường/thực tế chưa mô phỏng hết.
