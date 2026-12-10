---
name: dev-core
description: "Ky luat ky thuat code dung chung cho MOI loai du an (Web, Mobile, Bot, AI/ML, OCR, CLI, Script): trien khai tinh nang (feature-build), kiem thu tu dong + video bang chung (test-code), debug 4 buoc tan goc (fast-fix), tai cau truc an toan (refactor) va quan ly Git/Commit/PR chan lo secret (git-flow). Tu dong kich hoat khi nguoi dung yeu cau code tinh nang, viet/chay test, sua bug, debug, refactor hoac commit/push/tao PR tren bat ky codebase nao."
---

# /dev-core — Kỷ Luật Code, Kiểm Thử & Kỹ Thuật Dùng Chung (Mọi Dự Án)

Bộ kỷ luật lập trình thuần túy (100% Polyglot), chạy độc lập cho **mọi quy mô và ngôn ngữ** (Script 50 dòng, Web nhỏ `quick-ship`, AI/OCR/Auto Trade `ai-eval-lab`, hay hệ thống lớn `ooad-sdlc`).

> **Nguyên tắc Progressive Disclosure:** Chỉ nạp đúng file `references/<subcommand>.md` khớp tác vụ hiện tại (riêng `feature-build`, `fast-fix`, `refactor` được phép gọi nối tiếp `references/test-code.md` ở bước kiểm chứng).

## Lệnh & Định tuyến Nhanh (5 Subcommands)

| Lệnh | File tham chiếu | Khi nào kích hoạt | Độ tự do (Degrees of Freedom) |
|---|---|---|---|
| `/dev-core feature-build` | [references/feature-build.md](references/feature-build.md) | Triển khai 1 tính năng / task `W#-Tn` / lát cắt mới — tự thích ứng theo spec, kết thúc bằng gọi `test-code` | Vừa (bám spec + `ponytail` + `test-code`) |
| `/dev-core test-code` | [references/test-code.md](references/test-code.md) | Viết & chạy Unit/Integration/Playwright/Chrome test, Shift-Left Security Smoke Check & **Smart Video Evidence** | Chặt (0 skip test, báo cáo Pass/Fail thật) |
| `/dev-core fast-fix` | [references/fast-fix.md](references/fast-fix.md) | Debug lỗi, crash, test fail — kỷ luật **4 bước tìm Root Cause** + gọi `test-code` & xuất video chứng minh | Chặt (tái hiện → root cause → diff tối thiểu → `test-code` + video) |
| `/dev-core refactor` | [references/refactor.md](references/refactor.md) | Dọn code smell, tách hàm/module — **Zero-Behavior-Change** + gọi `test-code` & xuất video chứng minh | Chặt (Characterization Test → refactor → `test-code` + video) |
| `/dev-core git-flow` | [references/git-flow.md](references/git-flow.md) | Tạo nhánh GitHub Flow, quét chặn lộ secret/video nặng, đề xuất **3 Conventional Commits (EN)** & PR checklist | Chặt (chặn tuyệt đối commit secret/file rác) |

## Cách Phối hợp với Các Skill Dự án

```text
[ooad-sdlc]     Pha 0–5 (Spec/Plan + Test/Sec Tags) ──► /dev-core (feature-build/fast-fix/refactor -> test-code + Video) ──► Pha 7 (Rollup + Video Plan + security-hunt) ──► Pha 8
[quick-ship]    Discuss → MINI_SPEC                 ──► /dev-core (feature-build / fast-fix / test-code / git-flow)      ──► Verify → Ship
[ai-eval-lab]   PIPELINE_SPEC                       ──► /dev-core (feature-build / test-code / fast-fix / refactor)      ──► eval-loop (Metrics Gate)
[security-hunt] Shift-Left Security                 ──► Gọi smoke check cục bộ từ test-code khi task chạm Auth/Tiền/Kho/Upload/LLM
[Script/Nhỏ]    Không cần spec                      ──► /dev-core trực tiếp (ponytail + graphify-first)
```

## Quy tắc Cốt lõi (Bắt buộc mọi subcommand)

1. **Đọc đúng file reference tương ứng** theo bảng trên trước khi hành động.
2. **Làm rõ yêu cầu & Tra cứu Web qua skill `deep-clarify` (chế độ `light`):**
   - Nếu task đã có spec chi tiết (`Plan_WeekN`, `Solo_Plan`, `MINI_SPEC`, `PIPELINE_SPEC`) hoặc là lỗi rõ ràng → thực thi ngay.
   - Nếu yêu cầu còn thiếu quyết định quan trọng (thư viện ngoài spec, AI/LLM provider, hành vi biên, phạm vi sửa lớn) hoặc gặp lỗi/API phiên bản mới/dịch vụ thứ 3 → **gọi skill `deep-clarify` (chế độ `light`)** để `search_web` có mục tiêu và hỏi bằng `ask_question` tới khi hết điểm mù, **tuyệt đối không tự áp đặt** (như tự chọn OpenAI hay cài package lạ).
