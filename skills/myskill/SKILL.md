---
name: myskill
description: "Bo dieu huong 8 skill doc lap: ooad-sdlc, dev-core, quick-ship, ai-eval-lab, security-hunt, deep-clarify, raymond-brain, tech-harvard-cv."
---

# /myskill — Bộ Điều Hướng & Soft Composable Hooks

Mỗi skill chạy **độc lập 100%** đa AI/IDE, phối hợp qua **Soft Hooks** *(tối đa 1–2 skill/lượt để giữ context nhẹ)*.

## 1. Bảng Chọn Skill

| Lệnh | Dùng khi |
|---|---|
| `/ooad-sdlc` | Đồ án lớn, ERP/CRM/LMS/Booking/TMĐT/Xếp lịch, SaaS đa vai trò (11 pha `0→100`) |
| `/dev-core` | Lập `plan` (repo có sẵn/bug-bash/không cần OOAD), `feature-build`, `test-code` + Video UI, `fast-fix`, `refactor`, `git-flow` |
| `/quick-ship` | Web/tool/dashboard 1–5 màn (Ngày 1 MVP: Mini Blueprint + UI Studio 4 bước + Video UI) |
| `/ai-eval-lab` | AI Auto Trade, bot, OCR/LLM Extraction, Data/ML Pipeline (`pipeline-spec`/`code-patterns`/`eval-loop`) |
| `/security-hunt` | Threat Tagging, Smoke Check, Active Hunt, Pre-Launch Check, bug bounty/lab được cấp phép |
| `/deep-clarify` | Phỏng vấn đa vòng (`ask_question`) + `search_web` + `Decision Lock` khi còn điểm mờ |
| `/raymond-brain` | Bộ nhớ ngoài Obsidian v3.1 (`load`, `checkpoint`, `end`, `save note`, `archive`) + `Shift Capsule` & `brain_ops.py` |
| `/tech-harvard-cv` | Soạn, tối ưu (X-Y-Z) và xuất CV kỹ thuật A4 chuẩn Harvard (PDF/Word) |

## 2. Ma Trận Soft Hooks
- **Hệ thống lớn:** `ooad-sdlc` (Pha 0–5) → `dev-core` (Pha 6) → `ooad-sdlc` (Pha 7–8) + `security-hunt`.
- **Web/Tool nhỏ → Mở rộng:** Ngày 1 `quick-ship` → Ngày 2+ `dev-core` (đọc `MINI_SPEC.md`) → > 5 màn giữ `core/` nâng lên `ooad-sdlc`.
- **AI/Bot/OCR:** `ai-eval-lab` (`pipeline-spec` → `code-patterns` → `eval-loop`) + `dev-core` (test/fix/git) + Soft Hook `quick-ship` (`ui-studio`) nếu có *(nếu chạy độc lập, tự áp dụng tách CSS tokens/component ≤ 250 dòng, dữ liệu thật 0 Lorem Ipsum, 4 trạng thái UI & Video Evidence)* + `security-hunt` (LLM/RAG/API).
- **Xuyên suốt:** Ưu tiên gọi `/deep-clarify` trước mọi điểm mở *(nếu môi trường không có → tự `search_web` + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới Decision Lock)*; `raymond-brain` (`load`/`checkpoint`/`end`) khi xong mốc lớn hoặc ~35% context.

## 3. Điều Hướng
1. Có tác vụ rõ (`/myskill <tác-vụ>`): mở ngay `SKILL.md` đích và thực thi.
2. Chỉ gõ `/myskill`: hỏi 1–2 câu chọn đúng skill rồi chạy.
