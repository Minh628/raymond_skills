# THIẾT KẾ PIPELINE, DOMAIN & GUARDRAILS (`pipeline-spec`)

> Xuất **`docs/PIPELINE_SPEC.md`** gọn **1–2 trang** (Polyglot) khóa I/O Contract, Domain States, 1 DAG, Guardrails/Kill-Switch, Failure Modes & Blueprint (`≤ 250–300 dòng/file`).

## Bước 1 — `Web Search First` + Deep Interview & Decision Lock
> **Pre-Flight (`deep-clarify` `full`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`full`** tập trung làm rõ: bài toán & nguồn đầu vào thật, model chính/fallback & ZDR/local (cấm tự áp đặt OpenAI/LangChain hay hãng/model/sàn), tác động đầu ra (DB/Excel/webhook/tiền thật/Mini-UI `NEEDS_HUMAN_REVIEW` hoặc `KILL_SWITCH`), và ràng buộc cứng (P95, budget/file, `min_confidence`, `Max Daily Loss/Drawdown`, stack). *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

1. **`search_web` bắt buộc:** Tra model LLM/VLM/OCR mới nhất, benchmark, giá token, rate limit, SDK ổn định, open-weight local (Ollama/vLLM/PaddleOCR/Surya...); ghi **ngày tra cứu + nguồn**.
2. **Decision Lock:** In bảng chốt → **DỪNG chờ `Accept`** rồi mới viết `docs/PIPELINE_SPEC.md`.

## Bước 2 — Khung Bắt Buộc `docs/PIPELINE_SPEC.md` (6 Mục)

1. **Mục tiêu, Stack & `EXECUTION_MODE`:**
   - *Auto Trade:* `BACKTEST | DRY_RUN (mặc định, 0 gọi sàn) | PAPER | LIVE` *(chặn bật `LIVE` nếu thiếu cờ xác nhận tường minh)*.
   - *OCR/LLM:* `EVAL | SHADOW | PRODUCTION`.
2. **OOAD Lite — Domain States & I/O Contract Cứng** *(Pydantic/Zod/JSON Schema/Struct — cấm `dict`/`any` trôi nổi)*:
   - *OCR:* `RECEIVED → PREPROCESSED → EXTRACTED → AUTO_APPROVED | NEEDS_HUMAN_REVIEW | REJECTED`. Contract: `Input{doc_id, source_uri, mime_type, sha256, received_at_utc}` → `Output{doc_id, fields{..., total_amount: Decimal}, confidence, status, schema_version, prompt_version, model_id, cost_usd: Decimal, latency_ms}`.
   - *Auto Trade:* `SIGNAL_GENERATED → RISK_APPROVED | RISK_REJECTED → ORDER_SUBMITTED → FILLED | PARTIAL | CANCELLED | HALTED`. Contract: `MarketEvent{symbol, timeframe, ts_utc, o/h/l/c/v: Decimal}` → `OrderIntent{idempotency_key, strategy_id, symbol, side, order_type, qty: Decimal, limit_price, stop_loss: Decimal, created_at_utc, reason}`.
3. **Đúng 1 Sơ Đồ DAG Duy Nhất (`flowchart LR`):**
```mermaid
flowchart LR
    A[Ingest<br/>Webhook / Feed / File] --> B[Preprocess<br/>Normalize UTC / Clean]
    B --> C[Pure Core<br/>Prompt vN / Signal Logic]
    C --> D{Guardrails<br/>Schema / Risk / Kill-Switch}
    D -->|Pass| E[Action / Export<br/>Order / DB / JSON]
    D -->|Low Confidence / Risk Breach| F[Fallback / Halt<br/>NEEDS_HUMAN_REVIEW / Circuit Breaker]
```
4. **Guardrails & Kill-Switch (thông số cụ thể):**
   - Tiền/số lượng: `Decimal`/minor-units (cấm `float`). Thời gian: `ISO-8601 UTC` (tiêm `now_utc`).
   - Outbound: `connect/read timeout` + backoff/jitter giới hạn + `Idempotency-Key`.
   - OCR: `< min_confidence` hoặc `sum(items) + tax != grand_total` → `NEEDS_HUMAN_REVIEW`.
   - Trade: `MAX_POSITION_SIZE`, `MAX_OPEN_ORDERS`, `MAX_DAILY_LOSS`, `MAX_DRAWDOWN_PCT`, `MAX_SLIPPAGE_BPS`, tự `HALT` khi lỗi API liên tiếp hoặc `stale_data > Xs` + `KILL_SWITCH=true`.
5. **Failure Modes Đặc Thù:**
   - *Trade:* Đứt WS (reconnect + resync REST), gap/stale quote (bỏ tín hiệu), partial fill/reject (đối soát `client_order_id`), **Look-Ahead Bias** (chỉ đọc `closed_bar_ts <= t`).
   - *OCR/LLM:* Ảnh mờ/xoay (blur/EXIF/OSD), PDF không text layer, JSON lỗi/ảo giác (Repair Loop max 1–2 lần → `NEEDS_HUMAN_REVIEW`), sai tổng tiền.
6. **Mini Architecture Blueprint (`≤ 250–300 dòng/file`):**
   `docs/PIPELINE_SPEC.md` | `configs/` (0 secret) | `prompts/` (`<task>_v1.md`) | `datasets/{golden,fixtures}/` | `src/{contracts,ingest,core,guardrails,adapters}/` | `ui/` *(tùy chọn)* | `tests/` | `.env.example`.

## Quality Gate
- [ ] `docs/PIPELINE_SPEC.md` 1–2 trang, đủ 6 mục + ngày/nguồn `search_web`; khóa `Decimal`/`UTC`/Guardrails tách rời.
- **Dừng chờ `Accept`**, sau đó sang `/ai-eval-lab code-patterns` → `/ai-eval-lab eval-loop`.