3. **Định vị code tiết kiệm token (`graphify-first.md`):**
   - Sửa nhỏ / đã biết tên hàm, file → dùng `rg -n` hoặc `Select-String`, chỉ đọc 50–150 dòng quanh vùng sửa.
   - Dò luồng xuyên nhiều module → kiểm tra `graphify-out/` (`graphify query "<câu hỏi>" --budget 1500` hoặc `GRAPH_REPORT.md`, **cấm đọc `graph.json`**).
   - Chỉ chạy `graphify update .` khi thêm/xóa file hoặc đổi cấu trúc/chữ ký công khai.
4. **Code tối giản & an toàn (`ponytail.md` + `security-standards.md`):**
   - Tái sử dụng helper/component sẵn có; không đẻ abstraction/wrapper thừa; comment tiếng Việt giải thích *tại sao* ở đoạn logic phức tạp.
   - Không bao giờ hardcode API Key/secret; validate dữ liệu tại tầng biên; mọi lời gọi API ngoài phải có `timeout` rõ ràng.
5. **Cổng duyệt thông minh (Smart Gate):**
   - `fast-fix`, `test-code`, sửa nhỏ, hoặc task đã có spec rõ → làm thẳng luôn.
   - `refactor` vừa/lớn (≥ 2 file hoặc đổi chữ ký công khai) hoặc `feature-build` đụng ≥ 2 module / đổi DB schema → trình bày **Micro-Plan 5–8 dòng** chờ duyệt trước khi sửa.
6. **Kiểm chứng bắt buộc qua `test-code` + Smart Video Evidence:**
   - Mọi lượt `feature-build`, `fast-fix`, `refactor` kết thúc bằng chạy quy trình `references/test-code.md`:
     - **Task có UI / Fullstack Web:** Chạy test tự động (Playwright / Chrome DevTools MCP) + **xuất video bằng chứng** vào `tests/evidence/videos/<feature|fix|refactor>/`.
     - **Task thuần BE / API / CLI:** Chạy automated test + xuất log/report vào `tests/evidence/reports/`.
   - Không in nguyên file code vào chat — chỉ trả tóm tắt + diff ngắn kèm link file/video và **1–2 dòng cuối nêu rõ phần đã bỏ qua / rủi ro cần lưu ý**.

## Anti-Patterns (Cấm tuyệt đối)

- **Tự ý chọn dịch vụ/thư viện ngoài spec** (như tự áp đặt OpenAI, Redis, SDK nặng) mà không hỏi qua `ask_question`.
- **Bê nguyên quy trình nặng vào việc nhỏ:** Không tự ý bắt tạo BFD/UC/RDM/Plan_WeekN khi repo không phải dự án `ooad-sdlc`.
- **Shotgun Debugging:** Đoán mò rồi sửa 4–5 chỗ cùng lúc không có bằng chứng tái hiện lỗi.
- **Trộn việc trong 1 commit/PR:** Vừa sửa bug vừa nhân tiện refactor lan man hoặc thêm tính năng ngoài yêu cầu.
- **Bỏ qua `test-code` / Video:** Báo "xong" `feature-build`, `fast-fix`, `refactor` mà chưa chạy kiểm chứng thực tế hoặc thiếu video chứng minh cho thay đổi có UI.

## Quality Gate (Trước khi kết thúc lượt)

- [ ] Đã nạp đúng `references/<subcommand>.md` (và `references/test-code.md` khi kiểm chứng).
- [ ] Không có giả định ngầm về thư viện/provider chưa được người dùng xác nhận.
- [ ] Đã kiểm tra toàn bộ caller bị ảnh hưởng và không làm gãy tính năng cũ.
- [ ] Đã chạy `test-code` (Build/Lint/Test + Shift-Left Security Smoke Check nếu cần + Smart Video Evidence cho UI).
- [ ] Không lọt secret, `.env`, key cá nhân hay file video nặng chưa ignore vào `git diff`.
- [ ] Đã ghi rõ 1–2 dòng cuối về phần chưa kiểm tra hoặc rủi ro tồn đọng (nếu có).
