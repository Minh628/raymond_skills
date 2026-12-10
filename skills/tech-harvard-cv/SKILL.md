---
name: tech-harvard-cv
description: "Tien ich ca nhan soan, toi uu noi dung (cong thuc X-Y-Z) va xuat CV ky thuat kho A4 chuan Harvard (HTML/Tailwind co nut In PDF va Copy sang MS Word). Chi kich hoat khi nguoi dung yeu cau tao, sua, toi uu hoac xuat CV ky thuat (hoac go /tech-harvard-cv)."
---

# WORKFLOW: TECH-HARVARD CV BUILDER (VISUAL & EXPORTABLE)

## 1. GIAI ĐOẠN SÀNG LỌC & TỐI ƯU NỘI DUNG (Content Audit)
- Yêu cầu đầu vào: Đọc thông tin thô từ tôi (hoặc tự quét các project có trong workspace).
- Thông tin cá nhân cố định (Bắt buộc):
  * Họ tên: Lương Kiện Minh
  * Email: kienminh628@gmail.com
  * GitHub: https://github.com/Minh628
  * Số điện thoại: 0789110338
- Nhiệm vụ của Agent (Đóng vai Google HR Screener):
  1. Quy tắc GPA: Tự động xóa dòng GPA nếu < 3.2/4.0 hoặc < 7.5/10. Nếu cao hơn, giữ lại và bôi đậm.
  2. Bổ sung phần Tóm tắt kinh nghiệm (Summary): Đặt ngay dưới thông tin liên hệ. Viết một đoạn ngắn từ 2-3 câu làm nổi bật định hướng, thế mạnh kỹ thuật và tư duy giải quyết bài toán hiệu năng.
  3. Gom nhóm Technical Skills: Ép vào đúng 3 cụm: `Languages`, `Frameworks/Libraries`, `Databases & Dev Tools`. Đặt ngay dưới phần Summary.
  4. Tái cấu trúc "Vùng đất vàng" (Projects): Viết lại toàn bộ bullet point của project theo đúng công thức X-Y-Z của Google: 
     `[Đã làm chức năng gì] + [Bằng công nghệ gì] + [Giải quyết được bài toán gì / Đạt hiệu năng ra sao]`.
- Output: Tạo Artifact `Step_1_CV_Content.md` để tôi duyệt phần "chữ" trước. *(Chờ tôi gõ "Accept" mới sang bước 2).*

## 2. GIAI ĐOẠN DỰNG HÌNH A4 "TECH-HARVARD" (Visual Render)
- Sau khi tôi "Accept" nội dung:
  + Xuất ra một Artifact duy nhất tên là `Tech_Harvard_CV.html`.
  + Stack: `HTML5 + Tailwind CSS (CDN) + Lucide Icons`.
  + Ép các thông số đồ họa nghiêm ngặt:
    * Khổ giấy: Chuẩn tỷ lệ A4 (`max-w-[210mm] min-h-[297mm] mx-auto bg-white p-10 text-slate-900 shadow-2xl`).
    * Bảng màu: Trắng (nền) + Đen/Xám than (chữ) + **Đúng 1 màu Xanh Navy thật đậm** (`#0A192F`) dành cho các đường Line phân cách và Tiêu đề lớn (H2).
    * Layout: Chuẩn 1 cột kéo từ trên xuống.
    * Font chữ: Hệ thống tự trỏ CSS về `font-sans font-['Helvetica_Neue',Arial,sans-serif]`.
    * Header: Tên to nhất (text-3xl font-bold) -> Nhóm liên hệ nằm trên 1 hàng ngang (có Icon nhỏ đằng trước bao gồm SĐT: 0789110338, Email: kienminh628@gmail.com, GitHub: https://github.com/Minh628) -> Link GitHub bắt buộc dùng thẻ `<a href="..." target="_blank">` click được.

## 3. GIAI ĐOẠN TƯƠNG TÁC SỬA GIAO DIỆN (Live Tweak)
- Hành động: Tôi sẽ nhìn vào tab Preview HTML và ra lệnh bằng mắt thường (Ví dụ: *"Thu nhỏ font chữ phần Project 2 lại một chút"*, *"Đẩy phần Skills sát lên Summary"*).
- Nhiệm vụ của Agent: Chỉ sửa mã HTML cục bộ và update lại Artifact `Tech_Harvard_CV.html`.

## 4. GIAI ĐOẠN XUẤT BẢN (PDF & Word Handover)
- Tích hợp "Bộ công cụ nổi" vào file HTML: Ở góc trên bên phải màn hình, Agent tự viết một thẻ `<div class="fixed top-4 right-4 flex gap-2 print:hidden">` chứa 2 nút bấm:
  1. Nút **[ 📄 Xuất ra PDF ]**: Gắn lệnh `onclick="window.print()"`. *(Khi tôi bấm vào, trình duyệt sẽ mở hộp thoại Print chuẩn A4, chỉ cần chọn "Save as PDF" là ra file PDF Harvard gốc, không vỡ layout).*
  2. Nút **[ 📝 Copy cho MS Word ]**: Gắn một đoạn JS nhỏ. Khi bấm vào, nó sẽ copy toàn bộ phần `innerHtml` của CV (đã xóa format CSS phức tạp) vào Clipboard. Tôi chỉ cần mở file `.docx` trắng lên và bấm `Ctrl + V` là giữ nguyên toàn bộ chữ, link và gạch đầu dòng.
