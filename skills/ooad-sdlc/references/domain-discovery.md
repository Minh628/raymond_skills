# PHA 0–1: DOMAIN DISCOVERY & ĐẶC TẢ NGHIỆP VỤ CHUẨN SÂU (`domain-discovery`)

> **Mục tiêu:** Đi từ một ý tưởng thô đến bản **Đặc tả Nghiệp vụ & Yêu cầu Hệ thống (`docs/DAC_TA_NGHIEP_VU.md`)** đạt chuẩn học thuật OOAD + chuẩn công nghiệp **IEEE 29148 & DDD Discovery**, khép kín vòng đời nghiệp vụ và **khóa cứng danh sách N Phân hệ (`PH1..PHn`)** để toàn bộ BFD, Use Case, Sequence, Class, ERD, UI và cấu trúc mã nguồn phía sau khớp 1-1 không bao giờ lệch nhau.

---

## 0. Nguyên tắc vàng (Bắt buộc)

1. **100% Ngôn ngữ Miền (Domain Language / Ubiquitous Language):** Tuyệt đối chưa nhắc tên bảng SQL, cột cơ sở dữ liệu, framework, thư viện hay chi tiết code ở pha này. Mọi thuật ngữ dùng tiếng Việt rõ ràng, chính xác, thống nhất giữa người dùng nghiệp vụ và đội kỹ thuật.
2. **Đa nền tảng & Trung lập Công nghệ (100% Stack-Agnostic):** Tài liệu nghiệp vụ không phụ thuộc bất kỳ ngôn ngữ lập trình hay hệ sinh thái nào.
3. **Chuẩn Yêu cầu Đo kiểm được (IEEE 29148):** Mọi yêu cầu chức năng, bất biến miền (`INV-xx`) và yêu cầu phi chức năng (NFR) đều phải **đơn nghĩa (unambiguous)**, **kiểm chứng được (verifiable)** và **truy vết 2 chiều được (traceable)**. Cấm viết mơ hồ kiểu *"hệ thống chạy nhanh, giao diện thân thiện, bảo mật tốt"*.
4. **Chế độ Phỏng vấn Sâu Đa Vòng (`Deep Interview Gate` + `Web Search First` + `Decision Lock`):**
   - **Bắt buộc `search_web` trước khi phỏng vấn:** Chủ động khảo sát web 2–3 hệ thống/sản phẩm thực tế cùng lĩnh vực + quy định/chuẩn nghiệp vụ hiện hành (ghi rõ ngày tra cứu & nguồn) để đặt câu hỏi sát thực tế, không hỏi chung chung.
   - Phác nhanh dòng sự kiện nghiệp vụ (**Mini Event Storming**) để phát hiện điểm mù và rủi ro ngầm (**Hotspots**).
   - **Bắt buộc phỏng vấn sâu đa vòng bằng tool `ask_question`** *(không giới hạn 1–2 vòng hay 3–4 câu!)*: Hỏi lần lượt từng nhóm chủ đề trên 6 trục nghiệp vụ (chỉ hỏi các trục thực sự áp dụng với lĩnh vực — VD hệ thống xếp lịch/học vụ không có tiền cọc thì chuyển sang ràng buộc lịch/xung đột tài nguyên). Mỗi câu luôn kèm `(Recommended)` dựa trên kết quả khảo sát web.
   - **Cổng Khóa Quyết Định (Decision Lock):** Sau khi hết giả định ngầm, trình bày **Bảng Tóm Tắt Quyết Định Nghiệp Vụ** (Mô hình, Danh sách Actor, Danh sách `PH1..PHn` dự kiến, Quy tắc lõi/Bất biến, Phạm vi MVP vs Ngoài phạm vi) → **DỪNG chờ người dùng duyệt (`Accept`)** rồi mới sinh trọn bộ `docs/DAC_TA_NGHIEP_VU.md` *(chỉ bỏ qua phỏng vấn nếu người dùng gõ rõ `fast mode / tự quyết`)*.

---

## 1. Bước 1 — Khảo sát Thực tế, Mini Event Storming & Phỏng vấn 6 Trục

### 1.1 Khảo sát 2–3 Hệ thống Thực tế (Benchmark)
Tìm và đối chiếu 2–3 sản phẩm/ứng dụng thật ngoài đời cùng lĩnh vực, tóm tắt thành bảng 4 cột:

| Hệ thống tham khảo | Nghiệp vụ sống còn phải học | Điểm mạnh UX / Quy trình | Phần quá phức tạp cần LOẠI khỏi phạm vi |
| :--- | :--- | :--- | :--- |
| *(Tên sản phẩm 1)* | *(VD: Giữ chỗ có TTL, tách tiền cọc)* | *(VD: Timeline trực quan, lọc nhanh)* | *(VD: Sàn đa nhà cung cấp, đấu giá)* |

