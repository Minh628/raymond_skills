# TRIỂN KHAI TÍNH NĂNG (`feature-build`)

> **Mục tiêu:** Xây dựng 1 tính năng / lát cắt dọc hoàn chỉnh (Backend, Frontend, CLI, Pipeline hoặc Fullstack — **100% Polyglot**) có **kiến trúc sạch, dễ bảo trì, dễ nâng cấp lên hệ thống lớn**, ít code thừa nhất và được kiểm chứng thực tế kèm Video Evidence (nếu có UI).

---

## Bước 1 — Nạp Ngữ Cảnh Chọn Lọc (Auto-Detect Spec & Low-Context Read)

1. **Tự nhận diện nguồn Spec đang có trong repo (không khóa cứng tên quy trình):**
   - Nếu có kế hoạch Sprint/Task (`docs/plans/*.md`) → đọc đúng task hiện tại + chỉ tra các mã `[Refs: ...]` liên quan bằng `rg` (`<= 150 dòng/mục`).
   - Nếu có `docs/MINI_SPEC.md` (nhận bàn giao Ngày 2+ từ `quick-ship`) hoặc `docs/PIPELINE_SPEC.md` → đọc đúng mục phạm vi, **Invariants**, **Non-Goals** và **I/O Contract**.
   - Nếu không có spec (task/script lẻ) → bám thẳng yêu cầu người dùng; nếu còn điểm mở (provider, thư viện, hành vi biên) → hỏi rõ trước (Soft Hook `deep-clarify` chế độ `light`, hoặc hỏi trực tiếp bằng `ask_question` + `search_web` khi chạm API/SDK mới).
2. **Định vị code ít token:** Dùng `rg -n` / `Select-String` (đọc `<= 150 dòng`), hoặc `graphify query --budget 1500` nếu dò luồng xuyên nhiều module. Mở 1 feature mẫu chuẩn nhất trong repo (Golden Reference) để kế thừa 100% quy ước thư mục, error shape và style.

---

## Bước 1.5 — Mini Code Blueprint (BẮT BUỘC Trước Khi Viết Code Mới)

> **Chống bệnh "cắm đầu viết bừa thành God-file":** Trước khi tạo/sửa tính năng mới (hoặc đụng ≥ 2 file / đổi schema / logic phức tạp), lập **Mini Code Blueprint 8–12 dòng** (nếu task ≥ 2 module hoặc chưa có spec khóa cấu trúc thì **dừng chờ người dùng duyệt nhanh**). *(Tác vụ/script nhỏ ≤ 150–200 dòng ít logic: giữ gọn 1–2 file có hàm pure ở trên, không tách 3 thư mục máy móc.)*

```markdown
### Mini Code Blueprint — <Tên tính năng>
- **OOAD Lite (Domain & Invariants):**
  - Entities / Value Objects: `<VD: ScheduleSlot, CourseGroup>`
  - State Transitions hợp lệ: `<VD: DRAFT -> CONFIRMED -> CANCELLED (cấm nhảy ngược)>`
  - Invariants bất biến: `<VD: total >= 0, endMin > startMin, Read-Only GUARD-01>`
- **Cấu trúc Vertical Slice (trần ≤ 250–300 dòng/file, cấm God-file & utils rác):**
  - `contracts/` (hoặc đầu file): `<DTO / Types / Interface công khai>`
  - `core/`: `<Pure logic 0 I/O — tính toán, state transition, validation domain>`
  - `shell/` hoặc `adapters/` + `ui/`: `<DB/HTTP/Storage/UI mỏng chỉ gọi core>`
- **Tác động & Bảo mật:** `<Caller bị ảnh hưởng | Tag [Sec: IDOR/RBAC/Mass Assignment]>`
- **Kế hoạch Kiểm chứng (`test-code`):** `<Pure Core Unit + API/Int + Video UI nếu có UI>`
```

---

## Bước 2 — Triển Khai Code Sạch (Core/Shell + Tối Giản + An Toàn)

### 2.1. Kỷ luật Cấu trúc & Code Dễ Đọc (Low-Context Engineering)
- **Tách rạch ròi Pure Core vs Imperative Shell:**
  - Mọi quy tắc tính toán, kiểm tra chuyển trạng thái, lọc/xếp lịch, phân tích dữ liệu đặt ở **hàm/module thuần túy** (nhận input + `nowUtc` → trả kết quả/lỗi xác định, **0 DB, 0 HTTP, 0 DOM, 0 đọc global state**).
  - Lớp vỏ (Controller/Route/UI Handler/CLI) chỉ làm 3 việc: *Parse input ở biên → gọi Core → thực thi side-effect (DB/HTTP/DOM)*.
- **OOAD Lite trong code:**
  - *Make Illegal States Unrepresentable:* Dùng Enum / Discriminated Union / Type Guard thay cho chuỗi cờ `isLoading`, `isError`, `isEmpty` mâu thuẫn nhau.
  - *Parse, Don't Validate:* Chuyển dữ liệu thô thành kiểu hợp lệ ngay tầng biên một lần duy nhất.
- **Trần file & Đặt tên:** Mỗi file tập trung 1 trách nhiệm (≤ 250–300 dòng); cấm nhét chung nhiều phân hệ vào `app.js` / `app.css` / `utils.js` / `manager.py`. Đặt public types/exports lên đầu file.
- **Comment tiếng Việt (Why, not What):** Bắt buộc comment tiếng Việt giải thích *tại sao* cho logic nghiệp vụ phức tạp (tiền tệ, khóa đồng thời, múi giờ, state machine, hoặc `shortcut: <giới hạn>, <khi nào nâng cấp>`).

