# PHA 3d: VIBE PROTOTYPE GIAO DIỆN TƯƠNG TÁC SÁNG TẠO (`ui-prototype`)

> **Mục tiêu:** Chuyển hóa bộ đặc tả giấy (`UI_SPEC.md`, `Wireflow.mmd`, `DAC_TA_USE_CASES.md`, `ERD/RDM/Class`, `SEQUENCE_INDEX.md`) thành **một sản phẩm giao diện thật, bấm tương tác được, giàu sáng tạo và mang dấu ấn thiết kế như con người** — đặt tại **`prototype/`** (hoặc đồng bộ **Figma**) **TRƯỚC** khi bước sang Pha 4 (`repo-architecture`) chọn tech stack production và Pha 5 (`sprint-plan`) chia việc.
> **Triết lý:** *Không quan trọng công nghệ production cuối cùng là gì — quan trọng là nhìn thấy thật, bấm thử luồng thật, kiểm chứng đủ nghiệp vụ và có thẩm mỹ độc bản trước khi viết 1 dòng backend!*

---

## 0. Điều kiện đầu vào & Nguyên tắc "Không Làm Như AI Đại Trà"

1. **Nạp Thượng nguồn Chọn lọc (Progressive Disclosure — chống lệch nghiệp vụ):**
   - Đọc đầy đủ: `docs/diagrams/ui-spec/UI_SPEC.md`, `docs/diagrams/ui-spec/Wireflow.mmd`, `docs/diagrams/erd/STATE_MACHINES.md`.
   - Tra cứu có chọn lọc (bằng `rg` hoặc đọc đúng mục) từ: `docs/DAC_TA_NGHIEP_VU.md` (công thức tiền/thuế/ship, vòng đời), `docs/diagrams/usecases/DAC_TA_USE_CASES.md`, `docs/diagrams/rdm/RDM.mmd`, `docs/diagrams/class/CLASS_SPEC.md` và `docs/diagrams/sequences/SEQUENCE_INDEX.md` để đảm bảo **đúng tên trường, đúng trạng thái, đúng công thức nghiệp vụ, đúng phân quyền RBAC**.
2. **Thẩm mỹ độc bản & chống "AI Slop" (Soft Hook `frontend-design`):**
   - *(Soft Hook)* Nếu môi trường có skill **`frontend-design`** thì áp dụng nguyên tắc thẩm mỹ của nó; nếu chạy độc lập, tự thực thi **Design Plan 2 lượt** (tự phản biện & xóa bỏ các khuôn mẫu AI sáo mòn: card bo góc giống hệt nhau, gradient tím/xanh đại trà, eyebrow ALL-CAPS lặp lại, hiệu ứng fade-up mọi section, dữ liệu giả Lorem Ipsum).
   - Khi người dùng chọn Figma *(Soft Hook)*: kết hợp bộ skill **`figma-use` + `figma-generate-design`** nếu có.
3. **Bỏ qua có điều kiện:** Dự án thuần CLI/Engine không có GUI bỏ qua Pha 3d, đi thẳng từ `3c` sang `4 (repo-architecture)`.

---

## 1. Bước 1 — Phỏng vấn Sáng tạo Sâu Đa Vòng & Decision Lock (BẮT BUỘC — Không tự bịa mù)

Trước khi viết 1 dòng UI, **BẮT BUỘC chạy `search_web`** khảo sát xu hướng UI/UX thực tế trong ngành của đề tài, sau đó **gọi tool `ask_question` đa vòng** (không giới hạn cố định 4 câu — hỏi hết các điểm sáng tạo còn mở) để chốt:
1. **Hình thức xuất bản Prototype:**
   - **Web Prototype tương tác (`prototype/` — React/Vite/Tailwind hoặc framework phù hợp):** Khuyên dùng khi muốn code component sạch, tương tác mượt toàn bộ luồng với dữ liệu mock thật, không khóa cứng tech stack Pha 4.
   - **Web Prototype HTML/CSS/JS độc lập (`prototype/`):** Mở thẳng trên trình duyệt, 0 cài đặt (thống nhất đặt tại `prototype/` cùng `PROTOTYPE_NOTES.md`).
   - **Figma Design (`figma-generate-design` / `figma-use`):** Khi cần file thiết kế kéo thả trực tiếp trên Figma (có thể làm song song với Web Prototype).