### 1.2 Mini Event Storming (Khám phá Miền theo DDD)
Trước khi viết đặc tả, rà soát luồng nghiệp vụ theo trục thời gian từ trái sang phải bằng 4 khái niệm cốt lõi (không cần công cụ phức tạp, trình bày dạng bảng/danh sách trong bước nháp):
- **Sự kiện Miền (Domain Event — thì quá khứ):** Chuyện gì quan trọng vừa xảy ra với nghiệp vụ? *(VD: `PhieuNhapDaXacNhan`, `DonDaTao`, `CocDaThu`, `TaiSanDaBanGiao`, `PhuPhiDaDuyet`)*.
- **Lệnh (Command):** Hành động của Tác nhân kích hoạt Sự kiện đó *(VD: `TaoDon`, `XacNhanThuTien`, `GhiNhanTraHang`)*.
- **Chính sách Tự động (Policy):** Quy tắc *"Mỗi khi Sự kiện X xảy ra → Hệ thống tự động thực hiện Lệnh Y"* *(VD: Khi quá 15 phút từ `DonDaTao` mà chưa `CocDaThu` → Tự hủy đơn & giải phóng khả dụng)*.
- **Điểm nóng (Hotspot):** Bất kỳ câu hỏi chưa rõ, xung đột quy tắc, hoặc điểm dễ xảy ra tranh chấp/mất tiền. **Mọi Hotspot chưa giải quyết dứt điểm phải được đưa thẳng vào Ma trận Rủi ro ở Mục 8.**

### 1.3 Bộ Câu Hỏi 6 Trục Linh Hoạt (Tự Thích Ứng Mọi Lĩnh Vực — Không Khuôn Mẫu Cứng)
*(Bán lẻ, cho thuê, phòng khám, đặt sân, khách sạn, giáo dục, xếp lịch, logistics, SaaS quản trị, AI-assisted ops... Chỉ giữ các trục phù hợp domain thật, tự thay thế trục không áp dụng bằng trục đặc thù của bài toán.)*

1. **Trục 1 — Mô hình kinh doanh & Quy mô tổ chức:**
   - 1 cửa hàng / 1 kho / 1 cơ sở hay đa chi nhánh? Trực tiếp (B2C/B2B) hay sàn trung gian (marketplace)?
   - Cách phục vụ: Online hoàn toàn, Online đặt + Offline đến nhận/sử dụng, hay có giao nhận bên thứ 3?
2. **Trục 2 — Đối tượng trung tâm & Đơn vị quản lý (Chống nhầm cấp độ):**
   - Quản lý theo **loại/số lượng tổng** (SKU: 10 áo size M) hay theo **từng vật phẩm/tài nguyên định danh riêng** (Serial/Mã riêng: Lều `L001..L005`, Phòng `P101`, Sân `S1`, Bác sĩ `BS01` theo khung giờ)?
   - Nếu là dịch vụ theo lịch: đơn vị tính thời gian là gì (giờ, ca, ngày 24h làm tròn lên)? Có cho phép nhận/trả/giao làm nhiều đợt không?
3. **Trục 3 — Dòng tiền, Cọc, Phụ phí & Hoàn tiền:**
   - Tiền gồm những loại nào tách bạch? (Tiền hàng/thuê, Tiền cọc bảo đảm, Thuế/phí giao nhận, Giảm giá/Khuyến mãi, Phụ phí phát sinh, Tiền hoàn).
   - Có thu trước/cọc không? Tích hợp cổng thanh toán sandbox thật hay thu tiền mặt/chuyển khoản xác nhận thủ công?
   - **Tách bạch tài chính:** Cọc có phải doanh thu không? (**Không!**). Doanh thu ghi nhận theo mốc nào (ngày hoàn tất/chốt nghiệm thu) vs Dòng tiền ghi nhận theo mốc nào (ngày thu/hoàn thành công)?
4. **Trục 4 — Nguồn cung, Kho & Khúc Hậu kỳ (Chống sót 50% nghiệp vụ):**
   - Tài nguyên/hàng hóa đi vào hệ thống từ đâu? (Nhà cung cấp + Phiếu nhập nháp → Kiểm hàng → Xác nhận nhập kho; hay tạo lịch trực/ca làm?).
   - Sau khi khách dùng/nhận xong thì chuyện gì xảy ra tiếp? (Trả 1 phần, quá hạn, hỏng/mất/bồi thường, khiếu nại/tranh chấp, đối soát cọc, bảo trì/giáng cấp/thanh lý, kiểm kê & phiếu điều chỉnh).
5. **Trục 5 — Chứng từ, Phê duyệt & Bất biến Lịch sử:**
   - Hành động nào nhân viên tự làm được, hành động nào **bắt buộc Quản trị viên phê duyệt** (duyệt nhập kho, duyệt phụ phí vượt ngưỡng, duyệt báo mất, duyệt hủy phía cửa hàng, duyệt điều chỉnh sau chốt)?
   - Chứng từ nào **đã chốt thì CẤM sửa đè / xóa cứng** (phải lập phiếu điều chỉnh có lý do + người duyệt)?
