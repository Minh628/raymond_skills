# VÒNG LẶP ĐÁNH GIÁ & CHỐNG HỒI QUY (`eval-loop`)

> **EDD:** Baseline First → Golden / Out-of-Sample + Look-Ahead Test → Metrics Gate & Regression Diff → Paper/Shadow Soak. Mọi thay đổi phải chứng minh bằng số liệu `Before vs After`.

## Bước 1 — Baseline First & Error Taxonomy
> **Pre-Flight (`deep-clarify` `light`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`light`** tập trung làm rõ: ngưỡng Metrics Gate, ngân sách/latency trần, tập Golden/OOS thực tế và thay đổi model/provider (nếu nghẽn chi phí hoặc độ chính xác). *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock inline; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

1. Chạy bản tối giản (v0) trên tập mẫu thật → lưu `reports/eval_baseline.json` (`ts_utc`, `git_commit`, `model_id`, `prompt_version`). *(Không tự đổi provider khi chưa hỏi user).*
2. **Error Taxonomy:** Gom 100% ca sai thành 3–5 nhóm nguyên nhân gốc theo tỷ trọng.
3. Chạy unit test Guardrails, Kill-Switch, Schema, Record-Replay & Look-Ahead Bias *(Soft Hook `dev-core test-code` & `security-hunt` cho LLM/RAG công khai)*.
4. **Nguyên tắc 1 biến số:** Sửa nhóm lỗi lớn nhất trước; mỗi vòng chỉ đổi **1 biến chính** (prompt HOẶC model HOẶC tham số).

## Bước 2 — Khóa Golden Dataset & Out-of-Sample
- **OCR / LLM Extraction:** `datasets/golden/` gồm **20–50 mẫu thật** (đã ẩn danh PII) phủ đủ ca khó (sạch, mờ, xoay 90°, nghiêng, PDF scan, đa trang, trường trống), mỗi mẫu `<id>.<ext>` + `<id>.expected.json`. Cấm sửa `expected.json` chiều output sai; nạp dần lỗi thực tế từ Review Queue vào Golden.
- **Auto Trade:** Tách cứng *In-Sample (IS)* để tune vs *Out-of-Sample (OOS)* khóa kín (cấm tune ngược sau khi xem OOS) + *Walk-Forward* tính đủ **maker/taker fee + slippage bảo thủ**.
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

## Bước 3 — Metrics Gate & Regression Diff (1 Lệnh)
Viết 1 script eval (`python tests/run_eval.py --baseline reports/eval_baseline.json` / `npm run eval`) in bảng `Before vs After` theo đúng cột:
`Chỉ số | Baseline | Candidate | Delta | Ngưỡng Gate | Kết quả`
- **OCR/LLM Gate mẫu:** Exact Field Acc/F1 (`≥ 90%`, không tụt) | JSON Schema Valid (`100%`) | Arithmetic Check (`≥ 98%`) | Latency P95 & Cost/file trong trần.
- **Auto Trade Gate mẫu (OOS sau phí/slippage):** Profit Factor (`≥ 1.30`) / Sharpe (`≥ 1.20`) | Max Drawdown (`≤ ngưỡng`) | Số lệnh OOS (`≥ 50`) | Look-Ahead & Guardrails (`100% PASS`).
- **No-Regression Rule:** Tụt chỉ số tổng hoặc làm gãy ca vốn PASS không có lý do chấp nhận → **BLOCK MERGE** (exit code ≠ `0`).

## Bước 4 — Paper / Shadow Soak Test (24–72h hoặc 1 Lô Tải Thật)
- [ ] **Resource Stability:** Không rò RAM / FD / connection.
- [ ] **Reconnect & Idempotency:** Giả lập mất mạng + `429`/`503` → backoff, reconnect sạch, không xử lý/đặt lệnh trùng.
- [ ] **Kill-Switch thực chiến:** Kích thử `KILL_SWITCH` & `MAX_DAILY_LOSS` trong `PAPER`/`DRY_RUN` → dừng ngay & cảnh báo.
- [ ] **Telemetry & Canary:** Log đủ `ts_utc`, `idempotency_key`, `model_id`, `prompt_version`, `cost_usd`, `status` (0 PII/secret); Auto Trade lên LIVE với **5–10% vốn** trước.

## Quality Gate
- [ ] Có `eval_baseline.json` + bảng `Before vs After` từ lệnh eval chạy thật (exit `0`) + 100% unit test Guardrails/Decimal/Record-Replay/Look-Ahead.
- [ ] Qua Soak Checklist; chốt 1–2 dòng giới hạn dữ liệu eval & rủi ro môi trường thật.
