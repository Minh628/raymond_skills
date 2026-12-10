# VÒNG LẶP ĐÁNH GIÁ & CHỐNG HỒI QUY (`eval-loop`)

> **Mục tiêu:** Thay thế bộ test UI truyền thống bằng quy trình **Eval-Driven Development (EDD)** thực chiến (100% Polyglot): **Baseline First → Golden Dataset / Out-of-Sample + Look-Ahead Test → Metrics Gate & Regression Diff → Paper/Shadow Soak Test**. Mọi thay đổi prompt, model, rule hay chiến lược đều phải chứng minh bằng số liệu `Before vs After`.

---

## 1. Bước 1 — Baseline First (Đo mốc trước khi tối ưu)

**Quy tắc vàng:** Không bao giờ tối ưu prompt, đổi model hay thêm chỉ báo kỹ thuật trước khi có số đo **Baseline** trên tập mẫu thật.

1. Chạy phiên bản đơn giản nhất (v0) của pipeline trên tập dữ liệu mẫu.
   - *(Lưu ý trước khi tối ưu model/prompt ở vòng sau: dùng `search_web` kiểm tra model mới hoặc bản cập nhật pricing/context window nếu bài toán bị nghẽn chi phí/độ chính xác, rồi hỏi người dùng qua `ask_question` trước khi đổi provider.)*
2. Lưu toàn bộ kết quả thô vào `reports/eval_baseline.json` (kèm timestamp UTC, git commit hash, phiên bản model/config).
3. **Phân loại lỗi thật (Error Taxonomy):** Gom nhóm 100% ca sai thành 3–5 nguyên nhân gốc (VD OCR: *lỗi bảng bị lệch cột 40%, ảnh xoay 25%, sai tổng tiền 20%*; Auto Trade: *nhiễu thị trường đi ngang 55%, phí/slippage ăn hết lợi nhuận 30%*).
4. **Khóa Test & Bảo mật (`test-code` + `security-hunt`):** Chạy `/dev-core test-code` khóa toàn bộ unit test của Guardrails, Kill-Switch, I/O Schema và Look-Ahead Bias; nếu pipeline mở cho dữ liệu người dùng ngoài (LLM/RAG), chạy kiểm tra Prompt Injection / Data Exfiltration qua `/security-hunt` (`hunt-llm-ai`, `hunt-rag-vector`).
5. **Nguyên tắc ưu tiên (`ponytail.md`):** Chỉ sửa nhóm lỗi chiếm tỷ trọng lớn nhất trước, mỗi vòng đổi **1 biến số chính** để biết chính xác thứ gì giúp chỉ số tăng hay giảm.

---

## 2. Bước 2 — Khóa Golden Dataset (OCR/LLM) & Out-of-Sample (Auto Trade)

### 2.1. Dành cho OCR / Nhận diện tài liệu / LLM Extraction
- Xây dựng **`datasets/golden/` gồm 20–50 tài liệu thật** (đã ẩn danh PII nếu cần) phủ đủ các ca khó: sạch, mờ, xoay 90°, chụp nghiêng, PDF scan không có text layer, nhiều trang, trường rỗng/thiếu.
- Mỗi mẫu có cặp `<id>.<ext>` + `<id>.expected.json` khớp 100% I/O Contract trong `docs/PIPELINE_SPEC.md`.
- **Tách tập cố định:** Không được sửa `expected.json` để "chiều" theo output sai của model; khi gặp lỗi mới ngoài đời thật, bổ sung mẫu đó vào `datasets/golden/` để khóa hồi quy vĩnh viễn.