6. **Trục 6 — Tác nhân, Ngoại lệ ngầm & Báo cáo:**
   - Có bao nhiêu vai trò đăng nhập hệ thống, và thực thể nào **chỉ được quản lý dữ liệu hoặc tích hợp chứ KHÔNG có tài khoản đăng nhập** (VD: Nhà cung cấp, Cổng thanh toán, Dịch vụ Email/SMS/AI)?
   - Bắt buộc rà đủ **8 ngoại lệ kinh điển**:
     1. Hủy trước vs sau khi thanh toán/đặt cọc.
     2. Hết hạn giữ chỗ tự động giải phóng tài nguyên/kho.
     3. Nhiều người đặt cùng món/khung giờ cuối cùng tại một thời điểm (tranh chấp đồng thời / race condition).
     4. Đổi giá, đổi chính sách, đổi thông tin danh mục không làm biến dạng đơn/chứng từ cũ (**Snapshot**).
     5. Khóa tài khoản khi người dùng đang có giao dịch/đơn dở dang.
     6. Thông báo kết quả thanh toán (callback/webhook) gửi lặp nhiều lần hoặc đến muộn sau khi đơn đã hết hạn/hủy.
     7. Sửa hoặc ngừng sử dụng hồ sơ/sản phẩm/nhà cung cấp không làm mất hoặc sai lệch chứng từ lịch sử.
     8. Giới hạn lượt sử dụng mã khuyến mãi khi nhiều người áp dụng đồng thời.

---

## 2. Bước 2 — Soạn `docs/DAC_TA_NGHIEP_VU.md` Đầy Đủ 9 Mục Chuẩn

File `docs/DAC_TA_NGHIEP_VU.md` **BẮT BUỘC** có đủ 9 mục sau (ghép trực tiếp vào Chương 1 & Chương 2 báo cáo OOAD + làm nguồn chân lý cho toàn bộ dự án):

### Mục 1: Tổng quan Đề tài, Bài toán & Mục tiêu
- **1.1 Tên đề tài:** Ngắn gọn, nêu rõ đối tượng quản lý và phạm vi cốt lõi.
- **1.2 Lý do chọn đề tài:** Nêu rõ nỗi đau vận hành thực tế khi làm thủ công/rời rạc (trùng lịch, sót đồ, nhầm tiền cọc, mất dấu chứng từ, sai báo cáo...).
- **1.3 Bài toán cần giải quyết:** Liệt kê 4–6 bài toán nghiệp vụ & kỹ thuật trọng tâm nhất.
- **1.4 Mục tiêu hệ thống:** Mục tiêu tổng quát + Mục tiêu cụ thể cho từng nhóm người dùng và tổ chức vận hành.
- **1.5 Phạm vi & Giới hạn (4 chiều bắt buộc):**
  - *Phạm vi tổ chức:* Số cơ sở/kho, mô hình chi nhánh, vai trò đối tác/nhà cung cấp.
  - *Phạm vi nghiệp vụ:* Liệt kê đầy đủ các mảng nằm trong phạm vi xây dựng.
  - *Cách thức phục vụ:* Online/offline, quy tắc gộp đơn, giao nhận nhiều đợt, quy trình xác nhận.
  - *Ngoài phạm vi (Out-of-Scope):* Ghi dứt khoát những gì **KHÔNG làm** để chốt ranh giới dự án, chống phình phạm vi (scope creep).
  - *Bảng phân tầng MVP vs Mở rộng (Nice-to-Have).*
- **1.6 Kết quả dự kiến & Tiêu chí đáp ứng (Success Criteria):** Hệ thống chỉ được coi là đạt khi thỏa mãn các tiêu chí định lượng, kiểm chứng được (VD: 0% trường hợp nhận đơn vượt khả dụng; 100% biến động kho có chứng từ truy vết; chênh lệch đối soát tiền = 0).

### Mục 2: Vòng đời Nghiệp vụ Khép kín, Từ điển Ngôn ngữ Chung & Phân biệt Khái niệm
- **2.1 Quy trình vận hành tổng thể (End-to-End Lifecycle):** Đánh số bước `1 → N` khép kín từ nguồn cung/thiết lập → tìm kiếm/đặt chỗ → thanh toán/cọc → thực thi/giao nhận → hậu kỳ/đối soát/bảo trì → báo cáo quản trị. Kèm dòng sự kiện chính từ Mini Event Storming.
- **2.2 Từ điển Ngôn ngữ Chung (Ubiquitous Language) & Phân biệt Khái niệm Dễ nhầm (Domain Disambiguation):**
  - Định nghĩa thống nhất các thuật ngữ cốt lõi trong miền (mỗi thuật ngữ chỉ có 1 tên gọi duy nhất xuyên suốt toàn dự án).
  - Bảng phân biệt rạch ròi các cặp khái niệm hay bị đánh đồng (VD: *Sản phẩm mẫu vs Đơn vị tài nguyên định danh*; *Doanh thu vs Tiền cọc vs Dòng tiền*; *Phiếu nhập mua hàng vs Phiếu nhận trả*; *Phiếu nháp vs Phiếu đã chốt*; *Trạng thái lưu cứng vs Nhãn tính toán động*).

### Mục 3: Tác nhân, Ma trận Quyền & Đối tượng ngoài Hệ thống
- Bảng `Tác nhân | Nhu cầu sử dụng | Quyền nghiệp vụ chi tiết`.
- **Quy tắc ranh giới quyền (Authorization & Ownership Boundaries):**
  - Phân tách sở hữu dữ liệu (khách hàng chỉ xem/thao tác trên dữ liệu của chính mình).
  - Đăng ký công khai tuyệt đối không tự cấp quyền nội bộ.
  - Phân tách trách nhiệm (Segregation of Duties): nhân viên không tự duyệt khoản vượt hạn mức/phụ phí đặc biệt do chính mình lập.
  - Xử lý nhất quán khi tài khoản bị khóa giữa chừng lúc vẫn còn đơn/giao dịch dở dang.
