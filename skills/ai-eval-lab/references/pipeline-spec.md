# THIẾT KẾ PIPELINE & GUARDRAILS (`pipeline-spec`)

> **Mục tiêu:** Xuất tài liệu **`docs/PIPELINE_SPEC.md`** dài gọn **1–2 trang (100% Polyglot)** khóa chặt **I/O Contract**, **1 sơ đồ DAG duy nhất**, **Guardrails / Kill-Switch**, **Failure Modes đặc thù** và **cấu trúc thư mục tối giản** — đủ chặt để không mất tiền/hỏng dữ liệu, đủ gọn để bắt tay vào dựng Baseline ngay.

---

## 1. Bước 1 — `Web Search First` + Deep Interview Đa Vòng (`ask_question`) & Decision Lock

> **LUẬT CẤM TỰ ÁP ĐẶT:** Tuyệt đối **KHÔNG** tự mặc định OpenAI, LangChain hay bất kỳ hãng/model/sàn nào khi người dùng chưa xác nhận *(chỉ bỏ qua phỏng vấn khi người dùng nói rõ `fast mode / tự quyết`)*.

1. **Bắt buộc `search_web` trước khi đề xuất:** Tra cứu mô hình AI/LLM/VLM/OCR mới nhất, benchmark độ chính xác, bảng giá input/output token, giới hạn rate limit, SDK ổn định và tùy chọn open-weight chạy local (Ollama/vLLM/PaddleOCR/Surya...) tại thời điểm hiện tại; ghi rõ **ngày tra cứu & nguồn** vào `docs/PIPELINE_SPEC.md`.
2. **Phỏng vấn đa vòng bằng tool `ask_question`** (không giới hạn 1 lượt — hỏi từng nhóm chủ đề cho tới khi 0 còn giả định ngầm, mỗi câu có `(Recommended)`):
   - **Nhóm bài toán & Mục tiêu:** AI Auto Trade / Quant Bot, Nhận diện tài liệu (OCR / VLM / LLM Extraction), RAG/Agentic Pipeline, hay Data/ML Pipeline?
   - **Đầu vào thực tế:** Định dạng, tần suất, nguồn (PDF scan/ảnh điện thoại/webhook, hay WebSocket nến/orderbook/REST sàn)?
   - **Chọn Model / AI Provider & Quyền riêng tư dữ liệu:** Chọn hãng/model nào (Gemini, Claude, OpenAI, DeepSeek, Groq, Local open-weight, OCR engine chuyên dụng, hay Hybrid/Multi-Provider Fallback)? Có yêu cầu **Zero Data Retention (ZDR)** / dữ liệu nhạy cảm không được gửi ra cloud ngoài không?
   - **Đầu ra & Tác động:** Ghi DB/JSON/Excel, gọi webhook, hay **gửi lệnh tiền thật lên sàn**?
   - **Ràng buộc cứng & Guardrails:** Độ trễ tối đa (Latency P95), chi phí tối đa/tài liệu hoặc ngân sách tháng, ngưỡng `min_confidence`, mức lỗ tối đa (Max Daily Loss / Drawdown), và Tech Stack thực tế (Python, TS/Node, Go, Rust, C#...).
3. **Cổng Khóa Quyết Định (Decision Lock):** Tóm tắt bảng quyết định (Bài toán, Model/Provider chính & fallback, Privacy/Budget, Guardrails/Kill-Switch, Stack) → **DỪNG chờ người dùng duyệt (`Accept`)** rồi mới viết `docs/PIPELINE_SPEC.md`.

---

## 2. Bước 2 — Khung Bắt Buộc của `docs/PIPELINE_SPEC.md` (1–2 trang)

### Mục 1: Mục tiêu, Chế độ chạy & Tech Stack
- Mô tả 2–3 dòng mục tiêu cốt lõi và định nghĩa rõ các chế độ chạy (`EXECUTION_MODE`):
  - Với Auto Trade: `BACKTEST` | `DRY_RUN` (giả lập không gọi sàn) | `PAPER` (testnet/paper account) | `LIVE` *(bắt buộc mặc định là `DRY_RUN`, cấm bật `LIVE` nếu thiếu biến xác nhận tường minh)*.
  - Với OCR / Extraction: `EVAL` | `SHADOW` | `PRODUCTION`.

### Mục 2: I/O Contract Cứng (Bắt buộc khóa Schema)
Định nghĩa chính xác cấu trúc đầu vào và đầu ra bằng **Pydantic (Python) / Zod (TypeScript) / JSON Schema / Struct tag (Go/Rust)** — tuyệt đối không chuyền `dict`/`any` trôi nổi giữa các tầng.

- **Ví dụ OCR / Trích xuất hóa đơn (JSON Schema / Pydantic / Zod):**
  - `Input`: `{ doc_id, source_uri, mime_type, sha256, received_at_utc }`
  - `Output`: `{ doc_id, fields: { invoice_no, issue_date_utc, total_amount: Decimal, currency }, confidence: 0..1, status: "AUTO_APPROVED" | "NEEDS_HUMAN_REVIEW" | "REJECTED", schema_version, model_id, cost_usd: Decimal, latency_ms }`
- **Ví dụ Auto Trade / Signal Engine:**
  - `Input (MarketEvent)`: `{ symbol, timeframe, ts_utc, open, high, low, close, volume }` *(toàn bộ giá/khối lượng là `Decimal` hoặc string số nguyên xác định, không `float`)*
  - `Output (OrderIntent)`: `{ idempotency_key, strategy_id, symbol, side: "BUY"|"SELL", order_type, qty: Decimal, limit_price: Decimal|null, stop_loss: Decimal, created_at_utc, reason }`

### Mục 3: Đúng 1 Sơ đồ DAG Duy Nhất (Mermaid `flowchart LR`)
Không vẽ BFD/UseCase/Sequence rườm rà — chỉ dùng **1 sơ đồ DAG duy nhất** thể hiện luồng dữ liệu & cổng kiểm duyệt:

```mermaid
flowchart LR
    A[Ingest<br/>Webhook / Feed / File] --> B[Preprocess<br/>Clean / Deskew / Normalize UTC]
    B --> C[Core Engine<br/>AI / LLM / OCR / Signal]
    C --> D{Guardrails<br/>Schema / Risk / Kill-Switch}
    D -->|Pass| E[Action / Export<br/>Order / DB / JSON]
    D -->|Low Confidence / Risk Breach| F[Fallback / Halt<br/>NEEDS_HUMAN_REVIEW / Circuit Breaker]
```

### Mục 4: Guardrails & Kill-Switch Bắt Buộc (Low Degrees of Freedom)
Mọi dự án trong `ai-eval-lab` phải ghi rõ giá trị cụ thể cho từng hàng rào áp dụng:

| Hàng rào | Quy tắc bắt buộc | Áp dụng |
|---|---|---|
| **Độ chính xác tiền tệ** | 100% dùng `Decimal` (hoặc integer minor-units), **cấm tuyệt đối `float`** khi tính tiền/PnL/thuế | Mọi dự án có tiền |
| **Thời gian chuẩn** | 100% `UTC` (`ISO-8601` hoặc epoch ms); chống lệch múi giờ server/sàn | Mọi dự án |
| **Outbound Timeout** | Mọi gọi HTTP/LLM/OCR/Exchange bắt buộc có `connect_timeout` & `read_timeout` tường minh + retry có giới hạn (`exponential backoff + jitter`) | Mọi dự án |
| **Idempotency-Key** | Khóa chống xử lý/đặt lệnh trùng (`hash(strategy_id, symbol, bar_ts_utc, side)` hoặc `sha256(file)`) lưu bền vững trước khi gửi tác động ngoài | Mọi dự án |
| **Confidence Fallback** | Ngưỡng `min_confidence` rõ ràng (VD `< 0.85` hoặc tổng thành tiền ≠ tổng dòng hàng) → tự động đẩy sang `NEEDS_HUMAN_REVIEW`, không auto-commit | OCR / Tài liệu / LLM |
| **Risk Limits** | Khóa cứng ở tầng `guardrails/`: `MAX_POSITION_SIZE`, `MAX_OPEN_ORDERS`, `MAX_DAILY_LOSS`, `MAX_DRAWDOWN_PCT`, `MAX_SLIPPAGE_BPS` | Auto Trade / Bot |
| **Circuit Breaker (Kill-Switch)** | Tự động **ngắt giao dịch (HALT)** và bắn cảnh báo khi: vượt `MAX_DAILY_LOSS`, lỗ liên tiếp N lệnh, API lỗi liên tục K lần, hoặc feed giá bị trễ (`stale_data > X giây`). Bắt buộc có cờ tắt khẩn cấp (`KILL_SWITCH=true` / file lock) | Auto Trade / Bot |
| **Cổng `DRY_RUN` / `PAPER`** | Cấm chạy `LIVE` nếu chưa vượt qua `eval-loop` + Soak Test trên `PAPER`/`DRY_RUN` | Auto Trade / Bot |

### Mục 5: Ma trận Failure Modes Đặc Thù & Cách Xử Lý
Liệt kê trước các ca lỗi thực tế để thiết kế chống chịu ngay từ đầu:

- **Nhóm Auto Trade / Quant Bot:**
  1. *Rớt mạng / Đứt WebSocket:* Auto-reconnect có backoff, đồng bộ lại state vị thế & lệnh mở từ REST sàn trước khi tiếp tục phát tín hiệu.
  2. *Gap dữ liệu / Nến thiếu / Stale Quote:* Kiểm tra tính liên tục timestamp; phát hiện gap hoặc dữ liệu quá cũ → bỏ qua tín hiệu, không nội suy bừa.
  3. *Slippage / Partial Fill / Reject từ sàn:* Xử lý trạng thái khớp một phần, đối soát `client_order_id` (`Idempotency-Key`), giới hạn trượt giá bằng Limit/IOC.
  4. *Look-ahead Bias (nhìn trộm tương lai):* Chỉ đọc nến đã đóng (`closed_bar_ts <= t`), không dùng thống kê toàn bộ chuỗi (như `z-score` toàn lịch sử) để quyết định tại `t`.
- **Nhóm OCR / Nhận diện tài liệu / LLM:**
  1. *Ảnh mờ / Xoay 90°–180° / Nghiêng / Ánh sáng kém:* Bước `preprocess` kiểm tra độ nét (blur score), tự động xoay hướng (`EXIF`/OSD), đánh dấu `UNREADABLE` nếu dưới ngưỡng.
  2. *PDF scan không có text layer / File đa trang:* Tự động phát hiện text layer trống để chuyển sang pipeline OCR/Vision; giữ thứ tự trang và ghép bảng xuyên trang.
  3. *JSON từ LLM bị lỗi cú pháp / Ảo giác field:* Dùng Structured Outputs / JSON Schema validator; lỗi parse → retry tối đa 1–2 lần với error feedback, vẫn lỗi → `NEEDS_HUMAN_REVIEW`.
  4. *Sai lệch cộng dồn (Arithmetic Mismatch):* Kiểm tra chéo `sum(line_items) + tax == grand_total` bằng `Decimal` ở tầng `guardrails/`.

### Mục 6: Cấu trúc Thư mục Tối Giản (100% Polyglot)
Giữ gọn đúng 4 thư mục con trong `src/` — không đẻ tầng thừa (`ponytail.md`):

```text
<repo>/
├── docs/
│   └── PIPELINE_SPEC.md       # Nguồn chân lý duy nhất (1–2 trang)
├── configs/                   # Ngưỡng confidence, risk limits, tham số strategy (KHÔNG chứa secret)
├── datasets/
│   └── golden/                # 20–50 mẫu thật + expected.json HOẶC tập dữ liệu tách IS/OOS
├── src/
│   ├── ingest/                # Đọc file, webhook, WebSocket/REST feed (chuẩn hóa UTC)
│   ├── core/                  # Core Engine: OCR/LLM prompt, parser, hoặc strategy/signal thuần túy (pure logic)
│   ├── guardrails/            # ĐỘC LẬP: Schema validator, Decimal math check, Risk Manager, Kill-Switch
│   └── adapters/              # Giao tiếp ngoài (Sàn giao dịch, LLM API, Storage/DB) có timeout + idempotency
├── tests/                     # Unit test guardrails, look-ahead bias test, eval runner
└── .env.example               # Mẫu biến môi trường (secret thật nằm trong .env, đã gitignore)
```

---

## 3. Anti-Patterns (Cấm tuyệt đối)

- **Chép quy trình OOAD vào bài toán AI/Data:** Vẽ 60 Use Case hay 20 bảng RDM khi lõi bài toán chỉ là pipeline xử lý tài liệu hoặc phát tín hiệu giao dịch.
- **Trộn I/O vào `src/core/`:** Để hàm tính tín hiệu gọi thẳng API sàn hoặc hàm trích xuất tự ghi DB → không thể backtest sạch hay chạy eval nhanh.
- **Dùng `float` cho tiền / thiếu `timeout` / thiếu `Idempotency-Key`:** Lỗi làm tròn âm thầm, treo worker mãi mãi, hoặc đặt đúp lệnh khi mạng chập chờn.
- **Nhét secret vào `configs/`:** Đẩy nhầm API key lên Git.

## 4. Quality Gate & Cổng duyệt (Bắt buộc)

- [ ] `docs/PIPELINE_SPEC.md` gọn trong 1–2 trang, có đủ 6 mục trên.
- [ ] I/O Contract đã khóa kiểu dữ liệu cứng (tiền = `Decimal`, thời gian = `UTC`).
- [ ] Sơ đồ DAG đúng 1 hình Mermaid `flowchart LR` thể hiện rõ nhánh Fallback / Circuit Breaker.
- [ ] Guardrails & Kill-Switch tách riêng khỏi `src/core/` và có thông số ngưỡng cụ thể.
- [ ] Đã liệt kê đủ Failure Modes thực tế của bài toán (Auto Trade hoặc OCR/LLM).
- **Dừng chờ người dùng duyệt (`Accept`) `docs/PIPELINE_SPEC.md`**, sau đó dựng MVP Pipeline bằng **`/dev-core feature-build`** và bước ngay sang **`/ai-eval-lab eval-loop`**.
