# THIẾT KẾ PIPELINE, DOMAIN & GUARDRAILS (`pipeline-spec`)

> **Mục tiêu:** Xuất tệp **`docs/PIPELINE_SPEC.md`** gọn **1–2 trang (100% Polyglot)** khóa chặt **I/O Contract**, **OOAD Lite Domain States**, **1 sơ đồ DAG**, **Guardrails / Kill-Switch**, **Failure Modes** và **Mini Architecture Blueprint (trần ≤ 250–300 dòng/file)** — đủ chặt để không mất tiền/hỏng dữ liệu, đủ sạch để code ngay.

---

## Bước 1 — `Web Search First` + Deep Interview Đa Vòng & Decision Lock

> **CẤM TỰ ÁP ĐẶT:** Không tự chọn OpenAI, LangChain hay bất kỳ hãng/model/sàn nào khi người dùng chưa xác nhận *(chỉ bỏ qua phỏng vấn khi người dùng nói rõ `fast mode / tự quyết`)*.

1. **Bắt buộc `search_web` trước khi đề xuất:** Tra cứu model AI/LLM/VLM/OCR mới nhất, benchmark, bảng giá token, rate limit, SDK ổn định và tùy chọn open-weight local (Ollama/vLLM/PaddleOCR/Surya...); ghi **ngày tra cứu + nguồn** vào `docs/PIPELINE_SPEC.md`.
2. **Phỏng vấn đa vòng bằng `ask_question`** *(Soft Hook `deep-clarify` chế độ `full`, hoặc hỏi trực tiếp tới khi 0 điểm mù)*:
   - **Bài toán & Đầu vào:** Auto Trade / OCR / LLM Extraction / RAG / Data-ML; định dạng, tần suất, nguồn thật.
   - **Model Provider & Quyền riêng tư:** Hãng/model chính & fallback, có yêu cầu **Zero Data Retention (ZDR)** hay chạy local không.
   - **Đầu ra & Tác động:** Ghi DB/JSON/Excel, webhook, **gửi lệnh tiền thật**, hay có cần **Mini-UI** (hàng đợi duyệt `NEEDS_HUMAN_REVIEW` / dashboard theo dõi PnL + nút `KILL_SWITCH`) không.
   - **Ràng buộc cứng & Stack:** Latency P95, ngân sách/tài liệu, `min_confidence`, `Max Daily Loss / Drawdown`, ngôn ngữ thực thi.
3. **Decision Lock:** Tóm tắt bảng quyết định → **DỪNG chờ duyệt (`Accept`)** rồi mới viết `docs/PIPELINE_SPEC.md`.

---

## Bước 2 — Khung Bắt Buộc của `docs/PIPELINE_SPEC.md` (1–2 Trang)

### Mục 1: Mục tiêu, Chế độ Chạy & Stack
- Định nghĩa rõ `EXECUTION_MODE`:
  - *Auto Trade:* `BACKTEST` | `DRY_RUN` (mặc định, 0 gọi sàn) | `PAPER` | `LIVE` *(chặn bật `LIVE` nếu thiếu biến xác nhận tường minh)*.
  - *OCR / Extraction:* `EVAL` | `SHADOW` | `PRODUCTION`.

### Mục 2: OOAD Lite — Domain Entities, Trạng thái & I/O Contract Cứng
Khóa chặt bằng **Pydantic / Zod / JSON Schema / Struct tag** (cấm chuyền `dict`/`any` trôi nổi):
- **Domain States (*Make Illegal States Unrepresentable*):**
  - *OCR/LLM:* `RECEIVED → PREPROCESSED → EXTRACTED → AUTO_APPROVED | NEEDS_HUMAN_REVIEW | REJECTED` (cấm nhảy tắt bỏ qua `Guardrails`).
  - *Auto Trade:* `SIGNAL_GENERATED → RISK_APPROVED | RISK_REJECTED → ORDER_SUBMITTED → FILLED | PARTIAL | CANCELLED | HALTED`.
- **I/O Contract ví dụ:**
  - *OCR:* `Input { doc_id, source_uri, mime_type, sha256, received_at_utc }` → `Output { doc_id, fields: { ..., total_amount: Decimal }, confidence: 0..1, status, schema_version, prompt_version, model_id, cost_usd: Decimal, latency_ms }`.
  - *Auto Trade:* `MarketEvent { symbol, timeframe, ts_utc, open, high, low, close, volume }` *(100% `Decimal`)* → `OrderIntent { idempotency_key, strategy_id, symbol, side, order_type, qty: Decimal, limit_price, stop_loss: Decimal, created_at_utc, reason }`.