- **Đối tượng & Dịch vụ ngoài Hệ thống (External Entities / Systems):** Liệt kê rõ thực thể chỉ quản lý dữ liệu không đăng nhập (VD: Nhà cung cấp) và hệ thống ngoài tích hợp (Cổng thanh toán, Email/SMS, Dịch vụ AI — nêu rõ giới hạn: dịch vụ phụ trợ không tự tạo đơn hay quyết định tài chính).

### Mục 4: KHÓA CỨNG Danh sách N Phân hệ Chính thức (`PH1..PHn`)
> **LUẬT BẮT BUỘC (1-to-1 Traceability):** Số lượng, thứ tự và tên của `PH1..PHn` chốt ở đây là **BẤT BIẾN** cho toàn bộ các pha sau:
> - `BFD` cấp 1 = `PH1..PHn`
> - `Use Case` (`UC1.x..UCn.x`) = `PH1..PHn`
> - `Sequence` & `Class Diagram` = nhóm theo `PH1..PHn`
> - `UI SCR-xx` = gắn mã `PH1..PHn`
> - Cấu trúc thư mục mã nguồn (Backend Modules & Frontend Features) = ánh xạ 1-1 từ `PH1..PHn`.
> **CẤM tự ý gộp/tách hoặc đổi tên phân hệ ở các pha sau!** Nếu thực sự cần đổi, phải cập nhật ngược về Mục 4 của file này trước.

- Lập bảng tổng quan `PH1..PHn`: `Mã PH | Tên Phân hệ chính thức | Tác nhân tham gia | Nhóm chức năng cốt lõi | Ưu tiên (MVP / Nice-to-Have)`.
- Với **mỗi Phân hệ `PHk`**, viết 1 mục mô tả chi tiết theo góc nhìn nghiệp vụ (khớp chuẩn mục 2.4–2.13 Báo cáo OOAD) + liệt kê các **nhóm nghiệp vụ cấp cao** thuộc phân hệ đó kèm: *Tác nhân, Điều kiện, Cách hoạt động, Ngoại lệ chính, Kết quả* (làm đầu vào trực tiếp cho Pha 2 bung thành `UCk.1, UCk.2...`).

### Mục 5: Danh sách Thực thể Nghiệp vụ (Business Entities)
- Bảng 3 cột: `Tên thực thể (Tiếng Việt) | Vai trò Miền (Aggregate Root / Entity / Audit Log) | Ý nghĩa & Thông tin cốt lõi cần quản lý`.
- Bao gồm đầy đủ cả thực thể vận hành lẫn thực thể lịch sử/kiểm toán (Lịch sử trạng thái, Nhật ký thao tác, Thông báo, Cấu hình phiên bản).
- Ghi chú rõ thực thể nào **KHÔNG ĐƯỢC XÓA CỨNG (No Hard Delete)** mà chỉ đổi trạng thái ngừng hoạt động/ngừng hợp tác để bảo toàn tính toàn vẹn chứng từ cũ.

### Mục 6: Bất biến Miền (Domain Invariants), Quy tắc Nghiệp vụ & Công thức Tính toán
> Không viết chung chung *"hệ thống tự tính tiền"* hay *"không được trùng lịch"*. Phải định danh từng **Bất biến Miền (`INV-01..INV-n`)**, chốt công thức chính xác đến từng đơn vị nhỏ nhất và bắt buộc kèm **Ví dụ bằng số cụ thể**!

- **6.0 Bảng Bất biến Miền (Domain Invariants — chuẩn DDD + IEEE 29148):** Mã `INV-xx`, Mô tả bất biến (luôn phải đúng tại mọi thời điểm), Phạm vi nhất quán (**Mạnh — Trong 1 giao dịch** vs **Sau cùng — Bất đồng bộ**), Cách kiểm chứng.
- **6.1 Quy tắc Thời gian, Múi giờ & Khả dụng / Trùng lịch:** Quy chuẩn múi giờ nghiệp vụ, quy đổi đơn vị tính, công thức kiểm tra giao khoảng thời gian (`StartA < EndB && EndA > StartB` kèm thời gian đệm vệ sinh/bảo trì nếu có), nguyên tắc không giữ chỗ/trừ kho 2 lần + **Ví dụ bằng số**.
- **6.2 Bảng Công thức Tài chính (Giá, Giảm giá, Cọc, Thuế/Phí, Hoàn tiền, Thu bổ sung):** Bảng `Khoản tính | Công thức chính xác | Quy tắc làm tròn & Snapshot` + **Ví dụ bằng số xuyên suốt từ lúc đặt đến lúc tất toán**.
- **6.3 Bảng Quy tắc Phụ phí / Phạt / Bồi thường (nếu có):** Loại phí, căn cứ tính, điều kiện bằng chứng (ảnh/biên bản), ngưỡng cần quản trị duyệt, nguyên tắc không tính trùng tổn thất.
- **6.4 Quy tắc Chứng từ Đầu vào / Nhập kho & Quy tắc Báo cáo (Doanh thu vs Dòng tiền):** Nêu rõ trạng thái chứng từ nào được cộng vào kho và báo cáo (phiếu nháp/hủy tuyệt đối không cộng), phân biệt rành mạch Doanh thu / Dòng tiền thực thu-thực chi / Cọc đang giữ hộ.

