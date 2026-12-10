# PHA 3c: ĐẶC TẢ GIAO DIỆN & TRẢI NGHIỆM NGƯỜI DÙNG — UI SPEC (`ui`)

> **Mục tiêu:** Chuyển hóa toàn bộ hành trình tác nhân từ `docs/diagrams/usecases/DAC_TA_USE_CASES.md` và luồng tương tác từ `docs/diagrams/sequences/` thành bộ đặc tả giao diện hoàn chỉnh chuẩn Chương 7 OOAD đặt gọn trong **`docs/diagrams/ui-spec/`**:
> 1. **`docs/diagrams/ui-spec/UI_SPEC.md`** — Bảng danh mục màn hình `SCR-01..SCR-n` gắn 1-1 với `PH1..PHn` & **100% Use Case có tương tác UI**, mô tả bố cục chi tiết, **4 trạng thái UI bắt buộc**, chuẩn trợ năng **WCAG 2.2 Level AA** và Design System.
> 2. **`docs/diagrams/ui-spec/Wireflow.mmd`** — Sơ đồ luồng màn hình (Mermaid `flowchart LR`) tách riêng để xuất hình báo cáo rõ nét.

---

## 0. Điều kiện đầu vào & Nguyên tắc Khóa 1-1

1. Đọc `docs/DAC_TA_NGHIEP_VU.md` (Mục 3 Tác nhân, Mục 4 `PH1..PHn`), `docs/diagrams/usecases/DAC_TA_USE_CASES.md` và `docs/diagrams/sequences/SEQUENCE_INDEX.md`.
2. **LUẬT PHỦ 100% UC CÓ GIAO DIỆN:** Mọi Use Case chính (`UCk.y`) có tác nhân là người dùng (`Guest`, `Customer`, `Staff`, `Admin`) **PHẢI** được ánh xạ vào ít nhất 1 màn hình `SCR-xx` (các UC tự động của `Timer` / `Webhook` không cần màn hình riêng nhưng kết quả của chúng phải hiển thị rõ trên màn hình tra cứu/chi tiết tương ứng).
3. **100% Trung lập Framework (Stack-Agnostic):** Mô tả bố cục, hành vi tương tác, validation và trạng thái người dùng nhìn thấy — không nhồi tên hook/thư viện code cụ thể ở Pha 3c.
4. **Pre-Flight Clarification Gate (`ask_question` + Decision Lock):**
   - Trước khi xuất `UI_SPEC.md` & `Wireflow.mmd`, **BẮT BUỘC gọi `ask_question`** chốt các trục trải nghiệm chưa định nghĩa ở pha trước:
     - Nền tảng đích chính (Web Desktop-first, Mobile-first/Responsive, Mobile App, hay CLI/Admin Portal riêng biệt).
     - Kiểu điều hướng & mật độ thông tin (tách Storefront/Portal người dùng với Backoffice hay gộp chung theo role), chế độ xem bảng/lịch/kanban đặc thù của ngành.
     - Ngôn ngữ hiển thị, đơn vị tiền tệ/múi giờ, và mức độ hỗ trợ in ấn/export/thông báo realtime.
   - Chốt bảng quyết định rồi mới sinh trọn bộ màn hình `SCR-01..SCR-n` *(trừ khi user nói `fast mode`)*.

---

## 1. Cấu trúc Thư mục Đầu ra Bắt buộc (`docs/diagrams/ui-spec/`)

```text
docs/diagrams/ui-spec/
├── UI_SPEC.md                          # Đặc tả đầy đủ màn hình SCR-01..SCR-n, 4 trạng thái UI, WCAG 2.2, Design System
└── Wireflow.mmd                        # Sơ đồ luồng chuyển màn hình Mermaid (flowchart LR)
```
*(Nếu dự án là Pure CLI / Engine không có GUI: thay `UI_SPEC.md` bằng `docs/diagrams/ui-spec/CLI_UX_SPEC.md` với mã lệnh `CMD-01..CMD-n`.)*

---

## 2. Nội dung Bắt buộc trong `docs/diagrams/ui-spec/UI_SPEC.md`

