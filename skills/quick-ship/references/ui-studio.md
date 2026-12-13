# QUICK UI STUDIO — Thiết Kế & Code UI Nhanh, Đẹp, Sạch (4 Bước)

> UI đẹp có bản sắc, dữ liệu thật 100%, CSS/Component sạch (0 God-file), dùng cho `quick-ship` và Mini-UI `ai-eval-lab`.

## Bước 1 — Reference Mining (`search_web`) & Design Tokens (6 Dòng)
1. **Tra 2–3 sản phẩm thật đúng ngành** qua `search_web` (VD Linear/Raycast, Stripe/Mercury, Notion/Cron, Mobbin/Dribbble) → rút **3 chi tiết cấu trúc/mật độ/CTA** phù hợp (không copy mù).
2. **Design Brief 6 dòng:**
   - **Màu (4–6 hex có vai trò):** `--bg`, `--surface`, `--text`, `--text-muted`, `--accent`, `--danger/--success` (tương phản WCAG AA ≥ 4.5:1).
   - **Typography (1–2 font hỗ trợ tiếng Việt chuẩn):** `Be Vietnam Pro`, `Plus Jakarta Sans`, `Inter`, `IBM Plex Sans/Mono`, `Newsreader`; `tabular-nums` cho số/tiền/giờ.
   - **Bố cục:** Căn lề nhất quán, độ dài dòng < 80 ký tự.
   - **1 Signature Moment duy nhất:** Đúng 1 điểm nhấn tương tác đặc thù sản phẩm (VD Ghost Preview khi hover lịch, thanh lọc phím tắt, diff màu sắc rõ), giữ phần còn lại tĩnh lặng.

## Bước 2 — Dữ Liệu Thật & 2-Pass Anti-AI-Slop
1. **0 Lorem Ipsum:** Dùng `search_web` hoặc ngữ cảnh ngành tạo dữ liệu thật 100% (tên/giá/mã/giờ tự nhiên) đặt gọn vào `src/data/fixtures.*`.
2. **Phản biện cắt "AI Slop"** trước khi code *(Soft Hook `frontend-design` nếu có)*:
   - [ ] Bỏ card bo góc giống hệt nhau đổ bóng xám mờ bọc mọi thứ.
   - [ ] Bỏ gradient tím/xanh vô nghĩa, hiệu ứng fade-up lặp mọi section.
   - [ ] Bỏ eyebrow ALL-CAPS, chuỗi chấm giữa (`A · B · C`), số trang trí `01 / 02 / 03` không phải quy trình.
   - [ ] Copywriting chủ động (*"Lưu thay đổi"*, *"Xuất CSV"* thay vì *"Submit"*).

## Bước 3 — Kiến Trúc CSS & Component Sạch (Anti-God-File)
- **CSS trần `≤ 250 dòng/file`:** `styles/tokens.css` (CSS vars light/dark/spacing/radius/z-index) | `styles/base.css` (reset/type/layout) | `styles/components.css` hoặc `features/<slice>/<slice>.css` *(nếu dùng Tailwind/CSS Modules thì tách theo component nhỏ)*.
- **Tách State & DOM khỏi Logic:** Logic tính/lọc/validate ở `src/core/` (0 DOM); state tập trung một nguồn chân lý; chống XSS (dùng `textContent`/DOM API, cấm nối chuỗi `innerHTML` với dữ liệu ngoài).
- **Adapter mỏng:** Đọc JSON/LocalStorage qua `src/adapters/` để sau này nâng lên API không phải sửa UI hay `core/`.

## Bước 4 — 4 Trạng Thái UI, A11y & Video Evidence
- **Đủ 4 trạng thái:** `Loading` (skeleton + disable nút chống double-click) | `Empty` (chưa có data + CTA vs không khớp lọc + xóa lọc) | `Error` (rõ lý do + cách sửa + thử lại, 0 stacktrace) | `Success` (toast/badge đồng nhất từ vựng).
- **A11y & Responsive:** Desktop `1440px` + Mobile `375px` (0 `overflow-x`), `Esc` đóng modal, focus rõ, `label`/`aria-label` bền vững cho Playwright.
- **Video Evidence:** Màn mới/luồng tương tác → kiểm trên trình duyệt thật (Playwright `recordVideo` / Chrome DevTools MCP `screencast`), 0 lỗi Console/Network, lưu `tests/evidence/videos/feature/` *(sửa copy/CSS tĩnh nhỏ miễn video)*.
