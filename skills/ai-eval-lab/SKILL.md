---
name: ai-eval-lab
description: "Quy trinh Eval-Driven Development (EDD) 100% Polyglot danh rieng cho AI Auto Trade, bot giao dich, nhan dien tai lieu / OCR, trich xuat du lieu bang LLM, va Data/ML Pipeline. Kich hoat khi xay dung he thong co tinh xac suat, mo hinh AI, tin hieu tai chinh hoac xu ly tai lieu can khoa I/O Schema, Guardrails/Kill-Switch, Golden Dataset, Out-of-Sample Backtest va Regression Diff. Khong dung cho do an CRUD/OOAD (dung ooad-sdlc) hay web tinh nho (dung quick-ship)."
---

# /ai-eval-lab — Eval-Driven Development cho AI Auto Trade, OCR & Data/ML Pipeline

Bộ quy trình chuẩn **Eval-Driven Development (EDD) 2026** dành cho các hệ thống **phi tất định (probabilistic)** hoặc **rủi ro tài chính thời gian thực** — nơi tư duy CRUD/Use-Case truyền thống không đủ bảo vệ hệ thống.

> **Nguyên tắc cốt lõi:** Không tối ưu mù theo cảm tính. **Khóa I/O Contract & Kill-Switch trước → Chạy Baseline đo điểm mốc → Khóa Golden Dataset / Out-of-Sample → Chỉ merge khi Regression Diff cải thiện mà không làm tụt chỉ số tổng.**
> **Progressive Disclosure:** Chỉ đọc duy nhất **1 file** trong `references/` đúng với bước đang làm.

## Lộ trình & Định tuyến Nhanh

```text
[Bước 1] /ai-eval-lab pipeline-spec   ──► search_web model/giá mới nhất → Deep Interview (ask_question) → Decision Lock → docs/PIPELINE_SPEC.md
    ↓
[Bước 2] /dev-core feature-build      ──► Dựng bản nháp tối giản (MVP Pipeline) + /dev-core test-code (khóa Guardrails/Schema)
    ↓
[Bước 3] /ai-eval-lab eval-loop       ──► Baseline → Golden Dataset / Walk-Forward + Look-Ahead Test → Regression Diff
    ↓
[Bước 4] /dev-core (fast-fix|refactor|test-code|git-flow) + /security-hunt (LLM/API nếu public) + Paper/Shadow Soak Test ──► LIVE
```

| Lệnh | File tham chiếu | Đầu ra chính | Khi nào dùng |
|---|---|---|---|
| `/ai-eval-lab pipeline-spec` | [references/pipeline-spec.md](references/pipeline-spec.md) | `docs/PIPELINE_SPEC.md` (1–2 trang) + khung `src/` | Khởi tạo bài toán mới hoặc thay đổi I/O Schema, mô hình, rủi ro/Kill-Switch |
| `/ai-eval-lab eval-loop` | [references/eval-loop.md](references/eval-loop.md) | `datasets/golden/`, script eval 1 lệnh, báo cáo `Before vs After`, Soak checklist | Đo Baseline, tinh chỉnh prompt/model/strategy, chống regression & look-ahead bias |

## Phối hợp với Các Skill Khác

- **Code / Test / Debug / Refactor / Git & Chặn lộ API Key:** Luôn gọi skill **`dev-core`** (`/dev-core feature-build`, `/dev-core test-code`, `/dev-core fast-fix`, `/dev-core refactor`, `/dev-core git-flow`).
- **An toàn LLM / RAG / API công khai:** Nếu pipeline tiếp nhận dữ liệu từ người dùng ngoài hoặc mở endpoint HTTP, gọi **`/security-hunt`** (đọc chọn lọc `hunt-llm-ai`, `hunt-rag-vector`, `hunt-api-misconfig`).
- **Phỏng vấn Sâu & `Web Search First`:** Ở bước `pipeline-spec`, **BẮT BUỘC gọi skill `deep-clarify`** (`~/.agents/skills/deep-clarify/SKILL.md`, chế độ `full`) để `search_web` kiểm tra model/OCR/benchmark/bảng giá hiện hành và hỏi đa vòng bằng `ask_question` tới khi 0 còn giả định ngầm + chốt tại **Decision Lock** (CẤM tự mặc định OpenAI hay bất kỳ hãng/model cũ nào).
- **Chia mốc thời gian khi làm dự án AI/Bot 1 mình (Timebox + Parking Lot chống sa đà tối ưu vô tận):** Gọi **`/ooad-sdlc sprint-plan solo`** để khóa quỹ giờ và đẩy ý tưởng phụ vào Parking Lot.
- **Nếu dự án AI có thêm Dashboard/Web quản trị nhỏ:** Dựng lớp giao diện bằng **`quick-ship`** (hoặc **`ooad-sdlc`** nếu là nền tảng SaaS đa vai trò).

