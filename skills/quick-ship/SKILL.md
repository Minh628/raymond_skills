---
name: quick-ship
description: "Quy trinh lam nhanh nhung CODE SACH & UI DEP cho website nho, landing page, tool mini, dashboard 1-5 man hinh (Mini Architecture Blueprint + OOAD Lite + Quick UI Studio 4 buoc + Video Evidence, doc lap moi AI/IDE). Khong dung cho do an lon da vai tro (ooad-sdlc) hay AI/OCR/Auto Trade (ai-eval-lab)."
---

# /quick-ship — Làm Nhanh, Code Chuẩn Kiến Trúc & UI Có Bản Sắc

Quy trình **tốc độ cao nhưng KHÔNG code bừa "chạy được cho có"** (100% độc lập, chạy trên mọi AI/IDE): bỏ giấy tờ UML nặng nề nhưng **giữ chặt kỷ luật kiến trúc sạch** (Mini Blueprint + OOAD Lite + Vertical Slice + Pure Core/Shell) để sản phẩm chạy thật trong vài chục phút–vài giờ mà **sau này đọc cực sướng, dễ bảo trì và nâng cấp thẳng lên `ooad-sdlc` không cần đập bỏ viết lại**.

> **Phạm vi & Vòng đời:** Lo **Ngày 1 (`0 → 1` MVP)** cho Landing page, Portfolio, Tool tiện ích, Mini Web App / Dashboard 1–5 màn hình, Extension, Script UI.
> **Bàn giao Ngày 2+ & Ngưỡng nâng cấp:** Sau khi MVP chạy xong, việc **thêm tính năng / sửa bug / refactor** ở Ngày 2+ chuyển sang Soft Hook `dev-core` (`feature-build` đọc `docs/MINI_SPEC.md`, `fast-fix`, `refactor`). Nếu dự án phình lên **> 5 màn hình, ≥ 2 vai trò phân quyền phức tạp hoặc nhiều bảng giao dịch tiền bạc** → giữ nguyên `core/` và nâng cấp thẳng sang `ooad-sdlc`.

---

## Vòng Lặp 5 Bước (`Discuss → Blueprint Spec → Execute → Verify → Ship`)

### Bước 1 — Discuss (Làm rõ 4 trục sống còn — 0 giả định ngầm)
*(Soft Hook: nếu môi trường có `deep-clarify` thì gọi chế độ `targeted`; nếu không có thì tự `search_web` khi chạm công nghệ/API mới và hỏi trực tiếp bằng `ask_question`)*:
1. **Mục tiêu & Người dùng cuối:** Ai dùng và 1–3 luồng chính họ cần hoàn thành?
2. **Nguồn dữ liệu & Tích hợp:** Tĩnh (JSON/MD) / LocalStorage / SQLite / API ngoài? *(CẤM tự áp đặt AI provider, DB hay dịch vụ trả phí chưa hỏi).*
3. **Gu thẩm mỹ (nếu có UI):** Phong cách/ngành hàng hoặc website mẫu tham khảo (sẽ khai thác tiếp ở `references/ui-studio.md`).
4. **Đích chạy & Ràng buộc cứng:** Local 1 lệnh hay deploy tĩnh (Vercel/Cloudflare/GitHub Pages), và các quy tắc bất biến (VD: Read-Only, giới hạn tần suất request...).

---

### Bước 2 — Mini Spec + Architecture Blueprint (`docs/MINI_SPEC.md` ≤ 80 dòng)

> **CHỐNG GOD-FILE (Bắt buộc trước khi viết 1 dòng code):** Tuyệt đối không nhảy thẳng vào viết 1 file `app.js` 800 dòng hay `app.css` 1,000 dòng. Chốt nhanh `docs/MINI_SPEC.md` với đủ 5 mục gọn gàng rồi **dừng chờ người dùng liếc duyệt (~10 giây)**:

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
- `src/core/` (Pure Logic, 0 I/O, 0 DOM — dễ unit test & giữ nguyên khi nâng cấp OOAD):
  - `<file1>`: <1 dòng vai trò>
- `src/adapters/` (API / LocalStorage / Bridge — mỏng, có timeout & parse biên):
  - `<file2>`: <1 dòng vai trò>
- `src/ui/` hoặc `src/features/<slice>/` (Tách CSS `tokens.css` / `base.css` / `<slice>.css` & module UI tách state khỏi DOM):
  - `<file3>`: <1 dòng vai trò>

## 4. KHÔNG làm ở bản này (Non-Goals)
- <Liệt kê rõ thứ cố tình bỏ qua để chống phình việc>

