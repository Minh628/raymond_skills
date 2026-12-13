---
name: quick-ship
description: "Lam nhanh nhung code sach & UI dep cho web/landing/tool/dashboard 1-5 man hinh (Ngay 1 MVP: Mini Blueprint + UI Studio 4 buoc + Video UI). Khong dung cho do an lon da vai tro (ooad-sdlc) hay AI/OCR/Auto Trade (ai-eval-lab)."
---

# /quick-ship — Làm Nhanh, Code Sạch & UI Có Bản Sắc (1–5 Màn Hình)

> **Vòng đời:** Lo **Ngày 1 (`0 → 1` MVP)**. Từ **Ngày 2+** (thêm feature/fix/refactor) bàn giao sang `dev-core` (đọc `docs/MINI_SPEC.md`). Nếu phình `> 5` màn hoặc `≥ 2` vai trò phức tạp → giữ `core/` nâng lên `ooad-sdlc`.

## 5 Bước (`Discuss → Mini Blueprint → Execute → Verify → Ship`)

### 1. Discuss (0 giả định ngầm)
> **Pre-Flight (`deep-clarify` `targeted`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`targeted`** tập trung làm rõ: người dùng cuối & 1–3 luồng chính, nguồn dữ liệu/tích hợp (cấm tự chọn AI provider/DB trả phí), gu thẩm mỹ/web mẫu tham khảo, đích chạy & bất biến cứng. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

1. Người dùng cuối & 1–3 luồng chính.
2. Nguồn dữ liệu / tích hợp *(CẤM tự chọn AI provider, DB hay dịch vụ trả phí)*.
3. Gu thẩm mỹ / web mẫu tham khảo (nếu có UI).
4. Đích chạy (local 1 lệnh / deploy tĩnh) & bất biến cứng (VD: Read-Only, rate-limit...).

### 2. Mini Spec + Architecture Blueprint (`docs/MINI_SPEC.md` ≤ 80 dòng)
Chốt nhanh rồi **dừng chờ người dùng duyệt (~10s)** trước khi viết code *(tool siêu nhỏ `≤ 150–200 dòng` ít logic → giữ gọn 1–2 file, vẫn tách hàm pure lên đầu)*:

```markdown
# MINI SPEC — <Tên dự án>
- **Mục tiêu:** <1 câu> | **Stack:** <tối giản nhất> | **Dữ liệu:** <nguồn dữ liệu>

## 1. Phạm vi cốt lõi (1–5 màn hình / chức năng)
1. <Luồng chính 1>
2. <Luồng chính 2>

## 2. OOAD Lite — Domain, Trạng thái & Bất biến (5–8 dòng)
- **Entities:** `<VD: Course, ScheduleSlot, WatchRule>`
- **State Transitions hợp lệ:** `<VD: IDLE -> POLLING -> ALERTED | ERROR>`
- **Invariants bất biến:** `<VD: Read-Only 100%, interval >= 15s, total >= 0>`

## 3. Mini Architecture Blueprint (Trần ≤ 250–300 dòng/file — Cấm God-file & utils rác)
- `src/core/` (Pure Logic, 0 I/O, 0 DOM — dễ unit test & giữ nguyên khi nâng cấp OOAD): `<file1>`
- `src/adapters/` (API / LocalStorage / Bridge — mỏng, có timeout & parse biên): `<file2>`
- `src/ui/` hoặc `src/features/<slice>/` (CSS `tokens.css`/`base.css`/`<slice>.css` & module UI tách state khỏi DOM): `<file3>`

## 4. KHÔNG làm ở bản này (Non-Goals)
- <Liệt kê rõ thứ cố tình bỏ qua để chống phình việc>

## 5. Tiêu chí xong (Definition of Done)
- [ ] Pure Core Unit Tests pass (Happy Path + Edge Cases/Invariants)
- [ ] Build/Chạy 1 lệnh xanh, 0 lỗi Console/Network, Desktop + Mobile (375px) + **Video Evidence** (nếu có UI)
```

### 3. Execute (Clean Code + Quick UI Studio)
- **Có UI → BẮT BUỘC đọc `references/ui-studio.md`** (4 bước: mẫu UI thật → Tokens + dữ liệu thật 0 Lorem Ipsum → 2-Pass Anti-AI-Slop → 4 trạng thái `Loading/Empty/Error/Success`).
- **Kỷ luật code:** `core/` 0 I/O/DOM; trần `≤ 250–300 dòng/file`; cấm biến global rác/`utils` ôm đồm; 0 hardcode secret; cấm `innerHTML` nối chuỗi dữ liệu người dùng (chống XSS).
- **Self-Review Diff Pass** trước khi test.

### 4. Verify (Soft Hook `dev-core` `test-code` hoặc tự chạy)
- [ ] **Pure Core Unit:** `≥ 1` Happy Path + `≥ 2` Edge Cases/Invariants (0 mock DOM/mạng).
- [ ] **Build / Chạy 1 lệnh:** Exit code `0`.
- [ ] **UI & Video Evidence:** Màn mới/luồng tương tác kiểm trên trình duyệt thật (Playwright `recordVideo` hoặc Chrome DevTools MCP `screencast_start`/`stop`) Desktop `1440px` + Mobile `375px`, 4 trạng thái, 0 lỗi Console/5xx → lưu `tests/evidence/videos/feature/` *(sửa copy/CSS tĩnh nhỏ miễn video)*.
- [ ] **Security Smoke** (nếu có Auth/API): secret, XSS, IDOR/Mass Assignment *(Soft Hook `security-hunt` khi cần)*.

### 5. Ship & Quality Gate
- Chạy local 1 lệnh + `README.md` (10–15 dòng) + `.env.example` (nếu có) + Soft Hook `/dev-core git-flow`.
- **Cấm:** God-file 500–1,000 dòng; nhảy vào code không có `MINI_SPEC.md`; AI Slop/Lorem Ipsum; Over-engineering (60 UC cho tool 2 màn); thiếu Unit/Video UI.
- **Chốt cuối:** Nêu 1–2 dòng phần bỏ qua/giới hạn & hướng nâng cấp.