2. **Cá tính thương hiệu & Gu thẩm mỹ (Brand Vibe):** Đề xuất 2–3 phương án đối lập rõ rệt gắn đúng chất liệu ngành hàng, bảng màu, light/dark mode, phong cách typography — KHÔNG đề xuất kiểu "hiện đại tối giản" chung chung.
3. **Tên thương hiệu & Trải nghiệm điểm nhấn độc bản (Signature Moment):** Chọn 1–2 khoảnh khắc khiến người dùng nhớ ngay (gắn trực tiếp vào đặc thù đề tài thật).
4. **Phạm vi màn hình & Mức độ tương tác:** Toàn bộ `SCR-01..SCR-n` + `SCR-403` hay ưu tiên nhóm màn hình lõi trước; có cần thanh Studio Bar đổi role/4 trạng thái không.
5. **Cổng Khóa Quyết Định (Decision Lock):** Tóm tắt Design Brief (Hình thức, Thương hiệu, Bảng màu/Font, Điểm nhấn, Phạm vi màn hình) → **DỪNG chờ người dùng duyệt (`Accept`)** rồi mới dựng `prototype/` *(trừ khi user nói `fast mode`)*.

---

## 2. Bước 2 — Nghiên cứu Dữ liệu Thật & Thiết kế 2 Lượt (Human Craft)

1. **Tra cứu dữ liệu mẫu thật trên mạng (`search_web`):**
   - **TUYỆT ĐỐI CẤM** dùng *"Lorem ipsum"*, *"Sản phẩm A"*, *"User 1"*, *"100.000đ"* lặp vô hồn.
   - Dùng `search_web` thu thập **dữ liệu thật trong ngành của đề tài** (VD đề tài bán sách: đầu sách thật nổi tiếng tại Việt Nam, tác giả thật, NXB thật, ISBN-13 hợp lệ, giá bìa/giá bán sát thị trường, trích đoạn thật, nhận xét tự nhiên của độc giả Việt).
2. **Thiết kế 2 lượt chống "AI Slop"** *(kết hợp Soft Hook `frontend-design` nếu có)*:
   - **Lượt 1 (Design Brief nội bộ):** Chốt bảng màu 4–6 mã hex có tên vai trò rõ ràng, cặp font chữ có hỗ trợ tiếng Việt hoàn hảo (tránh vỡ dấu!), tỷ lệ chữ/khoảng trắng, bố cục đặc trưng.
   - **Lượt 2 (Tự phản biện chống AI Slop):** Tự kiểm tra xem bản kế hoạch có giống mẫu đại trà AI hay sinh không → chỉnh sửa dứt khoát trước khi code.

---

## 3. Bước 3 — Dựng Prototype Tương tác Khớp 100% Nghiệp vụ (`prototype/`)

Một Prototype đạt chuẩn Pha 3d **KHÔNG PHẢI ảnh tĩnh** — người dùng bấm vào phải cảm nhận được luồng thật từ `Use Case` + `Sequence` + `State Machine` + `RDM`:
1. **Phủ màn hình theo `UI_SPEC.md` (`SCR-01..SCR-n` + `SCR-403`):**
   - Tương tác thật trên state cục bộ (tìm kiếm, lọc đa chiều, thêm/sửa giỏ, áp voucher thật theo công thức `DAC_TA_NGHIEP_VU.md`, đặt đơn có chống double-submit, đếm ngược giữ tồn, gửi đổi/trả tự tính tiền hoàn, duyệt phiếu nhập kho cộng tồn ngay sang Storefront, ghi Audit Log trực tiếp khi thao tác nhạy cảm ở Backoffice).
2. **Thanh Điều khiển Studio gọn gàng (Prototype Studio Bar — thu gọn được):**
   - **Chuyển vai trò tức thì:** `Guest` / `Customer` / `Staff` / `Admin` (tự kích hoạt guard `SCR-403` khi vào trang vượt quyền).
   - **Bật thử 4 trạng thái UI bắt buộc:** `Success` / `Loading` (Skeleton) / `Empty` (phân biệt chưa có dữ liệu vs không khớp bộ lọc) / `Error` (inline + banner thử lại, 0 stacktrace).
   - **Mục lục nhảy nhanh màn hình:** Danh sách `SCR-xx` gắn thẻ `PHk` & `UCk.y` để kiểm duyệt 1-1 với bộ đặc tả.