### 2.2. Dành cho AI Auto Trade / Quant Bot
- **Tách cứng thời gian (Cấm rò rỉ tương lai):**
  - *In-Sample (IS — Train/Tune):* Chỉ dùng để phát triển và tinh chỉnh tham số.
  - *Out-of-Sample (OOS — Holdout):* Khóa kín, chỉ chạy để kiểm định thật — **cấm tinh chỉnh ngược sau khi xem OOS**.
  - *Walk-Forward:* Cuốn cửa sổ thời gian (VD: train 6 tháng → test 1 tháng kế tiếp, lặp qua nhiều chu kỳ tăng/giảm/đi ngang) và bắt buộc tính đủ **phí sàn (maker/taker fee) + slippage bảo thủ**.
- **Bắt buộc có Unit Test tự động phát hiện Look-Ahead Bias:**
  Chạy tín hiệu tại mốc thời gian $t$ trên 2 chuỗi dữ liệu: chuỗi gốc $D[0..N]$ và chuỗi bị **bóp méo/cắt cụt mọi nến sau $t$** ($D'[0..t]$ + dữ liệu nhiễu ở $t+1..N$). Nếu `signal(D, t) != signal(D', t)` → **FAIL NGAY LẬP TỨC** (chiến lược đã nhìn trộm tương lai!).

  ```python
  # Minh họa kiểm tra Look-Ahead Bias (áp dụng tương tự cho TS/Go/Rust/C#)
  def test_no_lookahead_bias(strategy, bars):
      cutoff = len(bars) // 2
      # Chạy chiến lược trên toàn bộ chuỗi và lấy tín hiệu tại đúng mốc cutoff
      sig_full = strategy.compute_signals(bars)[cutoff]
      # Xáo trộn toàn bộ dữ liệu tương lai sau cutoff; tín hiệu tại cutoff KHÔNG ĐƯỢC đổi
      mutated = bars[:cutoff + 1] + corrupt_future_bars(bars[cutoff + 1:])
      sig_mutated = strategy.compute_signals(mutated)[cutoff]
      assert sig_full == sig_mutated, "PHÁT HIỆN LOOK-AHEAD BIAS: tín hiệu phụ thuộc dữ liệu tương lai!"
  ```

---

## 3. Bước 3 — Metrics Gate & Regression Diff (1 Lệnh Duy Nhất)

Viết 1 script eval chạy trong **1 lệnh** (VD: `python tests/run_eval.py --baseline reports/eval_baseline.json` hoặc `npm run eval`) tự động:
1. Chạy pipeline trên toàn bộ Golden Dataset / OOS Backtest.
2. So sánh với mốc trước đó (`Before vs After`) và in bảng Diff rõ ràng:

#### Mẫu bảng Regression Diff (OCR / LLM Extraction)
| Chỉ số | Baseline (Before) | Candidate (After) | Delta | Ngưỡng Gate | Kết quả |
|---|---|---|---|---|---|
| **Exact Field Accuracy / F1** | 84.0% | 92.5% | +8.5% | ≥ 90.0% & không tụt | PASS |
| **JSON Schema Valid Rate** | 94.0% | 100.0% | +6.0% | 100.0% | PASS |
| **Arithmetic Check Pass** | 90.0% | 98.0% | +8.0% | ≥ 98.0% | PASS |
| **Latency P95 (s/file)** | 3.2s | 2.9s | -0.3s | ≤ 5.0s | PASS |
| **Cost / file (USD)** | \$0.008 | \$0.009 | +\$0.001 | ≤ \$0.015 | PASS |

#### Mẫu bảng Regression Diff (Auto Trade / Bot — Tập Out-of-Sample)
| Chỉ số (đã trừ phí + slippage) | Baseline (Before) | Candidate (After) | Delta | Ngưỡng Gate | Kết quả |
|---|---|---|---|---|---|
| **Profit Factor** | 1.12 | 1.48 | +0.36 | ≥ 1.30 | PASS |
| **Max Drawdown (%)** | -14.2% | -7.8% | +6.4% | ≤ -10.0% | PASS |
| **Sharpe / Sortino** | 0.85 | 1.42 | +0.57 | ≥ 1.20 | PASS |
| **Số lệnh OOS (độ tin cậy mẫu)** | 120 | 115 | -5 | ≥ 50 | PASS |
| **Look-Ahead & Guardrails Tests** | PASS | PASS | — | 100% PASS | PASS |

- **Luật chặn Merge (No-Regression Rule):** Nếu Candidate sửa được 2 ca lỗi mới nhưng làm **tụt chỉ số tổng** hoặc **làm gãy ≥ 1 ca vốn đang PASS** mà không có lý do chấp nhận được → **BLOCK MERGE** (trả exit code khác `0`).

---

## 4. Bước 4 — Paper / Shadow Soak Test (Trước Khi Chạy Thật)

Trước khi bật `LIVE` (Auto Trade) hoặc tự động ghi dữ liệu sản xuất (OCR/LLM), bắt buộc chạy **Soak Test** (không tiền thật / shadow mode ghi log song song) tối thiểu 24–72 giờ (hoặc xử lý liên tục 1 lô tải thực tế) và xác minh checklist:

- [ ] **Memory & Resource Stability:** RAM / file descriptor / số kết nối không tăng đều theo thời gian (0 memory leak).
- [ ] **Reconnect & Recovery:** Đã thử ngắt mạng / giả lập API trả `429 Rate Limit` / `503` → hệ thống tự backoff, reconnect sạch và không đặt lệnh / xử lý trùng nhờ `Idempotency-Key`.
- [ ] **Kill-Switch thực chiến:** Đã kích thử `KILL_SWITCH` và ngưỡng `MAX_DAILY_LOSS` trong môi trường `PAPER`/`DRY_RUN` → hệ thống dừng ngay lập tức và gửi cảnh báo đúng kênh.
- [ ] **Đối soát Audit Log:** Mọi quyết định (`AUTO_APPROVED`, `NEEDS_HUMAN_REVIEW`, `ORDER_SENT`, `RISK_BLOCKED`) đều ghi log có cấu trúc kèm `ts_utc`, `idempotency_key`, `model/strategy_version` và lý do.
- [ ] **Chuyển `LIVE` từng nấc (Canary):** Với Auto Trade, bắt đầu với **5–10% vốn dự kiến** trước khi nâng quy mô.

---

## 5. Anti-Patterns (Cấm tuyệt đối)

- **Tối ưu trên 2–3 ví dụ thủ công (Cherry-picking):** Không có bộ Golden 20–50 mẫu hoặc không có OOS.
- **Quên phí & slippage trong Backtest:** Chiến lược lãi đẹp trên giấy nhưng lỗ nặng khi chạy thật.
- **Bỏ qua Soak Test nhảy thẳng vào `LIVE`:** Một lỗi reconnect hoặc lặp vòng đặt lệnh có thể đốt sạch tài khoản trong vài phút.
- **Không lưu lịch sử Baseline:** Sửa tới vòng thứ 5 không biết bản hiện tại tốt hơn hay tệ hơn bản gốc v0.

## 6. Quality Gate (Trước khi chốt vòng Eval)

- [ ] Đã có file số liệu Baseline và bảng `Before vs After` từ lệnh eval chạy thật (exit code `0`).
- [ ] Có unit test tự động khóa **Guardrails**, **Decimal math** và **Look-Ahead Bias** (nếu là Auto Trade).
- [ ] Không có ca hồi quy bị che giấu; mọi ca fail còn lại đều ghi rõ nguyên nhân và nằm trong kế hoạch vòng sau (hoặc đẩy sang `NEEDS_HUMAN_REVIEW`).
- [ ] Đã hoàn tất checklist **Paper / Shadow Soak Test** trước khi ra môi trường thật.
- [ ] Kết thúc báo cáo bằng 1–2 dòng theo `ponytail.md` nêu rõ giới hạn tập dữ liệu eval hiện tại và rủi ro thị trường/môi trường thật chưa thể mô phỏng hết.