### Mục 7: Vòng đời & Quy tắc Trạng thái Nghiệp vụ
- Với từng đối tượng có vòng đời phức tạp (Đơn hàng/Đơn dịch vụ, Phiếu nhập/Chứng từ, Tài nguyên/Thiết bị, Giao dịch thanh toán/Hoàn tiền):
  - Bảng `Trạng thái | Ý nghĩa nghiệp vụ | Điều kiện chuyển tiếp hợp lệ`.
  - Liệt kê tường minh các **chuyển trạng thái CẤM** và **nguyên tắc bất biến** (VD: không dùng quyền Quản trị để nhảy cóc trạng thái hay bỏ qua nghĩa vụ tài chính; không tự khôi phục đơn đã hủy khi hoàn tiền lỗi).
  - Phân biệt rõ **Trạng thái chính (Lưu trữ bền vững)** vs **Nhãn theo dõi tính toán động** (VD: `Quá hạn`, `Trả một phần`, `Sắp đến hạn`).

### Mục 8: Kiểm toán (Audit Trail), Bảo toàn Lịch sử, Ngoại lệ & Ma trận Rủi ro Miền
- **8.1 Quy tắc Kiểm toán (Audit Trail):** Danh sách mọi hành động bắt buộc ghi nhật ký bất biến (ai thực hiện, thời điểm, đối tượng, giá trị trước/sau, lý do).
- **8.2 Bảo toàn Lịch sử (Snapshot Rules):** Liệt kê mọi thông tin phải chụp bản sao cứng tại thời điểm phát sinh chứng từ (đơn giá, chính sách cọc/phạt, tên/thông tin danh mục, tên đối tác).
- **8.3 Bảng Xử lý 8 Ngoại lệ Kinh điển:** Quy định rõ hành vi mong đợi của hệ thống cho đủ 8 tình huống ở Mục 1.3.
- **8.4 Ma trận Rủi ro Miền (Domain Risk Matrix):** Chuyển toàn bộ **Hotspots** từ Mini Event Storming và các điểm nhạy cảm về tiền/tồn kho/đồng thời vào bảng chấm điểm `Xác suất (1–5) × Tác động (1–5) = Điểm rủi ro`, kèm chiến lược giảm thiểu và liên kết mã `INV-xx`.

### Mục 9: Yêu cầu Phi chức năng (NFRs — 6 Khía cạnh chuẩn OOAD + IEEE 29148)
Bắt buộc cụ thể hóa **có chỉ số đo kiểm được** cho đủ 6 nhóm:
1. **Dễ sử dụng (Usability):** Ngôn ngữ giao diện, hỗ trợ đa thiết bị (Desktop/Mobile), mục tiêu số bước hoàn tất tác vụ vận hành chính, thông báo lỗi rõ nguyên nhân & cách khắc phục, tuân thủ trợ năng cơ bản.
2. **Bảo mật & Phân quyền (Security & RBAC):** Băm mật khẩu chuẩn an toàn, xác thực phiên/token an toàn, kiểm soát phân quyền theo vai trò & quyền sở hữu (chống truy cập chéo IDOR), phòng chống tấn công web phổ biến (Injection, XSS, CSRF), không ghi thông tin nhạy cảm/mật khẩu/PII ra log.
3. **Tính chính xác & Nhất quán (Accuracy & Consistency):** Giao dịch nguyên tử (ACID), chống tranh chấp đồng thời (race condition), tính lũy đẳng (idempotency) cho mọi giao dịch tiền và thông báo thanh toán, bảo toàn snapshot chứng từ, không sai số dấu phẩy động khi tính tiền.
4. **Khả năng đáp ứng (Performance):** Ngưỡng thời gian phản hồi mục tiêu (VD: P95 ≤ 300ms cho truy vấn danh sách, ≤ 800ms cho tạo đơn), bắt buộc phân trang cho mọi danh sách lớn, hiển thị trạng thái đang xử lý rõ ràng.
5. **Độ tin cậy & Khôi phục (Reliability & Recovery):** Lưu bền vững trạng thái giao dịch đang chờ (không chỉ giữ trong bộ nhớ tạm), sao lưu định kỳ & mục tiêu khôi phục (RPO/RTO), cơ chế đối soát lại giao dịch khi mất kết nối bên thứ 3.
6. **Khả năng bảo trì (Maintainability):** Chính sách/danh mục/bảng giá cấu hình động có phiên bản (versioned), kiến trúc phân tách rõ theo `PH1..PHn`, nhật ký truy vết đủ để tái hiện sự cố.

---

## 3. Template Mẫu Chuẩn (Tích hợp trực tiếp vào `docs/DAC_TA_NGHIEP_VU.md`)

### 3.1 Template Bảng Phân biệt Khái niệm & Từ điển Ngôn ngữ Chung (Mục 2)
```markdown
| Thuật ngữ chuẩn (Ubiquitous Language) | Định nghĩa chính thức | Dễ nhầm với | Điểm khác biệt cốt lõi |
| :--- | :--- | :--- | :--- |
| **Doanh thu** | Khoản tiền dịch vụ/hàng hóa được ghi nhận khi đơn đạt trạng thái `Hoàn tất`. | Tiền cọc, Dòng tiền | Tiền cọc là khoản giữ hộ (nợ phải trả lại khách), không phải doanh thu. |
| **Phiếu nháp** | Chứng từ đang soạn, chưa được xác nhận/duyệt. | Phiếu đã chốt | Phiếu nháp được sửa/xóa và KHÔNG làm thay đổi tồn kho hay báo cáo. |
```

