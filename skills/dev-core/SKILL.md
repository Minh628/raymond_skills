---
name: dev-core
description: "Ky luat code, kiem thu + video bang chung, debug 4 buoc, refactor an toan va git-flow (100% Polyglot, doc lap moi AI/IDE). Dung khi code tinh nang (feature-build), viet/chay test (test-code), sua bug (fast-fix), refactor hoac commit/PR. Khong dung de lap dac ta nghiep vu lon (ooad-sdlc) hay thiet ke pipeline AI/eval (ai-eval-lab)."
---

# /dev-core — Kỷ Luật Code Kiến Trúc Sạch, Kiểm Thử & Kỹ Thuật Thực Chiến

Skill lập trình **100% độc lập & Polyglot** (chạy trọn vẹn trên mọi AI/IDE mà không buộc phải cài bộ skill khác), áp dụng cho mọi quy mô dự án (Script, Web App, Mobile, API, Bot/AI, Hệ thống lớn).

> **Progressive Disclosure:** Chỉ đọc duy nhất **1 file `references/<subcommand>.md`** khớp tác vụ hiện tại *(riêng `feature-build`, `fast-fix`, `refactor` kết thúc bằng nạp `references/test-code.md` để kiểm chứng)*.

## 1. Định tuyến 5 Subcommands

| Lệnh | File tham chiếu | Mục tiêu chính |
|---|---|---|
| `/dev-core feature-build` | [references/feature-build.md](references/feature-build.md) | Lập **Mini Code Blueprint** → triển khai lát cắt dọc sạch → `Self-Review` → `test-code` + Video UI |
| `/dev-core test-code` | [references/test-code.md](references/test-code.md) | Pure Core Unit + Integration + Shift-Left Security Smoke + **Video Evidence bắt buộc cho UI** |
| `/dev-core fast-fix` | [references/fast-fix.md](references/fast-fix.md) | Debug 4 bước tìm **Root Cause** (tái hiện → truy vết → diff tối thiểu → `test-code` + Video UI) |
| `/dev-core refactor` | [references/refactor.md](references/refactor.md) | Dọn code smell / phá God-file **Zero-Behavior-Change** (Safety Net → refactor → `test-code` + Video UI) |
| `/dev-core git-flow` | [references/git-flow.md](references/git-flow.md) | GitHub Flow gọn, chặn lộ secret/file rác, 3 Conventional Commits (EN) & PR checklist |

## 2. 5 Nguyên Tắc Kiến Trúc Code Chuẩn (Áp Dụng Mọi Subcommand)

1. **Vertical Slice (Lát cắt dọc):** Gom logic, state, contract và test theo **từng tính năng/module** thay vì rải đều 6 thư mục ngang hoặc đổ dồn vào 1 file tổng hợp (`app.js`, `utils.js`, `manager.py`). *(Ngưỡng gọn: script/tác vụ nhỏ ≤ 150–200 dòng ít logic thì giữ gọn 1–2 file với hàm pure tách lên đầu; chỉ tách thư mục `core/adapters/ui` khi có logic phi tầm thường hoặc ≥ 2 màn / > 200 dòng.)*
2. **Functional Core / Imperative Shell:** Tách lõi nghiệp vụ thuần túy (tính tiền, chuyển trạng thái, xếp lịch, parser — **0 DB, 0 HTTP, 0 DOM, 0 clock trực tiếp**) khỏi lớp vỏ I/O (Controller, Repository, UI, External Adapter) → unit test chạy trong mili-giây, sửa cực an toàn.
3. **OOAD Lite (5–10 dòng trước khi code):** Trước khi cài đặt logic phi tầm thường, khóa nhanh **(a) Entities & Value Objects**, **(b) State Transitions hợp lệ** (*Make Illegal States Unrepresentable* bằng enum/union/typed state), và **(c) Invariants** (bất biến không bao giờ được phá vỡ) + *Parse, Don't Validate* ở tầng biên.
4. **Low-Context File Discipline (Code để AI đọc ít token vẫn hiểu sâu):**
   - **Trần mềm ≤ 250–300 dòng/file** (CSS/JS/TS/Python/Go/PS1...). Vượt ngưỡng phải tách theo trách nhiệm rõ ràng — **cấm tuyệt đối God-file 500–1,000 dòng và file rác `utils`/`helpers` ôm đồm**.
   - Đặt **Public Types / Contracts / Exports** lên đầu file (hoặc `contracts/`) để lần sau chỉ cần đọc ~30 dòng đầu là gọi chuẩn 100%.
