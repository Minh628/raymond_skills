# QUICK UI STUDIO — Quy Trình Thiết Kế & Code UI Nhanh, Đẹp, Sạch (4 Bước)

> **Mục tiêu:** Mang tinh hoa thẩm mỹ & tư duy sản phẩm của `ui-prototype` vào các dự án nhanh (`quick-ship`) và mini-UI quản trị/review (`ai-eval-lab`) — **đẹp như designer làm, dữ liệu thật 100%, code CSS/Component sạch dễ bảo trì (0 God-file)**, chạy độc lập trên mọi AI/IDE.

---

## Bước 1 — Web UI Reference Mining (`search_web`) & Chốt Design Tokens

Không tự bịa giao diện theo quán tính AI đại trà. Trước khi viết 1 dòng CSS/HTML:
1. **Tìm mẫu giao diện thực tế đúng ngành bằng `search_web`:**
   - Tra 2–3 sản phẩm/design system nổi bật cùng lĩnh vực (VD: Linear/Raycast cho developer tool, Stripe/Mercury cho tài chính/trading dashboard, Notion/Cron cho lịch học/năng suất, sản phẩm thật trên Mobbin/Dribbble/Awwwards).
   - Ghi nhận **3 chi tiết học được** (bố cục thông tin chính, mật độ hiển thị, cách nhấn hành động quan trọng) — **không sao chép mù**, chỉ lấy cấu trúc & chất liệu phù hợp bài toán.
2. **Chốt Design Brief 6 dòng (Design Tokens):**
   - **Bảng màu (4–6 mã hex có tên vai trò):** `--bg`, `--surface`, `--text`, `--text-muted`, `--accent`, `--danger/--success` (tương phản chữ ≥ 4.5:1 chuẩn WCAG AA).
   - **Typography (1–2 font hỗ trợ tiếng Việt hoàn hảo — không vỡ dấu):** VD `Be Vietnam Pro`, `Plus Jakarta Sans`, `Inter`, `IBM Plex Sans/Mono`, `Newsreader` (khi hợp biên tập). Dùng `tabular-nums` cho mọi cột số/tiền/giờ.
   - **Bố cục & Nhịp khoảng trắng:** Left/Center alignment rõ ràng, chiều dài dòng văn bản < 80 ký tự.
   - **1 Signature Moment duy nhất:** Chọn đúng **1 điểm nhấn tương tác** gắn đặc thù sản phẩm (VD: Ghost Preview khi hover lịch, thanh lọc tức thì có phím tắt, bảng so sánh diff màu sắc rõ ràng), giữ mọi thứ xung quanh tĩnh lặng và kỷ luật.

---

## Bước 2 — Dữ Liệu Mẫu Thật & 2-Pass Anti-AI-Slop

1. **Dữ liệu thật 100% (CẤM Lorem Ipsum):**
   - Dùng `search_web` hoặc ngữ cảnh ngành của bài toán để tạo bộ dữ liệu mẫu sống động (tên môn/sản phẩm thật, giá/mã/ngày giờ hợp lý, câu chữ tự nhiên theo giọng người dùng cuối).
   - Đặt bộ dữ liệu mẫu vào 1 file riêng (`src/data/fixtures.*`), không hardcode rải rác trong file UI.
2. **Lượt 2 — Tự phản biện chống "AI Slop" trước khi code:**
   Tự rà Design Brief và **cắt bỏ ngay** các dấu hiệu giao diện AI đại trà nếu không được yêu cầu cụ thể:
   - [ ] Cắt card bo góc giống hệt nhau với đổ bóng xám mờ `rgba(0,0,0,.1)` bọc mọi thứ.
   - [ ] Cắt gradient tím/xanh vô nghĩa hoặc hiệu ứng fade-up lặp lại ở mọi section.
   - [ ] Cắt nhãn eyebrow ALL-CAPS, chuỗi chấm giữa (`A · B · C`), số thứ tự trang trí (`01 / 02 / 03`) cho nội dung không phải quy trình.
   - [ ] Copywriting chủ động theo hành động thật (*"Lưu thay đổi"*, *"Xuất CSV"* thay vì *"Submit"* mơ hồ).
   *(Soft Hook: nếu môi trường có skill `frontend-design`, áp dụng song song nguyên tắc thẩm mỹ sâu hơn của nó.)*

---

## Bước 3 — Kiến Trúc CSS & UI Component Sạch (Anti-God-File)

Tuyệt đối **KHÔNG** dồn toàn bộ style vào 1 file `app.css` 1,000 dòng hay trộn state + DOM vào 1 file `app.js` 800 dòng:

1. **Phân tách CSS sạch (trần ≤ 250 dòng/file):**
   - `styles/tokens.css`: Toàn bộ CSS Custom Properties (màu light/dark, font, spacing scale, radius, z-index).
   - `styles/base.css`: Reset gọn, typography, layout khung chung (header/sidebar/grid).
   - `styles/components.css` hoặc `features/<slice>/<slice>.css`: Style cục bộ theo từng khối/tính năng (nếu dùng Tailwind/CSS Modules thì tách theo component nhỏ).
2. **Tách State & Rendering khỏi Business Logic:**
   - Logic tính toán/lọc/sắp xếp/kiểm tra hợp lệ nằm ở `src/core/` (0 chạm DOM).
   - State quản lý tập trung rõ ràng (một nguồn chân lý), truyền vào hàm/component render thuần túy.
   - **Chống XSS:** Dùng `textContent` / DOM API / framework escaping; cấm nối chuỗi HTML thô (`innerHTML`) với dữ liệu người dùng hoặc API chưa sanitize.
3. **Cấu trúc UI dễ nâng cấp lên `ooad-sdlc` / Production:**
   - Gọi dữ liệu qua 1 lớp `adapters/` (dù ban đầu đọc JSON/LocalStorage) → sau này đổi sang REST/GraphQL API chỉ cần thay file adapter, **0 phải sửa UI và `core/`**.

---

## Bước 4 — 4 Trạng Thái UI Bắt Buộc, A11y & Video Kiểm Chứng

Mọi màn hình/widget có dữ liệu hoặc tương tác đều phải hoàn thiện đủ 4 trạng thái:
1. **`Loading`:** Skeleton/spinner gọn + disable nút submit đang gửi (chống double-click).
2. **`Empty`:** Phân biệt rõ *chưa có dữ liệu* (kèm nút hành động chính mời người dùng bắt đầu) vs *không khớp bộ lọc* (kèm nút xóa bộ lọc).
3. **`Error`:** Nêu rõ chuyện gì lỗi và cách khắc phục + nút thử lại (tuyệt đối 0 lộ stack trace hay mã lỗi thô).
4. **`Success`:** Hiển thị rõ ràng, phản hồi trực quan tức thì (toast/badge đồng nhất từ vựng với nút bấm).

- **A11y & Responsive tối thiểu:** Chạy đẹp trên Desktop (`1440px`) và Mobile (`375px`, 0 `overflow-x`), hỗ trợ `Esc` đóng modal, phím focus rõ, gán `label`/`aria-label` chuẩn để Playwright bắt locator bền vững.
- **Kiểm chứng trực quan + Video Evidence:** Màn hình mới / luồng tương tác bắt buộc chạy thật trên trình duyệt (Playwright `recordVideo` hoặc Chrome DevTools MCP `screencast`), xác nhận 0 lỗi Console/Network, lưu video vào `tests/evidence/videos/feature/` *(sửa copy/CSS tĩnh nhỏ chỉ cần Build + 0 lỗi Console + screenshot nếu cần)*.