### 3.2 Template Bảng Khóa cứng `PH1..PHn` (Mục 4)
```markdown
| Mã PH | Tên Phân hệ chính thức (BẤT BIẾN) | Tác nhân tham gia | Nhóm chức năng cốt lõi | Ưu tiên |
| :--- | :--- | :--- | :--- | :--- |
| `PH1` | Quản lý Tài khoản & Phân quyền | Khách, Nhân viên, Quản trị viên | Đăng ký, đăng nhập, hồ sơ, quản lý vai trò & khóa tài khoản | MVP |
| `PH2` | Quản lý Danh mục & Tài nguyên | Khách, Nhân viên, Quản trị viên | Quản lý loại sản phẩm/dịch vụ, đơn vị định danh, giá & chính sách | MVP |
| `PH3` | Quản lý Nguồn cung & Nhập kho | Nhân viên, Quản trị viên | Quản lý nhà cung cấp, phiếu nhập nháp, kiểm nhận, duyệt tăng kho | MVP |
| ... | ... | ... | ... | ... |
```

### 3.3 Template Bảng Bất biến Miền — Domain Invariants (Mục 6.0)
```markdown
| Mã INV | Nội dung Bất biến (Luôn phải đúng) | Mức nhất quán | Phân hệ sở hữu | Cách kiểm chứng |
| :--- | :--- | :--- | :--- | :--- |
| `INV-01` | Tổng số lượng giữ chỗ + đang sử dụng tại mọi khung thời gian không bao giờ vượt quá tổng số lượng khả dụng. | Mạnh (Trong 1 giao dịch) | `PH2`, `PH4` | Gửi 2 yêu cầu đặt đồng thời món cuối → chỉ đúng 1 yêu cầu thành công. |
| `INV-02` | Mọi khoản thu/hoàn tiền với cùng mã yêu cầu giao dịch chỉ được ghi nhận tối đa 1 lần (Idempotency). | Mạnh (Trong 1 giao dịch) | `PH5` | Gửi lặp callback thanh toán 3 lần → số dư & trạng thái chỉ cập nhật 1 lần. |
| `INV-03` | Chứng từ đã chốt (`Đã xác nhận`/`Hoàn tất`) không thể sửa trực tiếp giá trị tiền hoặc xóa cứng. | Mạnh (Trong 1 giao dịch) | Toàn hệ thống | Gửi yêu cầu sửa/xóa chứng từ đã chốt → bị từ chối rõ ràng. |
```

### 3.4 Template Bảng Công thức Tài chính & Ví dụ Số (Mục 6.2)
```markdown
| Khoản tính | Công thức chính xác | Quy tắc làm tròn & Snapshot |
| :--- | :--- | :--- |
| Tạm tính (`T`) | `Σ (Đơn giá snapshot × Số lượng × Số đơn vị thời gian)` | Đơn vị tiền nguyên (VNĐ), chụp đơn giá tại lúc tạo đơn. |
| Giảm giá (`G`) | `min(T × Tỷ lệ giảm, Mức giảm tối đa)` (làm tròn xuống hàng nghìn hoặc đơn vị nhỏ nhất) | Chụp mã & điều kiện khuyến mãi tại lúc áp dụng. |
| Tiền cọc (`C`) | `Σ (Định mức cọc snapshot × Số lượng)` | Tách riêng hoàn toàn khỏi Doanh thu. |
| Tổng cần trả ban đầu | `(T - G) + Phí dịch vụ/giao nhận + C` | Lưu cố định trong bản ghi đơn hàng. |
| Tiền hoàn cọc khi tất toán | `max(0, C - Tổng phụ phí/bồi thường đã duyệt)` | Nếu `Phụ phí > C`, chênh lệch chuyển thành `Thu bổ sung`. |

**Ví dụ minh họa bằng số:**
- Khách đặt 2 thiết bị đơn giá `150.000đ/ngày` trong `2 ngày`, cọc `500.000đ/thiết bị`, mã giảm `10%` (tối đa `100.000đ`).
- `T = 2 × 150.000 × 2 = 600.000đ`; `G = min(60.000, 100.000) = 60.000đ`; `C = 2 × 500.000 = 1.000.000đ`.
- Khách thanh toán ban đầu: `(600.000 - 60.000) + 1.000.000 = 1.540.000đ` *(Dòng tiền vào = 1.540.000đ; Doanh thu tạm ghi nhận = 0đ vì chưa hoàn tất)*.
- Khi trả hàng, phát sinh phụ phí trễ hạn đã duyệt `100.000đ`:
  - Hoàn cọc cho khách: `1.000.000 - 100.000 = 900.000đ`.
  - Khi đơn chuyển `Hoàn tất`: **Doanh thu ghi nhận = `540.000 + 100.000 = 640.000đ`**; **Dòng tiền ròng = `1.540.000 - 900.000 = 640.000đ`**. *(Khớp tuyệt đối!)*
```

