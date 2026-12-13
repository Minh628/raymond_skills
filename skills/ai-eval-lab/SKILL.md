---
name: ai-eval-lab
description: "EDD & Clean AI Engineering cho AI Auto Trade, bot, OCR/LLM Extraction, Data/ML Pipeline (I/O Schema, Kill-Switch, Record-Replay, Regression Diff). Khong dung cho CRUD/OOAD (ooad-sdlc) hay web nho (quick-ship)."
---

# /ai-eval-lab — Eval-Driven Development & Code AI / OCR / Auto Trade

> **Triết lý:** Khóa I/O Contract + States + Kill-Switch → Code Pure Core + Record-Replay (0 tốn API) → Đo Baseline → Chỉ merge khi Regression Diff cải thiện không tụt chỉ số tổng.
> **Progressive Disclosure:** Chỉ nạp **1 file `references/*.md`** đúng bước đang làm.

## 1. 3 Subcommands

| Lệnh | Reference | Đầu ra chính | Khi nào dùng |
|---|---|---|---|
| `/ai-eval-lab pipeline-spec` | `references/pipeline-spec.md` | `docs/PIPELINE_SPEC.md` (I/O Schema, States, Blueprint, 1 DAG, Guardrails) | Bài toán mới hoặc đổi Schema/Model/Risk Limits |
| `/ai-eval-lab code-patterns` | `references/code-patterns.md` | Pure Core + `prompts/` vN + Record-Replay Adapter + Telemetry + Mini-UI | Dựng MVP hoặc tái cấu trúc code AI/Bot/OCR |
| `/ai-eval-lab eval-loop` | `references/eval-loop.md` | `datasets/golden/`, script eval 1 lệnh, bảng `Before vs After`, Soak Checklist | Đo Baseline, tinh chỉnh prompt/strategy, chống regression |

## 2. Soft Composable Hooks (Tối đa 1–2 skill/lượt)
- **Pre-Flight (`deep-clarify` `full`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`full`** tập trung làm rõ: nhà cung cấp AI/LLM/OCR, giá token/ngân sách, ZDR, I/O Schema, độ tin cậy, ngưỡng rủi ro & Kill-Switch (**cấm tự áp đặt OpenAI hay model cũ**). *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*
- **Code + Test/Git:** **Luôn dùng `references/code-patterns.md`** cho 6 mẫu AI lõi; kết hợp `dev-core` cho `test-code`/`fast-fix`/`refactor`/`git-flow` *(KHÔNG thay thế `code-patterns.md`)*.
- **Mini-UI (`NEEDS_HUMAN_REVIEW` / Kill-Switch):** Soft Hook `quick-ship` (`ui-studio`) nếu có; nếu chạy độc lập, tự áp dụng tách CSS tokens/component ≤ 250 dòng, dữ liệu thật 0 Lorem Ipsum, 4 trạng thái UI & Video Evidence. *(SaaS đa vai trò lớn → `ooad-sdlc`.)*
- **Bảo mật LLM/RAG/API:** Tự kiểm Prompt Injection & secret; gọi `security-hunt` (`hunt-llm-ai`, `hunt-rag-vector`, `hunt-api-misconfig`) khi cần.

## 3. Luật Sắt (Low Degrees of Freedom)
1. **Tiền & khối lượng:** 100% `Decimal` hoặc integer minor-units (cấm `float`).
2. **Thời gian `UTC`:** Mọi nến/tick/log theo `ISO-8601 UTC`; truyền `now_utc` vào `core/` để replay deterministic.
3. **Outbound an toàn:** `connect/read timeout` + retry giới hạn + `Idempotency-Key`.
4. **Guardrails tách rời (`src/guardrails/`):**
   - *OCR/LLM:* Validate Schema cứng; dưới `min_confidence` hoặc sai tổng → `NEEDS_HUMAN_REVIEW`.
   - *Auto Trade:* `DRY_RUN` → `PAPER` (Soak) → `LIVE`; `Max Position`, `Max Daily Loss`, `Max Drawdown`, **Kill-Switch** tách khỏi logic tín hiệu.
5. **0 hardcode secret / prompt:** Key ở `.env`; prompt tách version ở `prompts/`; test CI dùng **Record-Replay Fixture** (0 tốn API).

## 4. Anti-Patterns & Quality Gate
- **Cấm tuyệt đối:** Vibe-tuning không Baseline; trộn I/O/Guardrails vào `src/core/`; hardcode prompt dài trong code; dùng chung dữ liệu Tune với Test (Look-Ahead Bias); God-file > 300 dòng.
- [ ] Nạp đúng 1 file `references/*.md`; `src/core/` thuần túy 0 I/O, không God-file (> 300 dòng).
- [ ] I/O Contract, Guardrails, Kill-Switch & chống Look-Ahead Bias có unit test Record-Replay xanh 100%.
- [ ] Có bảng `Before vs After` thực tế (+ Video UI nếu có Mini-UI) & 1–2 dòng giới hạn eval/rủi ro.
