# PHA 0–1: DOMAIN DISCOVERY & ĐẶC TẢ NGHIỆP VỤ (`domain-discovery`)

> Đi từ ý tưởng thô → **`docs/DAC_TA_NGHIEP_VU.md`** chuẩn OOAD + IEEE 29148 + DDD Discovery, **khóa cứng `PH1..PHn`** để mọi pha sau khớp 1-1.

## 0. Luật Cốt Lõi & Deep Interview Gate
1. **100% Ubiquitous Language & Stack-Agnostic:** Cấm nhắc bảng SQL, cột DB, framework hay code. Mọi yêu cầu, `INV-xx`, NFR phải **đơn nghĩa, đo kiểm được, truy vết 2 chiều** (IEEE 29148 — cấm viết *"nhanh, thân thiện, bảo mật tốt"*).
2. **Pre-Flight (`deep-clarify` `full`) + Mini Event Storming + Benchmark:**
   > **Pre-Flight (`deep-clarify` `full`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`full`** tập trung làm rõ: mô hình vận hành & quy mô, đối tượng/đơn vị quản lý, dòng tiền/cọc/hoàn tiền, nguồn cung & hậu kỳ, chứng từ/phê duyệt, tác nhân & 8 ngoại lệ kinh điển bên dưới. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

   - Tra `search_web` 2–3 sản phẩm thật cùng ngành + quy định hiện hành (ghi ngày + nguồn) → bảng 4 cột: `Sản phẩm | Nghiệp vụ sống còn | Điểm mạnh UX | Phần loại khỏi MVP`.
   - Rà luồng thời gian qua 4 khái niệm **Mini Event Storming**: `Domain Event` (quá khứ) | `Command` | `Policy` (*Khi X → tự làm Y*) | `Hotspot` (đưa thẳng vào Ma trận Rủi ro Mục 8).
   - Phỏng vấn đa vòng bằng `ask_question` trên **6 trục linh hoạt** (chỉ giữ trục đúng miền, mỗi câu kèm `(Recommended)`):
     1. *Mô hình & Quy mô:* 1 hay đa chi nhánh, B2C/B2B/marketplace, online/offline/giao nhận.
     2. *Đối tượng & Đơn vị quản lý:* Theo SKU tổng vs vật phẩm định danh riêng (Serial/Phòng/Sân/Bác sĩ); đơn vị thời gian, nhận/trả nhiều đợt.
     3. *Dòng tiền & Hoàn tiền (nếu có):* Tách bạch tiền hàng/cọc/phí/giảm giá/phụ phí/hoàn; **Cọc ≠ Doanh thu**; tách mốc ghi nhận Doanh thu vs Dòng tiền.
     4. *Nguồn cung & Hậu kỳ:* Đầu vào (nhà cung cấp/phiếu nhập/tạo lịch) + hậu kỳ (trả 1 phần, quá hạn, hỏng/mất, bồi thường, đối soát cọc, bảo trì, kiểm kê).
     5. *Chứng từ & Phê duyệt:* Phân tách quyền lập vs duyệt; chứng từ đã chốt **cấm sửa đè/xóa cứng** (phải lập phiếu điều chỉnh).
     6. *Tác nhân & 8 Ngoại lệ kinh điển:* Vai trò đăng nhập vs đối tượng ngoài không đăng nhập; rà đủ **8 ngoại lệ**: (1) hủy trước/sau thanh toán, (2) hết TTL giữ chỗ tự giải phóng, (3) tranh chấp đồng thời món cuối (race), (4) đổi giá/chính sách không sửa chứng từ cũ (**Snapshot**), (5) khóa tài khoản đang có giao dịch dở, (6) webhook lặp/muộn sau khi hết hạn, (7) ngừng danh mục/đối tác không vỡ lịch sử, (8) vượt lượt mã khuyến mãi khi áp đồng thời.
   - **Decision Lock:** Tóm tắt Mô hình, Actors, `PH1..PHn` dự kiến, Bất biến lõi, MVP vs Out-of-Scope → **DỪNG chờ `Accept`** *(trừ `fast mode`)*.

## 1. Cấu Trúc Bắt Buộc 9 Mục của `docs/DAC_TA_NGHIEP_VU.md`
1. **Mục 1 — Tổng quan & Phạm vi:** Tên đề tài, nỗi đau vận hành, 4–6 bài toán trọng tâm, mục tiêu, **Phạm vi 4 chiều** (tổ chức, nghiệp vụ, cách phục vụ, **Out-of-Scope** + bảng MVP vs Nice-to-Have), tiêu chí thành công định lượng.
2. **Mục 2 — Vòng đời Khép kín & Ngôn ngữ Chung:** Quy trình `1 → N` từ đầu vào → lõi → hậu kỳ → báo cáo (kèm Events); bảng **Ubiquitous Language & Domain Disambiguation** phân biệt khái niệm dễ nhầm (*Doanh thu vs Cọc vs Dòng tiền*, *Phiếu nháp vs Đã chốt*, *Trạng thái lưu vs Nhãn động*).
3. **Mục 3 — Tác nhân, Quyền & Đối tượng ngoài:** Bảng `Tác nhân | Nhu cầu | Quyền`; ranh giới sở hữu (chống IDOR), đăng ký công khai không tự cấp quyền nội bộ, phân tách lập/duyệt (SoD), xử lý tài khoản bị khóa; liệt kê đối tượng ngoài không đăng nhập (NCC, Cổng thanh toán, Email/AI).
4. **Mục 4 — KHÓA CỨNG `PH1..PHn` (Bất biến 1-1 cho BFD/UC/Seq/Class/UI/Code):** Chia theo năng lực miền (CẤM chia theo tầng kỹ thuật UI/API/DB). Bảng `Mã PH | Tên chính thức | Tác nhân | Nhóm chức năng | Ưu tiên` + mô tả từng `PHk` (Tác nhân, Điều kiện, Cách hoạt động, Ngoại lệ, Kết quả).
5. **Mục 5 — Thực thể Nghiệp vụ:** Bảng `Thực thể | Vai trò (Aggregate Root / Entity / Audit Log) | Thông tin cốt lõi`, đánh dấu rõ thực thể **No Hard Delete**.
6. **Mục 6 — Bất biến (`INV-01..n`), EARS & Công thức có Ví dụ Số:**
   - **6.0 Bảng Bất biến:** `Mã INV | Nội dung luôn đúng | Nhất quán (Mạnh/Sau cùng) | PH sở hữu | Cách kiểm chứng`.
   - **5 mẫu câu EARS (chống mơ hồ):** `Hệ thống PHẢI ...` | `KHI <sự kiện>, hệ thống PHẢI ...` | `TRONG KHI <trạng thái>, hệ thống PHẢI ...` | `NẾU <lỗi>, THÌ hệ thống PHẢI ...` | `Ở NƠI <cấu hình>, hệ thống PHẢI ...`.
   - **6.1–6.4:** Công thức thời gian/giao khoảng (`StartA < EndB && EndA > StartB`), bảng tài chính (`Khoản tính | Công thức | Làm tròn & Snapshot`: `T`, `G`, `C`, Tổng trả, Hoàn cọc/Thu bổ sung), phụ phí/phạt, nhập kho & Doanh thu vs Dòng tiền — **bắt buộc kèm ví dụ tính bằng số xuyên suốt** *(khi có cọc/phụ phí, chứng minh Doanh thu ghi nhận khớp 100% Dòng tiền ròng sau hoàn cọc)*:
     ```markdown
     - Đặt 2 thiết bị `150.000đ/ngày` × `2 ngày`, cọc `500.000đ/cái`, giảm `10%` (tối đa `100.000đ`):
       `T = 600.000đ`, `G = 60.000đ`, `C = 1.000.000đ`.
     - Thu ban đầu: `(600.000 - 60.000) + 1.000.000 = 1.540.000đ` (Dòng tiền vào = `1.540.000đ`, Doanh thu tạm = `0đ`).
     - Trả hàng phát sinh phụ phí duyệt `100.000đ` → Hoàn cọc `900.000đ`.
     - Khi `Hoàn tất`: **Doanh thu ghi nhận = `540.000 + 100.000 = 640.000đ`** = **Dòng tiền ròng `1.540.000 - 900.000 = 640.000đ`** *(Khớp 100%)*.
     ```
7. **Mục 7 — Vòng đời Trạng thái:** Bảng `Trạng thái | Ý nghĩa | Chuyển tiếp hợp lệ`, danh sách **Chuyển trạng thái CẤM**, phân biệt trạng thái lưu bền vững vs nhãn tính động.
8. **Mục 8 — Audit, Snapshot, 8 Ngoại lệ & Ma trận Rủi ro:** Hành động bắt buộc ghi Audit Log bất biến; danh sách trường phải chụp Snapshot; bảng xử lý đủ **8 ngoại lệ kinh điển**; **Domain Risk Matrix** (`Mã RISK | Hotspot | P (1–5) | I (1–5) | P×I | INV-xx | Giảm thiểu`).
9. **Mục 9 — 6 Nhóm NFR Định lượng (IEEE 29148):** Trình bày theo bảng **`Mã NFR | Nhóm | Yêu cầu định lượng | Cách kiểm chứng`** phủ đủ 6 nhóm: Usability, Security & RBAC (IDOR/hash/0 PII log), Accuracy & Consistency (ACID/race/idempotency/no float), Performance (P95 + phân trang), Reliability (RPO/RTO/đối soát), Maintainability (versioned config, `PH1..PHn`).

## 2. Quality Gate & Cổng Duyệt
- [ ] Đủ Benchmark 2–3 app thật, Mini Event Storming → Hotspots vào Risk Matrix `P×I`, vòng đời khép kín đầu vào→hậu kỳ→báo cáo.
- [ ] Có Ubiquitous Language, Phạm vi 4 chiều + Out-of-Scope, **khóa cứng `PH1..PHn`** theo miền, Thực thể + No Hard Delete.
- [ ] Đủ `INV-01..n` + EARS + mọi công thức có ví dụ số; đủ Trạng thái + Cấm chuyển + Nhãn động; xử lý đủ 8 ngoại lệ; đủ 6 nhóm NFR định lượng, **100% Stack-Agnostic**.
- Xuất **`docs/DAC_TA_NGHIEP_VU.md`** + tóm tắt rủi ro cao → **DỪNG chờ `Accept`** → chuyển sang `/ooad-sdlc bfd`.