### 2.1 Bảng Tổng hợp Danh mục Màn hình (`SCR-01..SCR-n` + `SCR-403`)
Gắn chặt 1-1 với `PH1..PHn`, Vai trò, Route URL và danh sách `UCk.y` thực hiện trên màn hình đó:
```markdown
| Mã MH | Tên màn hình | Phân hệ | Vai trò | Route URL | Use Case thực hiện |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `SCR-01` | Đăng nhập / Khôi phục mật khẩu | `PH1` | Public | `/auth/login` | `UC1.2`, `UC1.4` |
| `SCR-02` | Đăng ký tài khoản | `PH1` | Public | `/auth/register` | `UC1.1` |
| `SCR-403` | Từ chối truy cập (Không đủ quyền) | Chung | Tất cả | `/403` | Guard RBAC/IDOR |
```

### 2.2 Sơ đồ Luồng Màn hình (`docs/diagrams/ui-spec/Wireflow.mmd`)
- Tách thành file `docs/diagrams/ui-spec/Wireflow.mmd` dùng Mermaid `flowchart LR` (đồng thời dẫn chiếu trong `UI_SPEC.md`).
- Thể hiện rõ luồng chính theo từng nhóm vai trò (`Public/Khách hàng`, `Nhân viên`, `Quản trị viên`), nhánh chuyển hướng khi chưa đăng nhập (`→ SCR-01`), nhánh không đủ quyền (`→ SCR-403`) và điểm quay về sau khi hoàn tất thao tác.

### 2.3 Mô tả Chi tiết từng Màn hình Chính
- Bố cục vùng chức năng (Header/Sidebar, Bộ lọc/Tìm kiếm, Bảng phân trang hoặc Grid, Form nhập liệu & Modal xác nhận thao tác nhạy cảm như Hủy/Khóa/Duyệt hoàn tiền).
- Quy tắc hiển thị định dạng: **Tiền tệ** (`120.000 ₫`, căn phải trong bảng, tách rõ giá bìa/giá bán/giảm giá/phí ship), **Thời gian** (quy đổi từ UTC sang `UTC+7` `DD/MM/YYYY HH:mm`), **Badge trạng thái** (nhãn chữ + icon + màu nhất quán với `STATE_MACHINES.md`).

### 2.4 Quy ước 4 Trạng thái UI Bắt buộc cho MỌI Màn hình
1. **`Loading`:** Hiển thị Skeleton/Indicator phù hợp bố cục; **vô hiệu hóa (disable) nút gửi form** ngay khi đang gọi xử lý để chống double-submit.
2. **`Empty`:** Phân biệt rõ *"chưa có dữ liệu"* vs *"không có kết quả khớp bộ lọc"* kèm nút CTA rõ ràng (*"Xóa bộ lọc"*, *"Tạo mới"*).
3. **`Error`:** Thông báo tiếng Việt rõ ràng (cấm in raw stacktrace), phân biệt lỗi validation inline tại từng trường vs lỗi mạng/hệ thống kèm nút **Thử lại**.
4. **`Success`:** Hiển thị dữ liệu thực tế nhất quán, phản hồi tức thì bằng toast/banner sau các hành động tạo/sửa/duyệt/hủy.

### 2.5 Chuẩn Trợ năng Tối thiểu WCAG 2.2 Level AA
- **Độ tương phản màu (Contrast):** Tối thiểu `4.5:1` cho văn bản thường và `3:1` cho chữ lớn/icon; không chỉ dùng màu sắc để truyền đạt trạng thái (luôn kèm chữ hoặc icon).
- **Kích thước vùng chạm (2.5.8 Target Size):** Nút bấm/link/checkbox đạt tối thiểu `24×24 CSS px` (khuyến nghị `44×44 px` trên mobile).
- **Điều hướng bàn phím & Focus không bị che (2.4.11 Focus Not Obscured):** Thao tác trọn vẹn bằng `Tab`/`Enter`/`Esc`, viền focus rõ ràng và không bị header/footer cố định che lấp.
- **Thay thế thao tác kéo-thả (2.5.7 Dragging Movements):** Mọi thao tác kéo-thả (sắp xếp, upload, slider) phải có nút bấm thay thế tương đương.
- **Tránh nhập lại thừa (3.3.7 Redundant Entry) & Form rõ ràng:** Tự điền lại thông tin đã nhập trong cùng quy trình (VD sổ địa chỉ mặc định); mọi input gắn `<label>` tường minh và thông báo lỗi hỗ trợ trình đọc màn hình.

