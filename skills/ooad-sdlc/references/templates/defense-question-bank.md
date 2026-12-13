# TEMPLATES — PHA 8: ROLLBACK RUNBOOK & NGÂN HÀNG 20 CÂU HỎI VẤN ĐÁP (`defense-question-bank`)

> **Chỉ nạp khi viết `docs/RUNBOOK_ROLLBACK.md` (Mục 2) hoặc `docs/CHEATSHEET_VAN_DAP_<Ten>.md` (Mục 4) ở `references/release-defense.md`.**

### 3.2. Template Rollback Runbook (`docs/RUNBOOK_ROLLBACK.md`)
```markdown
## Ngưỡng kích hoạt Rollback ngay lập tức (Rollback Triggers)
- `GET /health` lỗi liên tục > 60 giây sau deploy.
- Tỷ lệ lỗi `HTTP 5xx` > 1% hoặc 1 luồng Golden Path bị gãy không sửa nóng được trong 5 phút.
- Migration DB bị treo lock hoặc sai lệch dữ liệu nghiêm trọng.

## Các bước Rollback (Mục tiêu hồi phục < 5 phút)
1. **Trước mỗi lần deploy lớn:** Tạo snapshot/backup nhanh DB (`pg_dump` / dashboard snapshot) và ghi lại mã commit ổn định gần nhất (`git rev-parse --short HEAD`).
2. **Rollback Backend & Frontend:** Dùng nút **Redeploy / Instant Rollback** về deployment xanh gần nhất trên Render/Vercel/Railway (hoặc `docker compose` về image tag cũ).
3. **Rollback biến môi trường:** Khôi phục giá trị env cũ nếu vừa thay đổi config/key.
4. **Rollback DB (Chỉ khi thật cần):**
   - Nếu mới ở pha *Expand*: giữ nguyên cột mới (code cũ tự bỏ qua — an toàn nhất).
   - Nếu đã hỏng dữ liệu: khôi phục từ snapshot ngay trước deploy (đã test khôi phục thử ở staging).
5. **Xác nhận sau Rollback:** Chạy lại bộ Smoke Test 5 phút ở Bước 5.
```

---

### 6.3. Cheat Sheet Vấn đáp từng thành viên (`docs/CHEATSHEET_VAN_DAP_<Ten>.md`)
Mỗi thành viên có **1 file riêng** bám sát đúng module mình code, gồm **4 phần**: (1) Bản đồ file + commit mình trực tiếp viết, (2) Tóm tắt luồng dữ liệu từ UI → API → DB của module đó, (3) Bảng câu trả lời mẫu cho **Ngân hàng 20 câu hỏi xoáy của Hội đồng** dưới đây, và (4) Các con số/quyết định cần nhớ từ `ADRs.md`.

**Ngân hàng Câu hỏi Vấn đáp Xoáy (5 Nhóm trọng điểm):**
- **Nhóm 1 — Nghiệp vụ & Thiết kế DB:**
  1. Tại sao em tách bảng X và bảng Y thay vì gộp chung?
  2. Tại sao phải lưu snapshot giá/chính sách vào bảng giao dịch thay vì `JOIN` sang bảng sản phẩm?
  3. Bảng nào sẽ phình to nhanh nhất khi có 1 triệu bản ghi, em đánh Index theo cột nào và vì sao?
  4. Xóa dữ liệu ở phân hệ em dùng Soft Delete hay Hard Delete? Ảnh hưởng gì tới ràng buộc `UNIQUE`?
- **Nhóm 2 — Kiến trúc & Quyết định Kỹ thuật (`ADRs.md`):**
  5. Tại sao nhóm chọn kiến trúc Modular Monolith thay vì Microservices?
  6. Tại sao chọn Tech Stack & loại Database (SQL/NoSQL) này cho bài toán này?
  7. Nếu ngày mai phải đổi cổng thanh toán hoặc nhà cung cấp lưu trữ ảnh, em phải sửa bao nhiêu file?
  8. Backend và Frontend đồng bộ API Contract thế nào để 2 bên code song song không chờ nhau?
- **Nhóm 3 — Transaction, Concurrency & State Machine:**
  9. Nếu 2 khách hàng bấm đặt món/slot cuối cùng ở đúng cùng 1 mili-giây thì hệ thống xử lý ra sao?
  10. Tại sao không được giữ DB Transaction mở trong lúc gọi API cổng thanh toán hoặc gửi email?
  11. Nếu cổng thanh toán gửi lặp webhook callback 2 lần thì hệ thống có cộng/trừ tiền 2 lần không? Em chống bằng cơ chế gì?
  12. Nếu kẻ gian bỏ qua giao diện, dùng `curl`/Postman gọi thẳng API chuyển từ trạng thái A sang D (bỏ qua B, C) thì hệ thống chặn ở tầng nào?
- **Nhóm 4 — Bảo mật (OWASP) & Vận hành Production:**
  13. User A lấy JWT của mình nhưng sửa ID đơn hàng thành của User B rồi gọi API hủy đơn — code của em chặn chỗ nào?
  14. Nếu Admin khóa tài khoản User A trong khi JWT của User A vẫn còn hạn 30 phút thì sao?
  15. Em xử lý lỗi Mass Assignment (client cố tình gửi thêm `"role": "ADMIN"` hay `"price": 0`) như thế nào?
  16. Deploy lên Free Tier bị mất file upload khi redeploy hoặc ngủ sau 15 phút — nhóm em giải quyết ra sao?
- **Nhóm 5 — Đóng góp Cá nhân & Thử thách tại chỗ:**
  17. Chỉ cho thầy/cô đúng 3 file quan trọng nhất em tự viết và giải thích luồng chạy từng hàm.
  18. Bug khó nhất nhóm từng gặp là gì? Em đã truy vết root cause và khóa lỗi đó ra sao?
  19. Nếu bây giờ thầy yêu cầu thêm 1 trạng thái mới hoặc 1 quy tắc giảm giá mới, em sẽ sửa ở đúng những file nào?
  20. Điểm hạn chế lớn nhất hiện tại của hệ thống là gì và nếu có thêm 1 tháng em sẽ ưu tiên cải thiện gì trước?

**Khung trả lời gọn trước hội đồng (30–45 giây/câu):** *Trả lời thẳng kết luận (1 câu) → Giải thích cơ chế kỹ thuật cụ thể trong code/DB (2 câu) → Nếu hỏi sâu, mở đúng file/sơ đồ hoặc bằng chứng test minh họa.*
