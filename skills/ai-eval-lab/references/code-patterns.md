# MẪU CODE THỰC CHIẾN CHO AI, OCR & AUTO TRADE (`code-patterns`)

> **Mục tiêu:** Cung cấp **6 mẫu kiến trúc code thực chiến** để hệ thống AI/Bot/OCR không bị rối như script thí nghiệm — dễ debug deterministic trong 0.1 giây, **test CI 0 tốn tiền API**, dễ thay model/prompt và giữ mọi file **≤ 250–300 dòng**.

---

## 1. Pure Deterministic Core (Tách Lõi Logic Khỏi Mọi Side-Effect)

Mọi file trong `src/core/` (hàm tính tín hiệu, bộ ghép dòng bảng OCR, bộ chấm điểm confidence, tính phí/PnL) **TUYỆT ĐỐI KHÔNG**:
- Gọi HTTP/LLM/Sàn giao dịch/DB/File system trực tiếp.
- Gọi `datetime.now()` / `Date.now()` / `random()` không có seed.
- Đọc trực tiếp `os.environ` hay global mutable state.

**Cách làm chuẩn (Injection):** Truyền `(input_domain_object, config, now_utc)` vào hàm thuần túy → trả về `(Decision | OrderIntent | ExtractionResult)` bất biến.
→ *Lợi ích:* Re-run chính xác 1 ca lỗi ngoài production ngay trên máy local trong **< 10ms** không cần mạng hay sàn test.

---

## 2. Prompt-as-Versioned-Asset (Cấm Hardcode Prompt Trong File Code)

Tuyệt đối **KHÔNG** nhét chuỗi system prompt 80–150 dòng trực tiếp trong `extractor.py` hay `agent.ts`:
- Đặt mỗi prompt ở `prompts/<task>_v<N>.md` (hoặc `.yaml`) kèm header metadata:
  ```yaml
  id: invoice_extract
  version: v1.2
  schema_version: "2026-01"
  recommended_temperature: 0
  ```
- Code chỉ gọi `load_prompt("invoice_extract", "v1.2")` và gắn `prompt_version` vào mọi bản ghi kết quả + log telemetry.
- Khi muốn thử nghiệm prompt mới → tạo `v1.3`, chạy `eval-loop` so sánh `v1.2 vs v1.3`, **không sửa đè bản đang chạy tốt**.

---

## 3. Record-Replay Fixture Adapter (Chạy Test & Debug 0 Tốn Tiền API)

Mọi adapter gọi dịch vụ ngoài (`src/adapters/llm.*`, `ocr.*`, `exchange.*`) đều cài interface tối giản với 3 mode qua biến cấu hình `ADAPTER_MODE`:
1. **`live`:** Gọi API thật (có `connect/read timeout` + `Idempotency-Key`).
2. **`record`:** Gọi API thật 1 lần và tự lưu cặp `datasets/fixtures/<sha256(request)>.json` (đã xóa API key & PII).
3. **`replay` (Mặc định trong Unit Test & CI):** Đọc thẳng từ `datasets/fixtures/<sha256>.json` — **0 tốn tiền token, 0 phụ thuộc mạng, 0 flaky, tốc độ 100x**.

---

## 4. Structured Output + Bounded Repair Loop (Chống Ảo Giác & Treo Vòng Lặp)

Khi nhận dữ liệu JSON/Struct từ LLM/VLM:
1. Bật chế độ **Structured Outputs / JSON Schema** của provider nếu hỗ trợ.
2. Parse bằng validator cứng (Pydantic / Zod / JSON Schema) + chạy **Cross-Check nghiệp vụ** trong `src/guardrails/` (VD: `sum(line_items) + tax == grand_total` bằng `Decimal`).
3. Nếu lỗi cú pháp hoặc lệch schema → chỉ cho phép **Repair Loop tối đa 1–2 lần** (gửi kèm đúng thông báo lỗi validation cụ thể, **cấm retry vô hạn**).
4. Vẫn thất bại hoặc `confidence < min_confidence` → trả trạng thái **`NEEDS_HUMAN_REVIEW`** kèm lý do lỗi rõ ràng, giữ nguyên bản gốc cho người kiểm duyệt.

---

## 5. Cost, Token & Latency Telemetry (1 Dòng JSON / Run)

Mọi lần chạy pipeline ghi đúng **1 dòng structured JSON log** (JSONL tại `reports/telemetry.jsonl` hoặc logger chuẩn, **0 chứa secret/PII**):
```json
{
  "run_id": "req_01J...",
  "ts_utc": "2026-12-11T10:00:00Z",
  "doc_or_bar_id": "inv_042",
  "model_id": "provider/model-name",
  "prompt_version": "v1.2",
  "input_tokens": 1240,
  "output_tokens": 310,
  "cost_usd": "0.0042",
  "latency_ms": 1820,
  "status": "AUTO_APPROVED"
}
```
→ Giúp `eval-loop` tự tính ngay `Cost / file`, `Latency P95` và tỷ lệ `NEEDS_HUMAN_REVIEW` mà không phải cộng tay.

---

## 6. Mini-UI Review Queue & Kill-Switch Monitor (Tùy Chọn Khi Cần Con Người Kiểm Soát)

Khi hệ thống AI/Bot cần giao diện nhỏ (`1–3 màn hình`) để:
- **OCR / LLM:** Con người duyệt & sửa nhanh các bản ghi `NEEDS_HUMAN_REVIEW` (xem ảnh/PDF bên trái + form kết quả highlight field `low_confidence` bên phải + nút Duyệt/Từ chối → tự bổ sung vào `datasets/golden/`).
- **Auto Trade:** Xem vị thế hiện tại, đường cong PnL (`tabular-nums`), nhật ký lệnh từ Audit Log, trạng thái `DRY_RUN`/`PAPER`/`LIVE` và **nút `KILL_SWITCH` khẩn cấp** nổi bật.

**Chuẩn dựng Mini-UI:**
- Đặt gọn trong `ui/` giao tiếp với pipeline qua API mỏng (không nhét logic AI vào UI).
- *(Soft Hook)* Áp dụng **Quick UI Studio 4 bước** (tách CSS `tokens.css`/component ≤ 250 dòng, dữ liệu mẫu thật, đủ 4 trạng thái `Loading`/`Empty`/`Error`/`Success`, Responsive, và **bắt buộc quay Video Evidence** cho luồng duyệt/Kill-Switch).

---

## Self-Review Checklist Trước Khi Sang `eval-loop`
- [ ] Không có file nào > 300 dòng; `src/core/` và `src/guardrails/` 0 import HTTP/DB/LLM client.
- [ ] Prompt nằm ở `prompts/` có version; không hardcode chuỗi prompt dài trong code.
- [ ] Adapter hỗ trợ `replay` từ `datasets/fixtures/` để toàn bộ unit test chạy xanh khi ngắt mạng.
- [ ] Đã khóa unit test cho `Decimal`, `UTC`, `Idempotency-Key`, `Kill-Switch` và **Look-Ahead Bias** (nếu trading).