## Luật Sắt Không Thể Nhân Nhượng (Low Degrees of Freedom)

1. **Cấm `float` cho tiền tệ & khối lượng tài chính:** Bắt buộc dùng `Decimal` / integer minor-units (satoshi, xu, đồng) — mọi ngôn ngữ (`Decimal` Python/C#, `BigDecimal` Java, `decimal.js`/`bigint` TS, `shopspring/decimal` Go, `rust_decimal` Rust).
2. **Thời gian chuẩn UTC tuyệt đối:** Lưu trữ, so sánh nến/tick và ký log theo `ISO-8601 UTC` hoặc Unix epoch UTC; chỉ đổi múi giờ khi hiển thị cho người.
3. **Bắt buộc `timeout` + `Idempotency-Key`:** Mọi lời gọi LLM, OCR API, sàn giao dịch đều có `connect/read timeout` và khóa chống thực thi lặp (không bao giờ đặt đúp 2 lệnh hay xuất trùng hóa đơn khi retry).
4. **Cơ chế An toàn Tầng Biên:**
   - *OCR / Tài liệu / LLM:* Bắt buộc validate Output theo JSON Schema cứng; bản ghi dưới ngưỡng `confidence` phải chuyển sang trạng thái **`NEEDS_HUMAN_REVIEW`**, không âm thầm ghi đè dữ liệu.
   - *Auto Trade / Bot tài chính:* Bắt buộc chạy qua **`DRY_RUN` → `PAPER` (Soak Test) → `LIVE`**; luôn có **Max Position**, **Max Daily Loss / Max Drawdown** và **Circuit Breaker (Kill-Switch)** tách biệt khỏi logic tín hiệu.
5. **Không bao giờ hardcode API Key / Exchange Secret (`security-standards.md`):** Nạp từ `.env` / Secret Manager; không ghi key hoặc toàn bộ payload nhạy cảm vào log.

## Anti-Patterns (Cấm tuyệt đối)

- **Vibe-tuning không có Baseline:** Đổi prompt hoặc tham số indicator liên tục rồi nhìn vài ca mẫu thấy "có vẻ ngon hơn" mà không có bảng `Before vs After`.
- **Trộn Guardrails vào Core AI/Signal:** Để LLM hoặc hàm chiến lược tự quyết định có gửi lệnh thật hay không mà không qua tầng `guardrails/` kiểm duyệt độc lập.
- **Dùng chung dữ liệu Train/Tune với Test:** Đo độ chính xác OCR trên đúng 5 file vừa dùng để viết prompt, hoặc backtest Auto Trade trên dữ liệu có **look-ahead bias**.

## Quality Gate (Trước khi kết thúc mỗi vòng lặp)

- [ ] Đã đọc đúng 1 file `references/pipeline-spec.md` hoặc `references/eval-loop.md`.
- [ ] Mọi Schema I/O được khóa bằng validator thực thi được (Pydantic / Zod / JSON Schema).
- [ ] Guardrails & Kill-Switch nằm độc lập và có unit test khóa chặt.
- [ ] Đã chạy eval/test thực tế và có số liệu so sánh `Before vs After` trung thực (không suy đoán).
- [ ] Kết thúc bằng 1–2 dòng theo `ponytail.md` nêu giới hạn dữ liệu test & rủi ro khi ra môi trường thật.
