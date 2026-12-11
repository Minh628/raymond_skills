---
name: ai-eval-lab
description: "Quy trinh Eval-Driven Development (EDD) & Code AI/Bot/OCR thuc chien (100% Polyglot, doc lap moi AI/IDE). Dung cho AI Auto Trade, bot giao dich, OCR/trich xuat tai lieu bang LLM, RAG/Data/ML Pipeline can I/O Schema, Guardrails/Kill-Switch, Record-Replay Test va Regression Diff. Khong dung cho CRUD/OOAD (ooad-sdlc) hay web nho (quick-ship)."
---

# /ai-eval-lab — Eval-Driven Development & Kiến Trúc Code cho AI, OCR & Auto Trade

Bộ quy trình **EDD + Clean AI Engineering 2026** (100% độc lập & Polyglot) dành cho hệ thống **phi tất định (probabilistic)** hoặc **rủi ro tài chính thời gian thực**.

> **Triết lý:** Không code bừa, không tối ưu mù theo cảm tính. **Khóa I/O Contract + Domain States + Kill-Switch → Code Pure Core + Record-Replay 0 tốn tiền API → Đo Baseline → Chỉ merge khi Regression Diff cải thiện không làm tụt chỉ số tổng.**
> **Progressive Disclosure:** Chỉ nạp duy nhất **1 file `references/*.md`** đúng với bước đang làm.

## 1. Lộ Trình & Định Tuyến 3 Subcommands

| Lệnh | File tham chiếu | Đầu ra chính | Khi nào dùng |
|---|---|---|---|
| `/ai-eval-lab pipeline-spec` | [references/pipeline-spec.md](references/pipeline-spec.md) | `docs/PIPELINE_SPEC.md` (I/O Schema, OOAD Lite States, Mini Blueprint, 1 DAG, Guardrails) | Khởi tạo bài toán mới hoặc đổi Schema / Model / Risk Limits |
| `/ai-eval-lab code-patterns` | [references/code-patterns.md](references/code-patterns.md) | Code Pure Core + `prompts/` có version + **Record-Replay Adapter** + Telemetry + Mini-UI Review/Monitor | Bước dựng MVP hoặc tái cấu trúc code AI/Bot/OCR cho sạch, dễ debug & test 0 chi phí |
| `/ai-eval-lab eval-loop` | [references/eval-loop.md](references/eval-loop.md) | `datasets/golden/`, script eval 1 lệnh, bảng `Before vs After`, Soak Checklist | Đo Baseline, tinh chỉnh prompt/model/strategy, chống regression & look-ahead bias |

## 2. Độc Lập Lõi & Soft Composable Hooks

Chạy trọn vẹn độc lập trên mọi AI/IDE. Nếu môi trường có sẵn các skill sau, phối hợp nhẹ *(tối đa 1–2 skill/lượt)*:
- **Khảo sát Model/Giá & Phỏng vấn sâu:** Nếu có `deep-clarify` → gọi chế độ `full` ở `pipeline-spec`; nếu không có → tự `search_web` kiểm tra model/OCR/giá/ZDR mới nhất và hỏi đa vòng bằng `ask_question` tới Decision Lock (**CẤM tự áp đặt OpenAI hay hãng/model cũ**).
- **Kỷ luật Code AI + Test / Fix / Git:** **Luôn áp dụng `references/code-patterns.md`** cho 6 mẫu kiến trúc AI lõi (Pure Core, `prompts/` vN, Record-Replay Adapter, Bounded Repair Loop, Telemetry, Kill-Switch UI). Nếu môi trường có `dev-core` → kết hợp làm Soft Hook bổ sung cho `test-code`, `fast-fix`, `refactor`, `git-flow` *(KHÔNG dùng `dev-core` thay thế `code-patterns.md`)*.
- **Mini-UI duyệt lỗi OCR (`NEEDS_HUMAN_REVIEW`) hoặc Dashboard theo dõi Bot/Kill-Switch:** Nếu có `quick-ship` → dùng `references/ui-studio.md` (Quick UI Studio 4 bước + **Video Evidence bắt buộc**); nếu là SaaS đa vai trò lớn → chuyển lớp Web sang `ooad-sdlc`.
- **Bảo mật LLM/RAG/API công khai:** Tự kiểm tra Prompt Injection & lộ key; nếu có `security-hunt` → đọc chọn lọc `hunt-llm-ai`, `hunt-rag-vector`, `hunt-api-misconfig`.

## 3. Luật Sắt Không Thể Nhân Nhượng (Low Degrees of Freedom)

1. **Cấm `float` cho tiền tệ & khối lượng:** 100% dùng `Decimal` hoặc integer minor-units (satoshi, xu, đồng) ở mọi ngôn ngữ.
2. **Thời gian chuẩn `UTC` tuyệt đối:** Lưu, so sánh nến/tick và log theo `ISO-8601 UTC` / epoch UTC; truyền `now_utc` vào `core/` để replay 100% deterministic.
3. **Bắt buộc `timeout` + `Idempotency-Key`:** Mọi gọi LLM/OCR/Sàn đều có `connect/read timeout`, retry có giới hạn và khóa chống thực thi lặp.
4. **Hàng rào An toàn Độc lập (`src/guardrails/`):**
   - *OCR / LLM:* Validate Output theo Schema cứng; dưới `min_confidence` hoặc sai cộng trừ → đẩy **`NEEDS_HUMAN_REVIEW`**, không âm thầm ghi đè.
   - *Auto Trade:* Bắt buộc qua **`DRY_RUN` → `PAPER` (Soak Test) → `LIVE`**; `Max Position`, `Max Daily Loss`, `Max Drawdown` và **Circuit Breaker (Kill-Switch)** tách biệt hoàn toàn khỏi logic tín hiệu.
5. **0 hardcode secret / 0 prompt rác trong logic:** Key nạp từ `.env`; prompt tách file có version ở `prompts/`; dữ liệu test dùng **Record-Replay Fixture** để CI chạy 0 tốn tiền API.

## 4. Anti-Patterns & Quality Gate

- **Cấm:** Vibe-tuning không có Baseline; trộn I/O/Guardrails vào `src/core/`; hardcode chuỗi prompt trăm dòng trong code; dùng chung dữ liệu Tune với Test (Look-Ahead Bias); God-file > 300 dòng.
- **Quality Gate cuối vòng:**
  - [ ] Đã nạp đúng 1 file `references/*.md` phù hợp bước hiện tại.
  - [ ] I/O Contract + Domain States được khóa bằng validator thực thi được; `src/core/` thuần túy 0 I/O.
  - [ ] Guardrails, Kill-Switch & Look-Ahead Bias (nếu trading) có unit test chạy xanh 100% (dùng Record-Replay 0 tốn tiền API).
  - [ ] Có bảng số liệu `Before vs After` thực tế (và Video Evidence nếu có Mini-UI).
  - [ ] Chốt 1–2 dòng cuối nêu rõ giới hạn dữ liệu eval & rủi ro ngoài môi trường thật.