### Mục 3: Đúng 1 Sơ Đồ DAG Duy Nhất (`flowchart LR`)
```mermaid
flowchart LR
    A[Ingest<br/>Webhook / Feed / File] --> B[Preprocess<br/>Normalize UTC / Clean]
    B --> C[Pure Core<br/>Prompt vN / Signal Logic]
    C --> D{Guardrails<br/>Schema / Risk / Kill-Switch}
    D -->|Pass| E[Action / Export<br/>Order / DB / JSON]
    D -->|Low Confidence / Risk Breach| F[Fallback / Halt<br/>NEEDS_HUMAN_REVIEW / Circuit Breaker]
```

### Mục 4: Guardrails & Kill-Switch (Ghi Rõ Thông Số Cụ Thể)

| Hàng rào | Quy tắc bắt buộc |
|---|---|
| **Tiền tệ & Số học** | 100% `Decimal` / integer minor-units, **cấm `float`** |
| **Thời gian** | 100% `UTC` (`ISO-8601` / epoch ms); tiêm `now_utc` vào `core/` |
| **Outbound Resilience** | `connect/read timeout` + retry giới hạn (`exponential backoff + jitter`) + `Idempotency-Key` bền vững |
| **Confidence & Cross-Check** | Dưới `min_confidence` hoặc `sum(items) + tax != grand_total` → `NEEDS_HUMAN_REVIEW` |
| **Risk Limits & Kill-Switch** | `MAX_POSITION_SIZE`, `MAX_OPEN_ORDERS`, `MAX_DAILY_LOSS`, `MAX_DRAWDOWN_PCT`, `MAX_SLIPPAGE_BPS`, tự `HALT` khi lỗi API liên tiếp hoặc `stale_data > Xs` + cờ khẩn cấp `KILL_SWITCH=true` |

### Mục 5: Failure Modes Đặc Thù
- *Auto Trade:* Đứt WebSocket (reconnect + resync vị thế REST), Gap nến / Stale Quote (bỏ qua tín hiệu), Slippage / Partial Fill / Reject (đối soát `client_order_id`), **Look-Ahead Bias** (chỉ đọc nến đã đóng `closed_bar_ts <= t`).
- *OCR / LLM:* Ảnh mờ/xoay/nghiêng (`blur score` + EXIF/OSD), PDF scan không text layer, JSON lỗi cú pháp / ảo giác (Repair Loop max 1–2 lần → `NEEDS_HUMAN_REVIEW`), sai lệch cộng dồn tiền.

### Mục 6: Mini Architecture Blueprint (Trần ≤ 250–300 dòng/file — 100% Polyglot)
```text
<repo>/
├── docs/PIPELINE_SPEC.md        # Nguồn chân lý duy nhất (1–2 trang)
├── configs/                     # Ngưỡng confidence, risk limits, strategy params (0 secret)
├── prompts/                     # Prompt & JSON Schema tách riêng có version (<task>_v1.md)
├── datasets/
│   ├── golden/                  # 20–50 mẫu thật + expected.json hoặc tách IS/OOS
│   └── fixtures/                # Record-Replay responses (chạy test CI 0 tốn tiền API)
├── src/
│   ├── contracts/               # Domain Types, State Enums, I/O Schemas (đặt gọn dễ đọc)
│   ├── ingest/                  # Đọc file/webhook/feed, chuẩn hóa UTC
│   ├── core/                    # PURE LOGIC (0 HTTP/DB/clock trực tiếp — signal, parser, scorer)
│   ├── guardrails/              # ĐỘC LẬP: Schema check, Decimal arithmetic, Risk Manager, Kill-Switch
│   └── adapters/                # LLM/OCR/Exchange/DB Adapter (timeout + idempotency + record-replay)
├── ui/                          # (Tùy chọn) Mini-UI Review Queue / Bot Monitor (theo Quick UI Studio)
├── tests/                       # Pure Core unit, Guardrails, Look-Ahead Bias, Eval runner
└── .env.example
```

---

## Quality Gate & Cổng Duyệt (Bắt Buộc)
- [ ] `docs/PIPELINE_SPEC.md` gọn 1–2 trang, có đủ 6 mục + ngày tra cứu `search_web`.
- [ ] I/O Contract & Domain States đã khóa cứng (`Decimal`, `UTC`, 0 `any`/`dict` trôi nổi).
- [ ] Guardrails/Kill-Switch tách khỏi `src/core/`; có `prompts/` và `datasets/fixtures/` trong Blueprint.
- **Dừng chờ người dùng duyệt (`Accept`) `docs/PIPELINE_SPEC.md`**, sau đó sang **`/ai-eval-lab code-patterns`** để code sạch MVP Pipeline rồi chạy **`/ai-eval-lab eval-loop`**.