### 3.4b Chuẩn Cú Pháp EARS 5 Mẫu Câu (Loại bỏ 100% Yêu cầu Mơ hồ — Áp dụng Mọi Hệ thống)
> Khi viết quy tắc nghiệp vụ hoặc ràng buộc kiểm chứng được (từ Web, Mobile đến CLI/Thuật toán/IoT), dùng **5 mẫu câu EARS** thay vì câu văn cảm tính kiểu *"hệ thống sẽ hỗ trợ xử lý nhanh"*:

| Loại yêu cầu (EARS) | Khuôn mẫu câu tiếng Việt | Ví dụ thực tế chuẩn xác |
|---|---|---|
| **1. Ubiquitous** *(Luôn đúng)* | `Hệ thống PHẢI <hành vi bắt buộc>.` | `Hệ thống PHẢI lưu mọi mốc thời gian nghiệp vụ theo chuẩn UTC.` |
| **2. Event-Driven** *(Khi có sự kiện)* | `KHI <sự kiện kích hoạt>, hệ thống PHẢI <phản hồi>.` | `KHI khách xác nhận đặt đơn, hệ thống PHẢI giữ tồn kho trong 15 phút và tạo mã đơn duy nhất.` |
| **3. State-Driven** *(Khi đang ở trạng thái)* | `TRONG KHI <đối tượng ở trạng thái X>, hệ thống PHẢI <ràng buộc/cho phép>.` | `TRONG KHI đơn ở trạng thái Chờ thanh toán, hệ thống PHẢI cho phép khách hủy đơn với phí 0đ.` |
| **4. Unwanted Behavior** *(Ngoại lệ/Lỗi)* | `NẾU <điều kiện lỗi/xung đột>, THÌ hệ thống PHẢI <từ chối/khôi phục>.` | `NẾU số lượng khả dụng < số lượng yêu cầu, THÌ hệ thống PHẢI từ chối tạo đơn và giữ nguyên giỏ hàng.` |
| **5. Optional Feature** *(Tùy cấu hình)* | `Ở NƠI <tính năng/cấu hình Y được bật>, hệ thống PHẢI <hành vi>.` | `Ở NƠI cấu hình phê duyệt nhiều cấp được bật, hệ thống PHẢI chuyển khoản phụ phí vượt ngưỡng sang Quản trị viên.` |

### 3.5 Template Ma trận Rủi ro Miền — Domain Risk Matrix (Mục 8.4)
```markdown
| Mã Rủi ro | Điểm nóng (Hotspot) / Mô tả rủi ro | Xác suất (1–5) | Tác động (1–5) | Điểm (P×I) | Bất biến liên quan | Chiến lược giảm thiểu |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `RISK-01` | Hai khách đặt cùng lúc đơn vị tài nguyên cuối cùng gây bán vượt khả dụng (overselling). | 4 | 5 | **20 (Cao)** | `INV-01` | Giữ chỗ có thời hạn (TTL) + khóa đồng bộ ở tầng giao dịch dữ liệu. |
| `RISK-02` | Cổng thanh toán gửi thông báo thành công sau khi đơn đã bị tự hủy do hết hạn giữ chỗ. | 3 | 5 | **15 (Cao)** | `INV-02` | Kiểm tra trạng thái đơn trước khi xác nhận; nếu đơn đã hủy, ghi nhận treo đối soát/hoàn tiền tự động, không tự khôi phục đơn vượt kho. |
| `RISK-03` | Nhân viên tự ý áp phụ phí cao hoặc xóa chứng từ gian lận. | 2 | 5 | **10 (TB)** | `INV-03` | Áp ngưỡng phê duyệt Quản trị viên + bắt buộc ảnh bằng chứng + nhật ký kiểm toán bất biến. |
```

### 3.6 Template Bảng Yêu cầu Phi chức năng Định lượng (Mục 9)
```markdown
| Mã NFR | Nhóm | Yêu cầu cụ thể (Đo kiểm được theo IEEE 29148) | Cách kiểm chứng |
| :--- | :--- | :--- | :--- |
| `NFR-01` | Performance | 95% (P95) truy vấn danh sách/tìm kiếm phản hồi ≤ 300ms ở tải 50 người dùng đồng thời; mọi danh sách bắt buộc phân trang (tối đa 50 bản ghi/trang). | Kiểm thử tải (Load Test) & kiểm tra tham số phân trang. |
| `NFR-02` | Security | 100% điểm truy cập dữ liệu cá nhân kiểm tra quyền sở hữu (chống IDOR); mật khẩu băm bằng thuật toán kháng brute-force; 0 bí mật/mật khẩu xuất hiện trong log. | Kiểm thử bảo mật (IDOR test) & rà soát log. |
| `NFR-03` | Accuracy | 0 sai số làm tròn tiền tệ; 100% giao dịch thanh toán hỗ trợ lũy đẳng (idempotency). | Kiểm thử tự động tính toán tiền & gửi lặp webhook. |
```

---

## 4. Danh sách Anti-Patterns (Lỗi hay mắc phải cần TRÁNH)

