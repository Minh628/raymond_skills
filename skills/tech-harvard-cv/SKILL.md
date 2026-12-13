---
name: tech-harvard-cv
description: "Soan, toi uu (cong thuc X-Y-Z) va xuat CV ky thuat kho A4 chuan Harvard (HTML/Tailwind co nut In PDF & Copy MS Word). Chi chay khi tao/sua CV."
---

# /tech-harvard-cv — Soạn & Xuất CV Kỹ Thuật A4 Chuẩn Harvard

## 1. Sàng Lọc & Tối Ưu Nội Dung (Đóng vai Google HR Screener)
- **Đầu vào:** Thông tin thô người dùng cung cấp (hoặc quét project trong workspace).
- **Thông tin cố định (Bắt buộc):** Lương Kiện Minh | `kienminh628@gmail.com` | `https://github.com/Minh628` | `0789110338`.
- **Quy tắc chuẩn hóa:**
  1. **GPA:** Xóa nếu `< 3.2/4.0` hoặc `< 7.5/10`; cao hơn thì giữ và in đậm.
  2. **Summary (2–3 câu ngay dưới Header):** Nêu định hướng, thế mạnh kỹ thuật & tư duy tối ưu hiệu năng.
  3. **Technical Skills (ngay dưới Summary):** Gom đúng 3 nhóm: `Languages`, `Frameworks/Libraries`, `Databases & Dev Tools`.
  4. **Projects (Công thức X-Y-Z):** `[Làm gì] + [Bằng công nghệ gì] + [Giải quyết vấn đề / đạt hiệu năng ra sao]`.
- **Gate:** Tạo Artifact `Step_1_CV_Content.md` → **DỪNG chờ `Accept`** trước khi sang Bước 2.

## 2. Dựng Hình A4 (`Tech_Harvard_CV.html`)
- **Stack:** `HTML5 + Tailwind CSS (CDN) + Lucide Icons`.
- **Thông số đồ họa cứng:**
  - Khổ A4: `max-w-[210mm] min-h-[297mm] mx-auto bg-white p-10 text-slate-900 shadow-2xl`.
  - Màu: Trắng + Đen/Xám than + đúng **1 màu Xanh Navy đậm `#0A192F`** cho H2 và đường phân cách.
  - Layout 1 cột dọc; font `font-sans font-['Helvetica_Neue',Arial,sans-serif]`.
  - Header: Tên `text-3xl font-bold` → 1 hàng ngang có icon (SĐT, Email, GitHub `<a href="..." target="_blank">`).

## 3. Live Tweak & Xuất Bản (PDF / MS Word)
- Khi user góp ý thẩm mỹ → chỉ sửa cục bộ `Tech_Harvard_CV.html`.
- Gắn thanh nổi `<div class="fixed top-4 right-4 flex gap-2 print:hidden">` gồm 2 nút:
  1. **Xuất PDF:** `onclick="window.print()"` (giữ chuẩn A4 không vỡ layout).
  2. **Copy cho MS Word:** JS copy `innerHTML` đã lọc CSS phức tạp vào Clipboard để dán thẳng vào `.docx` giữ nguyên chữ, link và gạch đầu dòng.
