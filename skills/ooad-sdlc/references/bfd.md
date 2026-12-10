# PHA 2a: SƠ ĐỒ PHÂN RÃ CHỨC NĂNG KINH DOANH — BFD (`bfd`)

> **Mục tiêu:** Chuyển hóa 1-1 từ `docs/DAC_TA_NGHIEP_VU.md` theo đúng **N Phân hệ đã khóa cứng (`PH1..PHn`)** thành bộ **Sơ đồ BFD 2 cấp (Mermaid `.mmd` `flowchart`)** lưu gọn trong **`docs/diagrams/bfd/`**, làm nền tảng phân rã trực tiếp sang `/ooad-sdlc usecase`.

---

## 0. Điều kiện đầu vào & Luật Khóa cứng 1-1 (Bắt buộc)

1. Đọc kỹ `docs/DAC_TA_NGHIEP_VU.md` (trọng tâm: **Mục 2 Vòng đời nghiệp vụ**, **Mục 3 Tác nhân**, **Mục 4 Danh sách `PH1..PHn`**, **Mục 5–8 Nghiệp vụ & Ngoại lệ**). Nếu chưa có, chạy `/ooad-sdlc domain-discovery` trước.
2. **LUẬT KHÓA CỨNG 1-1:** Số lượng, thứ tự và tên của `PH1..PHn` trên BFD **PHẢI GIỐNG HỆT 100%** với `docs/DAC_TA_NGHIEP_VU.md`. Cấm tự ý gộp/tách hoặc đổi tên phân hệ làm lệch mã.
3. **100% Trung lập Công nghệ (Stack-Agnostic):** BFD mô tả **chức năng nghiệp vụ (CÁI GÌ — What)**, tuyệt đối không nhắc tên API, bảng SQL, hàm code hay framework UI.
4. **Pre-Flight Clarification Gate (`ask_question` + Decision Lock):**
   - Trước khi vẽ các file `.mmd`, rà lại `docs/DAC_TA_NGHIEP_VU.md`: nếu có nhánh chức năng còn mơ hồ về **độ mịn tách lá EBP**, cách gom nhóm file `BFD_Detail_*`, hoặc ranh giới giữa 2 phân hệ → **BẮT BUỘC gọi `ask_question`** (đa vòng nếu cần) hỏi người dùng chốt rõ rồi mới sinh toàn bộ BFD *(chỉ bỏ qua khi user nói `fast mode`)*.
   - **Không khuôn mẫu cứng:** Tự điều chỉnh số phân hệ `PH1..PHn` và số cấp lá theo đúng domain thực tế (không ép hệ thống nhỏ phải đẻ 8 phân hệ, không ép mẫu thương mại vào hệ thống xếp lịch/quản lý nội bộ).

---

## 1. Quy tắc Phân rã Chức năng BFD (Functional Decomposition Rules)

- **Mô tả CÁI GÌ (What), không mô tả NHƯ THẾ NÀO (How):** Nhãn chức năng dùng cấu trúc **Động từ + Đối tượng nghiệp vụ** *(VD: "1.1 Đăng ký tài khoản", "3.3 Xác nhận nhập kho")*. Cấm viết kiểu kỹ thuật *(VD: "Gọi API thanh toán", "Query SQL")*.
- **Nguyên tắc MECE (Không trùng lặp — Không bỏ sót):** Các nhánh anh em ở cùng 1 cấp độc lập về mục tiêu và cộng lại bao phủ trọn vẹn nhánh cha.
- **Độ mịn chuẩn EBP (Ánh xạ 1-1 sang Use Case chính):** Phân rã mỗi phân hệ `PHk` thành các chức năng con cấp 2 đủ mịn (`k.1`, `k.2`, ...) sao cho **mỗi nút lá trên BFD Chi tiết ánh xạ trực tiếp 1-1 sang 1 Use Case chính (Sea Level `UCk.y`)** ở bước `/ooad-sdlc usecase` (không gộp nhiều mục tiêu người dùng độc lập như "Đăng nhập & Đăng xuất" hay "Thêm/Sửa/Xóa/Tra cứu" vào chung 1 nút lá).
- **Quy tắc đường nối BFD (Bắt buộc):** BFD là cây phân rã chức năng phân cấp (KHÔNG phải sơ đồ luồng chuyển bước), do đó **BẮT BUỘC dùng đường thẳng không mũi tên (`---`)** giữa nút cha và nút con trong Mermaid `flowchart`. **CẤM dùng mũi tên (`-->`)** trên BFD.
- **Quy tắc Mermaid an toàn:** Luôn bọc mọi nhãn có dấu ngoặc, dấu hai chấm hoặc ký tự đặc biệt trong dấu ngoặc kép `"..."`.

