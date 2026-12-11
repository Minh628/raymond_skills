---
name: myskill
description: "Cong dieu huong trung tam cho bo 8 skill doc lap & composable: ooad-sdlc, dev-core, quick-ship, ai-eval-lab, security-hunt, deep-clarify, tech-harvard-cv va raymond-brain."
---

# /myskill — Trung Tâm Điều Hướng & Ma Trận Soft Composable Hooks

Mỗi skill trong hệ sinh thái đều **tự chạy độc lập 100%** trên mọi AI/IDE (Antigravity, Claude Code, Cursor, Codex...), đồng thời có thể phối hợp nhau linh hoạt qua **Soft Hooks** *(nguyên tắc: tối đa nạp 1–2 skill/lượt để giữ context nhẹ và AI sắc nét)*.

## 1. Danh Mục 8 Skill Độc Lập

| Lệnh | Skill | Dùng khi nào |
|---|---|---|
| `/ooad-sdlc` | **OOAD & SDLC (0→100)** | Đồ án lớn, hệ thống quản lý nghiệp vụ, TMĐT, SaaS đa vai trò (11 pha đầy đủ) |
| `/dev-core` | **Dev Core v2** | Code tính năng (`feature-build`), `test-code` + Video UI, `fast-fix`, `refactor`, `git-flow` (Vertical Slice + Pure Core/Shell + OOAD Lite) |
| `/quick-ship` | **Quick Ship v2** | Website/tool/dashboard 1–5 màn hình: làm nhanh nhưng **code sạch chống God-file** (Mini Blueprint + **Quick UI Studio 4 bước** + Video UI) |
| `/ai-eval-lab` | **AI & Eval Lab v2** | AI Auto Trade, bot giao dịch, OCR, LLM Extraction, Data/ML Pipeline (`pipeline-spec`, `code-patterns` Record-Replay/Prompt vN, `eval-loop`) |
| `/security-hunt` | **Security Hunt** | Threat Tagging, Security Smoke Check, Active Hunt, Pre-Launch Check, bug bounty/lab được cấp phép (lazy-load 85 skills) |
| `/deep-clarify` | **Deep Clarify** | Phỏng vấn sâu đa vòng (`ask_question`) + `search_web` + `Decision Lock` khi yêu cầu còn điểm mờ |
| `/raymond-brain` | **Raymond Brain v2** | Bộ nhớ ngoài Obsidian (`load`, `end`, `save note`, `archive`) chuẩn 4 tầng + Symbol `L1.5`, độc lập mọi dự án |
| `/tech-harvard-cv` | **Tech Harvard CV** | Soạn, tối ưu nội dung (X-Y-Z) và xuất CV kỹ thuật A4 chuẩn Harvard |

## 2. Ma Trận Phối Hợp Linh Hoạt (Soft Composable Hooks)

- **Lập quy trình lớn → Code sạch:** `ooad-sdlc` (Pha 0–5) → *Soft Hook* `dev-core` (Pha 6) → `ooad-sdlc` (Pha 7–8) + *Soft Hook* `security-hunt`.
- **Làm nhanh Web/Tool → Bàn giao Ngày 2+ → Nâng cấp OOAD:** Ngày 1 dùng `quick-ship` (`MINI_SPEC` + `references/ui-studio.md`); Ngày 2+ thêm tính năng/fix/refactor chuyển sang *Soft Hook* `dev-core` (`feature-build` đọc `MINI_SPEC.md`, `test-code`, `fast-fix`, `refactor`, `git-flow`); khi phình > 5 màn giữ nguyên `core/` nâng lên `ooad-sdlc`.
- **AI / Bot / OCR → Đủ cả Eval & Mini-UI:** `ai-eval-lab` (luôn dùng `pipeline-spec` → `code-patterns` → `eval-loop`) + *Soft Hook* `dev-core` (test/fix/refactor/git) + *Soft Hook* `quick-ship/references/ui-studio.md` (Review Queue / Kill-Switch UI) + *Soft Hook* `security-hunt` (LLM/RAG).
- **Mọi quy trình → Chống mất mạch & 0 giả định ngầm:** Gọi *Soft Hook* `deep-clarify` trước điểm quyết định mở; dùng `raymond-brain` (`end` / `load`) khi phiên chạm ~30–40% context hoặc sang ca mới.

## 3. Quy Tắc Điều Hướng
1. Có ngữ cảnh/tác vụ rõ (`/myskill <tác-vụ>`): khớp ngay 1 skill đích ở bảng trên, mở đọc `SKILL.md` và thực thi.
2. Chỉ gõ `/myskill` (chưa rõ mục tiêu): hỏi nhanh 1–2 câu để chọn đúng skill rồi chuyển thẳng sang quy trình đó.
