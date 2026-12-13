# PHA 3c: ĐẶC TẢ GIAO DIỆN & UX — UI SPEC (`ui`)

> Chuyển hóa 100% Use Case có tương tác người dùng thành **`docs/diagrams/ui-spec/UI_SPEC.md`** (`SCR-01..SCR-n` + `SCR-403`) và **`docs/diagrams/ui-spec/Wireflow.mmd`** (Mermaid `flowchart LR`).

## 0. Đầu Vào & Pre-Flight Gate
1. Đọc `docs/DAC_TA_NGHIEP_VU.md` (Mục 3–4), `docs/diagrams/usecases/DAC_TA_USE_CASES.md`, `docs/diagrams/sequences/SEQUENCE_INDEX.md`, `docs/diagrams/erd/STATE_MACHINES.md`.
2. **Phủ 100% UC có UI:** Mọi `UCk.y` có tác nhân người dùng phải gắn vào `≥ 1` màn hình `SCR-xx` (UC `Timer`/`Webhook` hiện kết quả trên màn tra cứu). **100% Stack-Agnostic** (cấm `useState`, `onClick`, `/api/v1/...`).
3. **Pre-Flight (`deep-clarify` `targeted`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`targeted`** tập trung làm rõ: nền tảng đích (Desktop-first/Mobile-first/Native/CLI), tách hay gộp Portal vs Backoffice, chế độ xem đặc thù (bảng/lịch/kanban), ngôn ngữ/tiền tệ/múi giờ/export/realtime. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

## 1. Nội Dung Bắt Buộc (`docs/diagrams/ui-spec/`)
*(Dự án thuần CLI/Engine: thay `UI_SPEC.md` bằng `CLI_UX_SPEC.md` với `CMD-01..CMD-n`, flags, `--help`, `stdout`/`stderr`, Exit Codes `0/1/2`.)*

1. **Bảng Danh mục Màn hình (xuất dạng Markdown Table chuẩn cho `SCR-01..SCR-n` + `SCR-403`):** `Mã MH | Tên | PHk | Vai trò | Route | Use Case thực hiện`.
2. **`Wireflow.mmd` (`flowchart LR`):** Luồng chính theo từng vai trò, nhánh chưa đăng nhập (`→ SCR-01`), vượt quyền (`→ SCR-403`) và điểm quay về.
3. **Chi tiết từng màn chính:** Bố cục vùng chức năng, bộ lọc/tìm kiếm, phân trang/grid, modal xác nhận thao tác nhạy cảm; định dạng **Tiền** (`120.000 ₫`, căn phải), **Giờ** (`UTC+7` `DD/MM/YYYY HH:mm`), **Badge trạng thái** (Nhãn + Icon + Màu khớp `STATE_MACHINES.md`).
4. **4 Trạng thái UI bắt buộc cho MỌI màn hình:**
   - `Loading`: Skeleton + **disable nút submit** chống double-submit.
   - `Empty`: Phân biệt *chưa có data* vs *không khớp bộ lọc* + CTA rõ.
   - `Error`: Tiếng Việt rõ cách sửa (0 stacktrace), tách inline validation vs lỗi hệ thống + nút *Thử lại*.
   - `Success`: Dữ liệu nhất quán + phản hồi tức thì (toast/banner).
5. **WCAG 2.2 Level AA tối thiểu:** Tương phản `≥ 4.5:1` (chữ thường) / `3:1` (chữ lớn/icon), không chỉ dùng màu báo trạng thái; vùng chạm `≥ 24×24px` (`44×44px` mobile); bàn phím `Tab/Enter/Esc` + `Focus Not Obscured`; có nút thay thế mọi thao tác kéo-thả; không bắt nhập lại thừa (`Redundant Entry`); `<label>` đầy đủ.
6. **Mobile Native (nếu áp dụng):** Thêm trạng thái `Offline`, Deep Link, luồng xin Permission OS, Safe Area.
7. **Design System:** Bảng màu, typography, spacing, badge thống nhất *(gợi ý `frontend-design` / `figma-*` ở Pha 3d)*.

## 2. Quality Gate & Cổng Duyệt
- [ ] Đủ `docs/diagrams/ui-spec/UI_SPEC.md` + `Wireflow.mmd` (Mermaid `flowchart LR` hợp lệ, có `SCR-403`).
- [ ] Phủ **100% UC chính có tương tác người dùng**; định dạng tiền/`UTC+7`/badge khớp `STATE_MACHINES.md`.
- [ ] Đủ 4 trạng thái UI + WCAG 2.2 AA + 100% Stack-Agnostic.
- **DỪNG chờ `Accept`** → chuyển `/ooad-sdlc ui-prototype` (Web/Mobile) hoặc `/ooad-sdlc repo-architecture` (CLI/Engine).
