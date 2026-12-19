---
name: dev-core
description: "Ky luat plan (repo co san/khong can OOAD), code sach, test + video UI, debug 4 buoc, refactor an toan, git-flow (Polyglot). Dung cho plan, feature-build, test-code, fast-fix, refactor, git-flow. Khong dung de lap dac ta nghiep vu lon 0-100 (ooad-sdlc) hay thiet ke pipeline AI/eval (ai-eval-lab)."
---

# /dev-core — Code Kiến Trúc Sạch, Kiểm Thử & Kỹ Thuật Thực Chiến

> **Progressive Disclosure:** Chỉ đọc **1 file `references/<subcommand>.md`** khớp tác vụ *(kết thúc `feature-build`/`fast-fix`/`refactor` bằng nạp `references/test-code.md`)*.

## 1. 6 Subcommands

| Lệnh | Reference | Đầu ra & Mục tiêu |
|---|---|---|
| `/dev-core plan` | `references/plan.md` | Plan trực tiếp từ code thật (Team/Solo, Bug-Bash/Brownfield, khung thích ứng, chống conflict Git) → bàn giao sang `fast-fix`/`feature-build`/`refactor` |
| `/dev-core feature-build` | `references/feature-build.md` | Mini Code Blueprint → Vertical Slice → Self-Review → `test-code` + Video UI |
| `/dev-core test-code` | `references/test-code.md` | Pure Core Unit + Integration + Security Smoke + Video Evidence theo ngưỡng UI |
| `/dev-core fast-fix` | `references/fast-fix.md` | Debug 4 bước tìm Root Cause → diff tối thiểu → `test-code` + Video UI |
| `/dev-core refactor` | `references/refactor.md` | Safety Net → dọn smell/phá God-file **Zero-Behavior-Change** → `test-code` |
| `/dev-core git-flow` | `references/git-flow.md` | GitHub Flow, chặn secret/rác, 3 Conventional Commits (EN) & PR checklist |

## 2. 5 Luật Kiến Trúc Cốt Lõi

1. **Vertical Slice & Ngưỡng gọn:** Gom logic/state/contract/test theo tính năng. Script/tác vụ nhỏ `≤ 150–200 dòng` ít logic giữ gọn 1–2 file (hàm pure lên đầu); lớn hơn hoặc `≥ 2` màn tách `core/` + `adapters/` + `ui/`.
2. **Functional Core / Imperative Shell:** Lõi nghiệp vụ thuần túy (0 DB, 0 HTTP, 0 DOM, 0 clock trực tiếp) tách khỏi I/O → unit test chạy mili-giây.
3. **OOAD Lite (5–10 dòng trước khi code):** Khóa `Entities/Value Objects`, `State Transitions` (*Make Illegal States Unrepresentable*), `Invariants` và *Parse, Don't Validate* ở tầng biên.
4. **Low-Context File Discipline:** Trần mềm **`≤ 250–300 dòng/file`** (cấm God-file & `utils` rác). Đưa Public Types/Contracts/Exports lên đầu file.
5. **Self-Review Diff Pass:** Soi `git diff` trước `test-code`: *(1) Core/Shell sạch? (2) Caller/edge-case/invariant? (3) Không thừa abstraction / không > 300 dòng? (4) Không secret/debug log?*

## 3. Soft Hooks (Tối đa 1–2 skill/lượt)
- **Pre-Flight (`deep-clarify` `light`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`light`** tập trung làm rõ: điểm mở biên, thư viện/SDK mới, hành vi lỗi hoặc ranh giới tác động. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù — **cấm tự áp đặt AI provider hay DB** → khóa Decision Lock inline và DỪNG chờ `Accept` nếu đụng ≥ 2 module; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*
- **Định vị code:** `graphify query`/`affected` (nếu có `graphify-out/`) hoặc `rg -n` / `Select-String` (đa OS) + đọc `<= 150 dòng`.
- **Ngày 2+ từ `quick-ship`:** Đi thẳng `feature-build` (đọc `docs/MINI_SPEC.md`) / `fast-fix` / `refactor`.
- **UI mới:** Soft Hook `quick-ship` (`ui-studio`) hoặc `frontend-design` nếu có; nếu chạy độc lập, tự áp dụng tách CSS tokens/component ≤ 250 dòng, dữ liệu thật 0 Lorem Ipsum, 4 trạng thái UI & Video Evidence.
- **Bảo mật sâu:** Tự chạy Smoke Check trong `test-code`; chỉ gọi `security-hunt` cho OAuth/SSRF/GraphQL/LLM/Race Condition.

## 4. Quality Gate
- [ ] Đọc đúng `references/<subcommand>.md` (+ `references/test-code.md`, trừ sửa copy/CSS tĩnh nhỏ).
- [ ] Có Mini Blueprint (với feature mới), 0 God-file (> 300 dòng), đã qua Self-Review Diff Pass.
- [ ] Đã chạy thật `test-code` (Build/Lint/Unit/Int/Smoke + Video UI nếu chạm tương tác/màn mới).
- [ ] Báo tóm tắt + diff ngắn + link bằng chứng; chốt 1–2 dòng phần chưa kiểm & rủi ro.