1. **Lẫn ngôn ngữ kỹ thuật vào Pha 0–1:** Viết *"tạo bảng `orders` có `varchar(255)` và dùng JWT/Redis"* trong đặc tả nghiệp vụ → Làm sai bản chất Domain Discovery và trói chặt thiết kế quá sớm.
2. **Chia `PH1..PHn` theo tầng kỹ thuật thay vì miền nghiệp vụ:** Chia thành *"PH1: Giao diện, PH2: API, PH3: Cơ sở dữ liệu"* → Sai hoàn toàn chuẩn OOAD & DDD; phân hệ phải chia theo năng lực nghiệp vụ (Tài khoản, Danh mục, Nhập kho, Đặt đơn, Thanh toán, Vận hành, Báo cáo...).
3. **Bỏ quên "đầu vào" và "khúc hậu kỳ":** Chỉ mô tả luồng khách đặt hàng màu hồng, bỏ sót nhập nguồn/tạo lịch, trả một phần, hỏng/mất/bồi thường, hoàn cọc, kiểm kê và đối soát.
4. **Đánh đồng Tiền cọc = Doanh thu hoặc Dòng tiền = Doanh thu:** Gây sai lệch nghiêm trọng toàn bộ báo cáo tài chính khi bảo vệ hoặc vận hành thật.
5. **Viết công thức và NFR cảm tính:** Ghi *"tính tiền theo số ngày"*, *"hệ thống xử lý nhanh và bảo mật cao"* mà không có công thức chính xác, không có ví dụ số và không có ngưỡng đo kiểm theo IEEE 29148.
6. **Cấp tài khoản đăng nhập vô lý cho đối tượng ngoài:** Vẽ Nhà cung cấp hay Cổng thanh toán như người dùng đăng nhập vào giao diện quản trị trong khi phạm vi dự án chỉ quản lý dữ liệu hoặc gọi tích hợp.
7. **Quên quy tắc Snapshot & Cấm xóa cứng:** Cho phép sửa giá hoặc xóa danh mục làm biến dạng toàn bộ hóa đơn, báo cáo của các tháng trước.
8. **Không chốt mục Ngoài phạm vi (Out-of-Scope):** Dẫn đến đề tài phình to vô hạn ở các pha sau, mất kiểm soát tiến độ.

---

## 5. Tự Kiểm Định Chất Lượng (Quality Gate — Domain Completeness Scorecard)

Trước khi trình `docs/DAC_TA_NGHIEP_VU.md` cho người dùng duyệt, agent tự kiểm tra đủ **12 tiêu chí** (chỉ đánh dấu đạt khi có bằng chứng thật trong file):

- [ ] **1.** Đã khảo sát đối chiếu 2–3 hệ thống thực tế kèm bảng những gì học & những gì loại?
- [ ] **2.** Đã rà soát dòng sự kiện nghiệp vụ (Mini Event Storming) và gom mọi điểm mù (Hotspots) vào Ma trận Rủi ro?
- [ ] **3.** Vòng đời nghiệp vụ đã khép kín từ đầu vào (nguồn cung) → lõi → hậu kỳ/đối soát → báo cáo?
- [ ] **4.** Đã có Từ điển Ngôn ngữ Chung (Ubiquitous Language) & phân biệt rạch ròi các khái niệm dễ nhầm?
- [ ] **5.** Đã chốt rõ Phạm vi 4 chiều (tổ chức, nghiệp vụ, cách phục vụ, ngoài phạm vi), bảng MVP vs Nice-to-Have & Tiêu chí đáp ứng đo được?
- [ ] **6.** Đã **khóa cứng danh sách N Phân hệ chính thức (`PH1..PHn`)** với mã, tên gọi, tác nhân và nhóm nghiệp vụ cấp cao thống nhất?
- [ ] **7.** Đã liệt kê đủ Thực thể nghiệp vụ, đánh dấu thực thể gốc (Aggregate Root) và quy tắc cấm xóa cứng (No Hard Delete)?
- [ ] **8.** Đã định danh bảng **Bất biến Miền (`INV-01..INV-n`)** và mọi công thức tính thời gian/khả dụng/tiền/phụ phí đều có **ví dụ bằng số cụ thể**?
- [ ] **9.** Đã có bảng trạng thái + điều kiện chuyển tiếp hợp lệ + chuyển trạng thái CẤM + phân biệt trạng thái lưu cứng vs nhãn tính động?
- [ ] **10.** Đã xử lý rõ cả **8 ngoại lệ kinh điển** (hủy, hết hạn, race condition, snapshot, khóa tài khoản, callback lặp/muộn, sửa chứng từ đã chốt, giới hạn khuyến mãi)?
- [ ] **11.** Đã có **Ma trận Rủi ro Miền (Domain Risk Matrix)** chấm điểm `P × I` và phương án giảm thiểu?
- [ ] **12.** Đã đủ 6 nhóm NFRs chuẩn OOAD có chỉ số đo kiểm được (IEEE 29148) và **100% trung lập công nghệ**, chưa lẫn chi tiết SQL/code?

---

## 6. Đầu ra & Cổng duyệt (Gate)
- Xuất file **`docs/DAC_TA_NGHIEP_VU.md`** + bản tóm tắt ngắn các rủi ro điểm cao (`RISK-xx`) và quyết định cần người dùng chốt.
- **Dừng lại chờ người dùng duyệt (`Accept`)**. Sau khi chốt cứng `PH1..PHn` và `docs/DAC_TA_NGHIEP_VU.md`, đề xuất chuyển sang **`/ooad-sdlc bfd`**.
