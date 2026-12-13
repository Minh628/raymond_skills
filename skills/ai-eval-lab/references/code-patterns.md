# 6 MẪU CODE THỰC CHIẾN CHO AI, OCR & AUTO TRADE (`code-patterns`)

> Giữ hệ thống AI/Bot/OCR sạch như phần mềm sản xuất: debug deterministic < 10ms, **CI 0 tốn API**, mọi file `≤ 250–300 dòng`.

## 1. Pure Deterministic Core (`src/core/`)
- **Cấm trong `core/`:** HTTP/LLM/Sàn/DB/FS trực tiếp, `now()`/`random()` không seed, đọc `os.environ`/global mutable state.
- **Injection:** Truyền `(input_obj, config, now_utc)` → trả `(Decision | OrderIntent | ExtractionResult)` bất biến để replay ca lỗi production local trong `< 10ms`.

## 2. Prompt-as-Versioned-Asset (`prompts/`)
- Cấm hardcode prompt dài trong code. Lưu `prompts/<task>_v<N>.md` kèm header (`id`, `version`, `schema_version`, `recommended_temperature`).
- Code gọi `load_prompt(task, version)` và gắn `prompt_version` vào output + telemetry. Thử nghiệm mới → tạo `v(N+1)` so sánh qua `eval-loop`, không ghi đè bản đang chạy tốt.

## 3. Record-Replay Fixture Adapter (`src/adapters/`)
Mọi adapter ngoài cài 3 mode qua `ADAPTER_MODE`:
1. **`live`:** Gọi API thật (`connect/read timeout` + `Idempotency-Key`).
2. **`record`:** Gọi thật 1 lần, lưu `datasets/fixtures/<sha256(request)>.json` (đã lọc key & PII).
3. **`replay` (Mặc định Unit Test/CI):** Đọc từ fixture — 0 tốn tiền, 0 mạng, 0 flaky.

## 4. Structured Output + Bounded Repair Loop
1. Bật Structured Outputs / JSON Schema của provider nếu có.
2. Parse bằng validator cứng + **Cross-Check nghiệp vụ** trong `src/guardrails/` (VD `sum(items) + tax == grand_total` bằng `Decimal`).
3. Lỗi schema → **Repair Loop tối đa 1–2 lần** kèm đúng lỗi validation (cấm retry vô hạn). Vẫn lỗi hoặc `confidence < min_confidence` → trả `NEEDS_HUMAN_REVIEW` giữ nguyên bản gốc.

## 5. Telemetry 1 Dòng JSON / Run (`reports/telemetry.jsonl`)
Mỗi run ghi 1 dòng JSONL (0 secret/PII): `run_id`, `ts_utc`, `doc_or_bar_id`, `model_id`, `prompt_version`, `input_tokens`, `output_tokens`, `cost_usd` (string Decimal), `latency_ms`, `status` → tự tính `Cost/file`, `P95`, `% NEEDS_HUMAN_REVIEW`.

## 6. Mini-UI Review Queue & Kill-Switch (`ui/`, Tùy Chọn)
- **OCR/LLM:** Ảnh/PDF bên trái + form highlight field `low_confidence` bên phải + Duyệt/Từ chối (nạp thêm vào `datasets/golden/`).
- **Auto Trade:** Vị thế, PnL (`tabular-nums`), Audit Log, chế độ `DRY_RUN/PAPER/LIVE`, nút **`KILL_SWITCH`** nổi bật.
- Gọi pipeline qua API mỏng; Soft Hook `quick-ship` (`ui-studio`) nếu có; nếu chạy độc lập, tự áp dụng tách CSS tokens/component ≤ 250 dòng, dữ liệu thật 0 Lorem Ipsum, 4 trạng thái UI & Video Evidence.

## Self-Review Trước `eval-loop`
- [ ] Mọi file ≤ 300 dòng; `core/` & `guardrails/` 0 import HTTP/DB/LLM.
- [ ] Prompt tách version ở `prompts/`; adapter chạy `replay` xanh 100% khi ngắt mạng.
- [ ] Có unit test cho `Decimal`, `UTC`, `Idempotency-Key`, `Kill-Switch` & **Look-Ahead Bias** (trading).