3. **Kiến trúc file sạch (chống God-file) & WCAG 2.2 AA:**
   - Tách CSS (`tokens.css` / `base.css` / component), tách dữ liệu mẫu thật sang `data/fixtures.*`, giữ mỗi file code/CSS **≤ 250–300 dòng** (không dồn 800 dòng vào 1 file HTML/JS/CSS); cấm nối chuỗi `innerHTML` với dữ liệu động.
   - Định dạng tiền tệ (`120.000 ₫`, `tabular-nums`), thời gian `UTC+7`, badge trạng thái luôn có **Màu + Icon + Nhãn chữ tiếng Việt** khớp `STATE_MACHINES.md`.
   - Hỗ trợ responsive Desktop/Mobile, phím tắt `Esc` đóng modal, tương phản chữ ≥ 4.5:1, không có thao tác chỉ dựa vào kéo-thả.

---

## 4. Bước 4 — Kiểm định Trực quan & Chốt Bản mẫu cho Pha 4

1. Build kiểm tra 0 lỗi (`npm run build` nếu dùng Vite/React).
2. Chạy thực tế trên trình duyệt (`browser` subagent hoặc Chrome DevTools) kiểm tra trực quan: không vỡ layout, tiếng Việt không lỗi font, bấm chạy thông suốt các luồng cốt lõi + đổi vai trò + bật 4 trạng thái + màn `SCR-403`.
3. Lưu tệp `prototype/PROTOTYPE_NOTES.md` (ngắn gọn <= 40 dòng): hướng dẫn chạy 1 lệnh, bảng màu/font đã chốt (Design Tokens) và ghi chú trải nghiệm để **Pha 4 (`repo-architecture`) & Pha 5 (`sprint-plan`) kế thừa nguyên vẹn**.

---

## 5. Checklist Tự Kiểm Định (Quality Gate — 7 Tiêu chí)

- [ ] **1.** Đã phỏng vấn người dùng về gu thẩm mỹ, thương hiệu, điểm nhấn sáng tạo & hình thức xuất bản trước khi dựng?
- [ ] **2.** Đã tra cứu dữ liệu mẫu thật phù hợp ngành (0 Lorem Ipsum, 0 tên giả nhạt nhẽo)?
- [ ] **3.** Thiết kế có bản sắc riêng chống AI Slop (không rơi vào mẫu AI card đại trà), hỗ trợ tiếng Việt mượt mà, không sinh God-file (> 300 dòng)?
- [ ] **4.** Phủ đủ danh mục màn hình `SCR-01..SCR-n` + `SCR-403` theo `UI_SPEC.md`, tương tác thật khớp `StateMachines.mmd` & `STATE_MACHINES.md` + công thức nghiệp vụ?
- [ ] **5.** Có Prototype Studio Bar chuyển nhanh Vai trò (test được `SCR-403`), bật thử 4 trạng thái UI (`Loading`/`Empty`/`Error`/`Success`) & nhảy nhanh `SCR-xx`?
- [ ] **6.** Đã build sạch 0 lỗi và kiểm định trực quan trên trình duyệt thực tế (Desktop + Mobile)?
- [ ] **7.** Có `prototype/PROTOTYPE_NOTES.md` chốt Design Tokens & hướng dẫn mở xem cho Pha 4?

---

## 6. Đầu ra Bắt buộc & Cổng duyệt (Gate)
- Thư mục `prototype/` chạy tương tác mượt (hoặc file Figma đã tạo theo lựa chọn) + `prototype/PROTOTYPE_NOTES.md`.
- **Dừng lại để người dùng bấm trải nghiệm và duyệt (`Accept`)** — nếu muốn tinh chỉnh giao diện thì lặp ngay ở Pha 3d (cực rẻ) trước khi chuyển sang **`/ooad-sdlc repo-architecture`** (Pha 4) để chốt Tech Stack & chia Plan!
