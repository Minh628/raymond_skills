---
name: myskill
description: "Cong dieu huong trung tam cho bo 8 skill chuyen biet: ooad-sdlc, dev-core, quick-ship, ai-eval-lab, security-hunt, deep-clarify, tech-harvard-cv va raymond-brain."
---

# /myskill — Trung Tâm Điều Hướng Skill

Chọn đúng quy trình chuyên biệt cho từng loại công việc. Bạn có thể gọi trực tiếp bằng `/<tên-skill>` hoặc gõ `/myskill` để được điều hướng tự động.

## Danh Mục Skill Hiện Hành

| Lệnh gọi nhanh | Skill | Dùng khi nào | Đường dẫn |
|---|---|---|---|
| `/ooad-sdlc` | **OOAD & SDLC (0→100)** | Đồ án lớn, hệ thống quản lý nghiệp vụ, TMĐT, SaaS đa vai trò (11 pha: discovery, BFD, Use Case, ERD/RDM/Class, Sequence, UI, kiến trúc, sprint, verify, defense) | `~/.agents/skills/ooad-sdlc/SKILL.md` |
| `/dev-core` | **Dev Core** | Code tính năng (`feature-build`), viết/chạy test (`test-code`), debug tận gốc (`fast-fix`), `refactor`, quản lý `git-flow` trên mọi codebase | `~/.agents/skills/dev-core/SKILL.md` |
| `/quick-ship` | **Quick Ship** | Website nhỏ, landing page, portfolio, tool mini, dashboard gọn — cần ra sản phẩm nhanh trong vài chục phút đến vài giờ | `~/.agents/skills/quick-ship/SKILL.md` |
| `/ai-eval-lab` | **AI & Eval Lab** | AI Auto Trade, bot giao dịch, OCR, trích xuất dữ liệu bằng LLM, Data/ML Pipeline cần I/O Schema, Guardrails, Golden Dataset & Backtest | `~/.agents/skills/ai-eval-lab/SKILL.md` |
| `/security-hunt` | **Security Hunt** | Threat Modeling, Security Smoke Check, Active Security Hunt, Pre-Launch Check, hoặc pentest/bug bounty trên hệ thống được cấp phép | `~/.agents/skills/security-hunt/SKILL.md` |
| `/deep-clarify` | **Deep Clarify** | Yêu cầu còn điểm mờ, cần phỏng vấn sâu đa vòng (`ask_question`), khảo sát web (`search_web`) và khóa quyết định (`Decision Lock`) trước khi làm | `~/.agents/skills/deep-clarify/SKILL.md` |
| `/tech-harvard-cv` | **Tech Harvard CV** | Soạn, tối ưu nội dung (công thức X-Y-Z) và xuất CV kỹ thuật khổ A4 chuẩn Harvard (HTML/Tailwind, in PDF & copy Word) | `~/.agents/skills/tech-harvard-cv/SKILL.md` |
| `/raymond-brain` | **Raymond Brain** | Quản lý bộ nhớ ngoài Obsidian (`load`, `end`, `save note`, `archive`) theo chuẩn 4 tầng tiết kiệm token, Drift Check & Resume Packet | `~/.agents/skills/raymond-brain/SKILL.md` |

## Quy Tắc Điều Hướng

1. **Có ngữ cảnh hoặc subcommand rõ ràng** (`/myskill <tác-vụ>`): Khớp ngay với 1 trong 8 skill ở bảng trên, mở đọc `SKILL.md` của skill đích và thực thi đúng quy trình của nó.
2. **Chỉ gõ `/myskill` (chưa rõ tác vụ)**: Gọi `deep-clarify` (chế độ `light`) để hỏi nhanh mục tiêu của bạn, sau đó chuyển thẳng sang đúng skill phù hợp.