5. **Independent Self-Review Diff Pass:** Trước khi sang `test-code`, tự soi lại `git diff` qua 4 câu hỏi: *(1) Đúng ranh giới Core vs Shell chưa? (2) Có vỡ caller hoặc quên edge-case/invariant nào không? (3) Có thừa abstraction hay vượt 300 dòng/file không? (4) Có lọt secret/debug log không?*

## 3. Độc Lập Lõi & Soft Composable Hooks (Không Ràng Buộc Cứng)

Skill này tự đủ 100% quy trình khi chạy độc lập. Nếu môi trường đang có sẵn các skill/tool sau, phối hợp nhẹ theo kiểu **Soft Hook** *(tối đa nạp thêm 1–2 skill/lượt, không chain-load dây chuyền)*:
- **Làm rõ điểm mờ / Tra cứu công nghệ mới:** Nếu có skill `deep-clarify` thì gọi chế độ `light`; nếu không có → tự `search_web` và hỏi người dùng tới khi 0 giả định ngầm (cấm tự áp đặt AI provider, DB, hay thư viện lạ).
- **Định vị code ít token:** Nếu repo có đồ thị AST (`graphify-out/`) thì dùng `graphify query`/`affected`; nếu không có → dùng `rg`/`git grep`/`Select-String` và chỉ đọc `<= 150 dòng` quanh điểm khớp.
- **Nhận bàn giao Ngày 2+ từ `quick-ship`:** Khi app `quick-ship` đã dựng xong MVP và cần thêm tính năng/sửa/refactor về sau → đi thẳng `/dev-core` (`feature-build` tự đọc `docs/MINI_SPEC.md`, `fast-fix`, `refactor`) thay vì chạy lại `quick-ship`.
- **UI thẩm mỹ:** Nếu dựng màn hình mới và môi trường có `frontend-design` hoặc `quick-ship` (`ui-studio`) thì tham chiếu nhanh Design Tokens; nếu không có → áp dụng 4 trạng thái UI (`Loading`/`Empty`/`Error`/`Success`) + tách CSS Tokens/Component sạch.
- **Bảo mật chuyên sâu:** Tự chạy Security Smoke Check (IDOR/RBAC/Mass Assignment) trong `test-code`; chỉ gọi thêm `security-hunt` khi chạm bề mặt phức tạp (OAuth, SSRF, GraphQL, LLM/RAG, Race Condition nâng cao).

## 4. Anti-Patterns & Quality Gate

- **Cấm tuyệt đối:** Code kiểu "chạy được cho có" đổ 500–1,000 dòng vào 1 file; nhét I/O vào Pure Core; tự chọn provider/package ngoài yêu cầu; Shotgun Debugging; trộn feat + refactor vào 1 commit; báo "xong" khi chưa chạy `test-code` hoặc thiếu **Video Evidence** cho thay đổi UI có tương tác/màn hình mới.
- **Quality Gate cuối lượt:**
  - [ ] Đã nạp đúng `references/<subcommand>.md` (+ `references/test-code.md`, trừ sửa copy/CSS tĩnh nhỏ).
  - [ ] Có **Mini Code Blueprint** trước khi code tính năng mới; không sinh God-file (> 300 dòng) hay `utils` rác.
  - [ ] Đã qua **Self-Review Diff Pass** và kiểm tra đủ caller bị ảnh hưởng.
  - [ ] Đã chạy `test-code` thực tế (Build/Lint/Pure Core Unit + Integration + Security Smoke + **Video Evidence theo ngưỡng UI**).
  - [ ] Chỉ trả tóm tắt + diff ngắn kèm link bằng chứng, chốt 1–2 dòng phần chưa kiểm tra / rủi ro.
