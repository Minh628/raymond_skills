# PHA 2a: BFD — Sơ Đồ Phân Rã Chức Năng (`bfd`)

> Chuyển hóa 1-1 `PH1..PHn` từ `docs/DAC_TA_NGHIEP_VU.md` thành BFD 2 cấp (Mermaid `.mmd` `flowchart`) trong **`docs/diagrams/bfd/`** để ánh xạ 1-1 sang `/ooad-sdlc usecase`.

## 0. Đầu Vào & Luật Khóa Cứng
1. Đọc `docs/DAC_TA_NGHIEP_VU.md` (Mục 2–8). Chưa có → chạy `/ooad-sdlc domain-discovery` trước.
2. **Khóa 1-1 `PH1..PHn`:** Số lượng, thứ tự, tên `PH1..PHn` khớp 100% Pha 1 (cấm gộp/tách/đổi tên). **100% Stack-Agnostic** (chỉ mô tả *What*, cấm nhắc API/SQL/code).
3. **Pre-Flight (`deep-clarify` `targeted`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`targeted`** tập trung làm rõ: độ mịn tách lá EBP (1-1 với `UCk.y`), cách gom nhóm file `BFD_Detail_*` và ranh giới giữa các phân hệ còn mờ. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

## 1. Quy Tắc Phân Rã & Cú Pháp Mermaid
- **Nhãn chuẩn:** `Động từ + Đối tượng nghiệp vụ` (VD `"1.2 Đăng nhập"`), MECE (không trùng, không sót). Luôn bọc nhãn có ký tự đặc biệt trong `"..."`.
- **Độ mịn EBP (1-1 với UC chính):** Mỗi lá cấp 2 (`k.1`, `k.2`...) ánh xạ 1-1 sang 1 `UCk.y` (cấm gộp *"Đăng nhập & Đăng xuất"* hay CRUD chung vào 1 lá).
- **Đường nối BẮT BUỘC:** Dùng đường thẳng không mũi tên **`---`** (CẤM dùng `-->` vì BFD là cây phân rã, không phải luồng chuyển bước).

## 2. Cấu Trúc Đầu Ra & Template Mermaid Chuẩn (`docs/diagrams/bfd/`)
- `BFD_Overview.mmd` (`flowchart TB`) và `BFD_Detail_1_4.mmd`, `BFD_Detail_5_8.mmd`... (`flowchart LR`, chia nhóm 4–5 phân hệ/file), phủ 100% Vòng đời Nghiệp vụ Mục 2 Pha 1:

```mermaid
%% File: docs/diagrams/bfd/BFD_Overview.mmd
%% BFD Mức 1 — Tổng quát N Phân hệ khóa cứng (PH1..PHn) — Bắt buộc dùng đường nối không mũi tên (---)
flowchart TB
    ROOT["HỆ THỐNG QUẢN LÝ [TÊN HỆ THỐNG]"]
    ROOT --- PH1["1. Quản lý Tài khoản & Phân quyền"]
    ROOT --- PH2["2. Tra cứu & Quản lý Danh mục"]
    ROOT --- PH3["3. Quản lý Nguồn cung & Nhập kho"]
    ROOT --- PH4["4. Quản lý Giỏ hàng & Đặt đơn"]
    ROOT --- PH5["5. Quản lý Thanh toán & Giao nhận"]
```

```mermaid
%% File: docs/diagrams/bfd/BFD_Detail_1_4.mmd (trích mẫu 2 phân hệ, tách mịn đúng EBP)
%% Quy tắc bắt buộc: dùng đường nối không mũi tên (---), KHÔNG dùng mũi tên (-->)
flowchart LR
    PH1["1. Quản lý Tài khoản & Phân quyền"]
    PH1 --- F11["1.1 Đăng ký tài khoản"]
    PH1 --- F12["1.2 Đăng nhập"]
    PH1 --- F13["1.3 Đăng xuất"]
    PH1 --- F14["1.4 Khôi phục mật khẩu"]
    PH1 --- F15["1.5 Đổi mật khẩu"]
    PH1 --- F16["1.6 Xem & Cập nhật hồ sơ cá nhân"]

    PH4["4. Quản lý Giỏ hàng & Đặt đơn"]
    PH4 --- F41["4.1 Thêm sản phẩm vào giỏ hàng"]
    PH4 --- F42["4.2 Cập nhật & Xóa mục trong giỏ hàng"]
    PH4 --- F43["4.3 Xem giỏ hàng & Ước tính thanh toán"]
    PH4 --- F44["4.4 Tạo đơn hàng & Giữ tồn kho tạm thời"]
    PH4 --- F45["4.5 Tự động hủy đơn hết hạn giữ tồn"]
```

- *(Tùy chọn)* Gọi `archify` hoặc `figma-generate-diagram` để xuất hình báo cáo đẹp sau khi `.mmd` hợp lệ.

## 3. Quality Gate & Cổng Duyệt
- [ ] Đủ `BFD_Overview.mmd` + `BFD_Detail_*.mmd` trong `docs/diagrams/bfd/`, khớp 100% `PH1..PHn` Pha 1.
- [ ] **100% cạnh dùng `---`** (0 mũi tên `-->`), nhãn bọc `"..."`, chuẩn MECE + Động từ + Đối tượng, Stack-Agnostic.
- [ ] Phủ 100% Vòng đời Nghiệp vụ; mỗi lá `k.y` đủ mịn EBP cho `UCk.y`.
- **DỪNG chờ `Accept`** → chuyển sang `/ooad-sdlc usecase`.