### 2.2. Checklist Backend / Core Engine (Mọi ngôn ngữ)
*(Với CLI/AI Pipeline không có User/Auth: giữ chặt Parse biên, Pure Core, Timeout, Idempotency, `.env`; bỏ qua mục AuthN/AuthZ nếu không áp dụng.)*
- [ ] **Đúng ranh giới module:** Giao tiếp liên module chỉ qua `contracts/` hoặc interface công khai; không chọc thẳng bảng DB/file nội bộ của module khác.
- [ ] **Phòng thủ tầng biên:** Validate kiểu/min-max/enum + **allowlist field** (chống Mass Assignment — cấm bind thẳng `role`, `status`, `totalPrice`, `ownerId` từ body).
- [ ] **AuthN / AuthZ (khi có user):** Đọc identity từ token/session xác thực; kiểm tra cả **Role (RBAC)** lẫn **quyền sở hữu (IDOR)** và trạng thái tài khoản chưa bị khóa cho thao tác nhạy cảm.
- [ ] **State Guard & Atomic Concurrency:** Chuyển trạng thái sai trả `409 Conflict`; tranh chấp kho/tiền/lịch dùng transaction + khóa (`FOR UPDATE` / atomic conditional `UPDATE` / optimistic `version`); **không giữ DB transaction mở khi gọi API ngoài**; hỗ trợ `Idempotency-Key` cho thao tác tạo/callback lặp.
- [ ] **Hiệu năng & Resilience:** Chống N+1 query (`JOIN`/`WHERE IN`), khóa trần `pageSize`, đặt `connect/read timeout` rõ ràng cho mọi lời gọi mạng ngoài; lỗi trả chuẩn thống nhất (0 stack trace/SQL ra client).

### 2.3. Checklist Frontend / UI (Chỉ khi tính năng có giao diện)
- [ ] **Tách sạch theo Slice:** Đặt UI components, state/hooks, API client và CSS của tính năng vào `features/<ten>/` (hoặc tách `tokens.css` / `layout.css` / `features/<slice>.css`, **trần ≤ 250 dòng/file**); tái sử dụng primitives ở `shared/` hoặc `components/`.
- [ ] **Không trộn DOM với Business Logic:** Logic lọc/tính toán/format để ở `core/` thuần túy; UI chỉ đọc state và render an toàn (tránh nối chuỗi `innerHTML` với dữ liệu người dùng gây XSS).
- [ ] **Đủ 4 trạng thái UI:** `Loading` (skeleton + disable nút chống double-submit) — `Empty` (phân biệt chưa có dữ liệu vs không khớp bộ lọc) — `Error` (thông báo rõ cách sửa + nút thử lại, 0 stacktrace) — `Success`.
- [ ] **A11y & Locator bền vững:** Gán `label`/`aria-label` rõ ràng, hỗ trợ `Esc` đóng modal, responsive Desktop (`1440px`) + Mobile (`375px`). *(Soft Hook: cần thiết kế thẩm mỹ mới → tham chiếu `frontend-design` hoặc `quick-ship/references/ui-studio.md`.)*

### 2.4. Independent Self-Review Diff Pass (Bắt Buộc Trước Khi Test)
Chạy `git diff --stat` (hoặc rà các file vừa tạo/sửa) và tự kiểm 4 điểm:
1. Có file nào phình > 300 dòng hoặc trộn I/O vào `core/` không? Nếu có → tách ngay.
2. Mọi caller hiện có còn khớp chữ ký và hành vi không?
3. Có edge-case/invariant nào chưa được khóa trong code không?
4. Có lọt secret, debug log hay abstraction thừa nào không?

---

## Bước 3 — Kiểm Chứng Thực Tế qua `test-code` (Bắt Buộc)

Nạp và chạy trực tiếp [`references/test-code.md`](test-code.md):
1. **Build / Type-check / Lint xanh** theo đúng stack của repo:
   - JS/TS: `npm run build` / `tsc --noEmit` / `npm run lint` | Python: `pyright`/`mypy`, `ruff check .` | Go: `go build ./...`, `go test -race ./...` | Rust: `cargo check`, `cargo clippy -- -D warnings` | Java/C#/PHP/Flutter/C++: lệnh build + analyze tương ứng.
2. **Viết & Chạy Test 3 tầng:**
   - *Pure Core Unit Tests* (0 mock, chạy siêu nhanh — khóa Invariants, State Transitions, tính tiền, edge cases).
   - *Integration / API & Shift-Left Security Smoke Check* (khi đụng DB/API/Auth/IDOR/Mass Assignment).
   - ***Browser E2E + Video Evidence theo ngưỡng UI*** (bắt buộc quay video tại `tests/evidence/videos/feature/` cho màn hình mới hoặc luồng tương tác mới; sửa copy/CSS tĩnh nhỏ chỉ cần Build + 0 lỗi Console + screenshot nếu cần).
3. **Đồng bộ có chọn lọc:** Chỉ chạy `graphify update .` (nếu repo dùng graphify) khi thêm/xóa file hoặc đổi chữ ký công khai; chỉ cập nhật `API_CONTRACT.md`/`README.md` khi đổi contract hoặc cách chạy.

---

## Bước 4 — Báo Cáo Kết Thúc (Ngắn Gọn, 0 In Nguyên File)

- Trả tóm tắt thay đổi + diff trọng tâm + link file code, file test, link video/report tại `tests/evidence/`.
- Chốt **1–2 dòng cuối**: đã verify những gì (Pass/Fail trung thực), phần nào bỏ qua/chưa kiểm tra và rủi ro tồn đọng.