### 2.6 Design System & Dựng Mẫu
- Thống nhất bảng màu, typography, spacing, hệ thống badge trạng thái cho toàn ứng dụng.
- Khi cần dựng prototype giao diện thẩm mỹ cao hoặc đồng bộ Figma: gọi skill **`frontend-design`** hoặc **`figma-design-to-code` / `figma-generate-design`**.

---

## 3. Thích ứng Đa Nền tảng (Mobile Native & Pure CLI)
- **Mobile Native / Flutter / React Native:** Bổ sung trạng thái **`Offline / Mất kết nối`** (banner + hàng đợi retry), Deep Link, luồng xin **Permission hệ điều hành** (Camera/Thông báo), Safe Area và Touch Target tối thiểu `44×44pt`.
- **Pure CLI / Desktop Engine:** Thay `UI_SPEC.md` bằng **`docs/diagrams/ui-spec/CLI_UX_SPEC.md` (`CMD-01..CMD-n`)**: cú pháp lệnh & flags, `--help`, tách `stdout` (kết quả) và `stderr` (cảnh báo/lỗi), bảng Exit Codes chuẩn (`0`, `1`, `2`).

---

## 4. Anti-Patterns Cần TRÁNH
1. **Đặt `UI_SPEC.md` rời rạc ngoài `docs/diagrams/ui-spec/`** hoặc không tách `Wireflow.mmd`.
2. **Sót Use Case trên bảng `SCR-xx`:** Có UC trong `DAC_TA_USE_CASES.md` nhưng không gắn vào bất kỳ màn hình nào.
3. **Chỉ mô tả màn hình "khi có dữ liệu đẹp":** Quên `Loading` (không disable nút chống double-submit), quên `Empty`, quên `Error` và màn `SCR-403`.
4. **Dùng thuật ngữ code nội bộ trong đặc tả UI** (`useState`, `localStorage`, `onClick`, `/api/v1/...`).

---

## 5. Checklist Tự Kiểm Định (Quality Gate — 7 Tiêu chí)

- [ ] **1.** Toàn bộ tài liệu nằm đúng trong `docs/diagrams/ui-spec/` (`UI_SPEC.md` + `Wireflow.mmd`)?
- [ ] **2.** Bảng `SCR-01..SCR-n` (+ `SCR-403`) gắn 1-1 `PH1..PHn`, vai trò, Route URL và **phủ 100% Use Case chính có tương tác người dùng** trong `DAC_TA_USE_CASES.md`?
- [ ] **3.** `Wireflow.mmd` (Mermaid `flowchart LR`) hợp lệ, thể hiện đủ luồng các vai trò, redirect đăng nhập và `SCR-403`?
- [ ] **4.** 100% màn hình chính đặc tả rõ bố cục, định dạng tiền tệ & giờ `UTC+7`, badge trạng thái khớp `STATE_MACHINES.md`?
- [ ] **5.** Quy định đủ **4 trạng thái UI** (`Loading` + chống double-submit, `Empty`, `Error`, `Success`)?
- [ ] **6.** Đủ checklist **WCAG 2.2 Level AA** (tương phản, vùng chạm ≥ 24px, focus bàn phím, thay kéo-thả, không nhập thừa)?
- [ ] **7.** Nội dung 100% trung lập framework (Stack-Agnostic) và có quy ước Design System thống nhất?

---

## 6. Đầu ra Bắt buộc & Cổng duyệt (Gate)
- `docs/diagrams/ui-spec/UI_SPEC.md`
- `docs/diagrams/ui-spec/Wireflow.mmd`
- **Dừng lại chờ người dùng duyệt (`Accept`)**, sau đó đề xuất chuyển sang **`/ooad-sdlc ui-prototype`** (Pha 3d — vibe giao diện thật tương tác sáng tạo cho Web/Mobile) hoặc **`/ooad-sdlc repo-architecture`** (Pha 4 — nếu dự án thuần CLI/Engine).