---

## 2. Cấu trúc Thư mục & Tách 2 Cấp Xuất Hình Rõ Nét (`docs/diagrams/bfd/`)

Toàn bộ sơ đồ BFD bắt buộc đặt trong **`docs/diagrams/bfd/`**:

1. **BFD Tổng quát — `docs/diagrams/bfd/BFD_Overview.mmd`:**
   - Gốc (`ROOT`) là Tên Hệ thống → tỏa ra đúng **N nhánh cấp 1 = `PH1..PHn`** kèm số hiệu (`1. ...`, `2. ...`, ..., `N. ...`).
2. **BFD Chi tiết — `docs/diagrams/bfd/BFD_Detail_1_4.mmd`, `BFD_Detail_5_8.mmd` (hoặc `BFD_Detail_1_5.mmd`, `BFD_Detail_6_N.mmd`):**
   - Chia thành từng nhóm 4–5 phân hệ/file để hình xuất ra báo cáo không bị quá rộng hoặc chữ quá nhỏ.
   - Phân rã mỗi phân hệ `PHk` xuống toàn bộ chức năng lá cấp 2 (`k.1`, `k.2`, ...) khớp 100% với vòng đời nghiệp vụ (Mục 2 Pha 1) và danh sách Use Case chính dự kiến.

---

## 3. Template Mermaid BFD Mẫu Chuẩn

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

---

## 4. Tùy chọn Xuất Sơ đồ Đẹp cho Báo cáo
- Sau khi toàn bộ file `.mmd` trong `docs/diagrams/bfd/` hợp lệ, có thể hỏi người dùng muốn gọi skill **`archify`** (xuất HTML tương tác + hình SVG/PNG sắc nét) hoặc **`figma-generate-diagram`** để đưa thẳng vào báo cáo hay không.

---

## 5. Anti-Patterns Cần TRÁNH
1. **Dùng mũi tên (`-->`) trên BFD:** Biến cây phân rã thành sơ đồ luồng → **SAI chuẩn OOAD**. Bắt buộc dùng `---`.
2. **Gộp nhiều mục tiêu độc lập vào 1 nút lá:** VD viết *"1.1 Đăng nhập, đăng xuất & đổi mật khẩu"* khiến mất ánh xạ 1-1 với Use Case chính và Sequence Diagram phía sau.
3. **Đặt file BFD rời rạc ngoài `docs/diagrams/bfd/`:** Gây rối cây thư mục và lệch kiểm toán `/ooad-sdlc audit`.
4. **Lệch `PH1..PHn` so với `docs/DAC_TA_NGHIEP_VU.md`:** Tự ý thêm/xóa/đổi thứ tự phân hệ.

---

## 6. Checklist Tự Kiểm Định (Quality Gate — 6 Tiêu chí)

- [ ] **1.** Toàn bộ file BFD nằm đúng trong `docs/diagrams/bfd/` (`BFD_Overview.mmd` + `BFD_Detail_*.mmd`)?
- [ ] **2.** Danh sách `PH1..PHn` trên `BFD_Overview.mmd` và các file `BFD_Detail_*.mmd` **khớp 100%** với Mục 4 của `docs/DAC_TA_NGHIEP_VU.md`?
- [ ] **3.** **100% cạnh dùng đường thẳng không mũi tên (`---`)**, 0 mũi tên `-->`, và mọi nhãn có ký tự đặc biệt đều bọc `"..."`?
- [ ] **4.** Tuân thủ MECE, nhãn dạng **Động từ + Đối tượng nghiệp vụ**, 100% trung lập công nghệ (Stack-Agnostic)?
- [ ] **5.** 100% bước trong Vòng đời Nghiệp vụ (Mục 2 Pha 1) đều có nút lá tương ứng trên BFD Chi tiết?
- [ ] **6.** Mỗi nút lá `k.y` đã đủ mịn theo mức mục tiêu người dùng (EBP) để ánh xạ 1-1 sang `UCk.y` ở bước `/ooad-sdlc usecase`?

---

## 7. Đầu ra Bắt buộc & Cổng duyệt (Gate)
- `docs/diagrams/bfd/BFD_Overview.mmd` *(Mermaid `flowchart TB`)*
- `docs/diagrams/bfd/BFD_Detail_*.mmd` *(Mermaid `flowchart LR`, chia nhóm 4–5 phân hệ/file)*
- **Dừng lại chờ người dùng duyệt (`Accept`)**, sau đó đề xuất chuyển sang **`/ooad-sdlc usecase`**.