## 5. Tiêu chí xong (Definition of Done)
- [ ] Pure Core Unit Tests pass (Happy Path + Edge Cases/Invariants)
- [ ] Build/Chạy 1 lệnh xanh, 0 lỗi Console/Network, Desktop + Mobile (375px) + **Video Evidence** (nếu có UI)
```

---

### Bước 3 — Execute (Code Sạch Theo Vertical Slice + Quick UI Studio)

1. **Nếu dự án có UI → BẮT BUỘC mở đọc [`references/ui-studio.md`](references/ui-studio.md)** để thực thi **Quick UI Studio 4 bước** (tìm mẫu UI thật trên mạng → Design Tokens + dữ liệu thật 0 Lorem Ipsum → 2-Pass Anti-AI-Slop → tách CSS/Component sạch + 4 trạng thái UI). *(Dự án thuần CLI/script bỏ qua file này để tiết kiệm context).*
2. **Kỷ luật Code Sạch (Chống nợ kỹ thuật & Chống tách thừa):**
   - **Ngưỡng phân tầng:** Tool/landing siêu nhỏ **≤ 150–200 dòng ít logic** → giữ gọn 1–2 file (vẫn tách hàm thuần ở đầu file, không đẻ 3 thư mục rỗng); có logic nghiệp vụ phi tầm thường hoặc ≥ 2 màn / > 200 dòng → tách đủ `core/` + `adapters/` + `ui/`.
   - **Pure Core tách tuyệt đối khỏi DOM/API/Storage:** Mọi thuật toán, tính toán, lọc, kiểm tra trùng/lỗi nằm trong hàm/thư mục `core/` thuần túy; `adapters/` & `ui/` chỉ gọi `core/`.
   - **Cấm God-file & Biến Global rác:** Mọi file code & CSS giữ **≤ 250–300 dòng**; dùng ES Modules / cấu trúc module chuẩn của ngôn ngữ (cấm nhét hết vào `window.GlobalApp` hay `utils.js` 300 dòng ôm đồm).
   - **An toàn tối thiểu:** Không hardcode secret; validate/parse input ở tầng biên; không dùng `innerHTML` nối chuỗi trực tiếp với dữ liệu người dùng (chống XSS).
3. **Self-Review Diff Pass:** Kiểm tra nhanh không file nào > 300 dòng, không trộn I/O vào `core/`, không sót `console.log`/code chết trước khi sang Bước 4.

---

### Bước 4 — Verify (Pure Core Unit + Browser + Video Evidence Bắt Buộc)

*(Soft Hook: nếu môi trường có `dev-core`, dùng quy trình `test-code`; nếu chạy độc lập, tự thực thi đủ 4 mục sau)*:
- [ ] **Pure Core Unit Tests xanh:** Tối thiểu **1 Happy Path + 2 Edge Cases/Invariants** chạy thật trong mili-giây (0 mock DOM/mạng).
- [ ] **Build / Type-check xanh:** Lệnh build/chạy trả exit code `0`.
- [ ] **Kiểm chứng UI thực tế + Video Evidence (Theo ngưỡng UI):** Màn hình mới / luồng tương tác UI bắt buộc kiểm trên trình duyệt thật (Playwright `recordVideo` hoặc Chrome DevTools MCP `screencast_start`/`stop`) cả Desktop (`1440px`) và Mobile (`375px`), đủ 4 trạng thái UI, **0 lỗi Console đỏ / Network 5xx**, lưu video vào `tests/evidence/videos/feature/` *(sửa copy/CSS tĩnh nhỏ chỉ cần Build + 0 lỗi Console + screenshot nếu cần)*.
- [ ] **Security Smoke Check (nếu có Auth/API công khai):** Kiểm nhanh lộ secret, XSS, IDOR/Mass Assignment *(Soft Hook `security-hunt` khi cần)*.

---

### Bước 5 — Ship & OOAD Upgrade Path

1. Đảm bảo chạy local gọn trong **1 lệnh** + `README.md` ngắn (10–15 dòng) + `.env.example` (nếu có biến môi trường).
2. Deploy nhanh đúng loại (Vercel / Cloudflare Pages / Netlify / GitHub Pages cho web tĩnh; 1 script/binary cho CLI).
3. *(Soft Hook)* Dùng `/dev-core git-flow` để chặn lộ secret/video nặng và sinh 3 Conventional Commits sạch.

---

## Anti-Patterns (Cấm Tuyệt Đối)

- **Code kiểu "chạy được cho có" (God-file Monolith):** Dồn 500–1,000 dòng JS/CSS/Script vào 1 file duy nhất, trộn state + DOM + API + logic khiến không thể đọc, test hay nâng cấp lên OOAD.
- **Nhảy vào code không có Mini Architecture Blueprint:** Thiếu sơ đồ file và Invariants trong `docs/MINI_SPEC.md`.
- **UI kiểu AI Slop + Lorem Ipsum:** Dùng card bo giống hệt nhau, gradient đại trà, dữ liệu giả `"Sản phẩm A"`, thiếu trạng thái `Empty`/`Error`.
- **Over-Engineering ngược lại:** Vẽ 60 Use Case, dựng Docker/Kubernetes/Microservices cho tool 2 màn hình.
- **Bỏ qua Unit Test hoặc Video Evidence cho UI.**

## Quality Gate (Trước Khi Bàn Giao)

- [ ] `docs/MINI_SPEC.md` ≤ 80 dòng, có đủ **OOAD Lite (Entities/States/Invariants)** + **Mini Architecture Blueprint** + **Non-Goals**.
- [ ] Không có file code/CSS nào vượt trần God-file (~300 dòng); `core/` thuần túy 0 I/O/DOM.
- [ ] Nếu có UI: đã qua **Quick UI Studio 4 bước** (có tham chiếu UI thật/Design Tokens, dữ liệu thật 0 Lorem Ipsum, đủ 4 trạng thái UI, **có Video Evidence**).
- [ ] Pure Core Unit Tests + Build xanh, 0 lỗi Console/Network cả Desktop & Mobile.
- [ ] Chốt 1–2 dòng cuối nêu phần đã bỏ qua / giới hạn hiện tại và hướng nâng cấp nếu mở rộng.
