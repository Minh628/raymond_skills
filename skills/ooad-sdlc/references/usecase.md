# PHA 2b: SƠ ĐỒ USE CASE & ĐẶC TẢ USE CASE CHI TIẾT (`usecase`)

> **Mục tiêu:** Chuyển hóa **1-1 tuyệt đối** từ `docs/DAC_TA_NGHIEP_VU.md` và `docs/diagrams/bfd/` thành bộ hồ sơ Use Case hoàn chỉnh lưu gọn trong **`docs/diagrams/usecases/`**, theo chuẩn **Alistair Cockburn + GearGo (tách mịn EBP) + Cải tiến chống boilerplate & BDD Gherkin**:
> 1. **Đặc tả Chi tiết toàn bộ N Phân hệ (`docs/diagrams/usecases/DAC_TA_USE_CASES.md`)** — 100% không rút gọn, đủ cả Use Case chính (`UCk.y`) và Phụ lục Use Case hỗ trợ (`UCk.y.z`).
> 2. **Thư mục con Sơ đồ PlantUML (`docs/diagrams/usecases/puml/`)** — `UseCase_Overview.puml` + N file phân hệ `UC_PH1_*.puml .. UC_PHn_*.puml`, khớp **100% số lượng mã UC** với `DAC_TA_USE_CASES.md` (VD: có 80 UC trong đặc tả thì trên toàn bộ `.puml` bắt buộc có đủ đúng 80 UC đó).

---

## 0. Điều kiện đầu vào & Luật Khóa cứng 1-1 (Bắt buộc)

1. Đọc kỹ `docs/DAC_TA_NGHIEP_VU.md` (Mục 3 Tác nhân, Mục 4 `PH1..PHn`, Mục 6 Bất biến `INV-xx` & Công thức, Mục 7 Trạng thái, Mục 8 Ngoại lệ) và toàn bộ `docs/diagrams/bfd/BFD_*.mmd`. Nếu chưa có BFD, chạy `/ooad-sdlc bfd` trước.
2. **LUẬT KHÓA CỨNG 1-1 (3 CHIỀU):**
   - `PH1..PHn` khớp 100% với `DAC_TA_NGHIEP_VU.md` và `BFD_Overview.mmd`.
   - Mọi nút lá `k.y` trên `BFD_Detail_*.mmd` ánh xạ 1-1 sang Use Case chính `UCk.y`.
   - **TỔNG SỐ USE CASE KHỚP 100%:** Danh sách mã `UCk.y` (chính) và `UCk.y.z` (hỗ trợ) trong `docs/diagrams/usecases/DAC_TA_USE_CASES.md` phải **trùng khớp 100% (độ lệch = 0)** với tổng số oval Use Case trên các file `docs/diagrams/usecases/puml/UC_PH*.puml`.
3. **100% Trung lập Công nghệ (Stack-Agnostic):** Đặc tả Use Case mô tả đối thoại hành vi và trao đổi giá trị nghiệp vụ giữa Tác nhân và Hệ thống — tuyệt đối không ghi tên API endpoint, bảng SQL, tên hàm code hay framework UI.
4. **Pre-Flight Clarification Gate (`ask_question` + Decision Lock):**
   - Trước khi viết bộ đặc tả hàng trăm dòng, kiểm tra mọi điểm còn mở về **phân quyền chi tiết theo từng role**, **mức độ tách `«include»`/`«extend»`**, **quy tắc ngoại lệ đặc thù** (hủy/duyệt/thông báo/tự động hóa) và **ngưỡng/thời hạn nghiệp vụ** → **BẮT BUỘC gọi `ask_question`** đa vòng và chốt bảng quyết định trước khi sinh `DAC_TA_USE_CASES.md` + `puml/*.puml` *(trừ khi user yêu cầu `fast mode`)*.
   - **Linh hoạt theo miền:** Mẫu trình bày EBP chỉ là cấu trúc giúp đặc tả sắc nét, không bắt chước cứng nội dung nghiệp vụ của bất kỳ dự án mẫu cũ nào.

---

## 1. Nguyên tắc Tách Mịn Use Case Chuẩn EBP (Học hỏi từ GearGo & Alistair Cockburn)

### 1.1 Quy tắc "Một Mục Tiêu Người Dùng = Một Use Case Chính" (Cấm gộp Mega-UC)
- **Mức Tóm tắt (Cloud / Kite Level):** Quy trình nghiệp vụ tổng thể → **Phân hệ `PHk`**.
- **Mức Mục tiêu Người dùng (Sea Level — EBP: Elementary Business Process):** **Chuẩn vàng cho Use Case chính `UCk.y`** (Coffee Break Test: 1 tác nhân ngồi xuống thực hiện liên tục 1 lần, đạt 1 mục tiêu có giá trị nghiệp vụ rõ ràng và để hệ thống ở trạng thái nhất quán).
  - **BẮT BUỘC tách mịn** các mục tiêu độc lập như chuẩn `GearGo`:
    - *Đúng:* Tách riêng `UC1.1 Đăng ký tài khoản`, `UC1.2 Đăng nhập`, `UC1.3 Đăng xuất`, `UC1.4 Khôi phục mật khẩu`, `UC1.5 Đổi mật khẩu`, `UC1.6 Xem hồ sơ cá nhân`, `UC1.7 Cập nhật hồ sơ cá nhân`, `UC1.8 Quản lý sổ địa chỉ`, `UC1.9 Tạo tài khoản nhân viên`, `UC1.10 Cập nhật & Phân quyền nhân viên`, `UC1.11 Tra cứu tài khoản`, `UC1.12 Khóa và mở khóa tài khoản`.
    - *Sai (Cấm):* Gộp *"Đăng nhập & Đăng xuất"* thành 1 UC, hoặc gộp *"Quản lý toàn bộ CRUD sản phẩm, tác giả, NXB"* vào 1 mega-UC khiến Sequence Diagram ở pha sau bị phình to không kiểm soát.
- **Mức Chức năng con (Sub-function — Fish Level):** Bước con bắt buộc lặp lại hoặc mở rộng có điều kiện → đặt làm **Use Case hỗ trợ `UCk.y.z`** (`«include»` / `«extend»`), đưa vào mục **`### Phụ lục: Các Use Case hỗ trợ Phân hệ k`** ở cuối mỗi phân hệ. **KHÔNG nâng chức năng con lên ngang hàng Use Case chính.**

---

## 2. Cấu trúc Thư mục Đầu ra Bắt buộc (`docs/diagrams/usecases/`)

```text
docs/diagrams/usecases/
├── DAC_TA_USE_CASES.md                 # Tài liệu đặc tả chi tiết 100% N phân hệ + Ma trận truy vết + Tổng kiểm
└── puml/                               # Thư mục con chứa toàn bộ sơ đồ PlantUML (.puml)
    ├── UseCase_Overview.puml           # Mức 1: Tổng quát toàn bộ Actor & PH1..PHn
    ├── UC_PH1_<TenNgan>.puml           # Mức 2: Chi tiết toàn bộ UC chính + UC hỗ trợ của PH1
    ├── ...
    └── UC_PHn_<TenNgan>.puml           # Mức 2: Chi tiết toàn bộ UC chính + UC hỗ trợ của PHn
```

---

## 3. Bước 1 — Vẽ Sơ đồ Use Case 2 Cấp trong `docs/diagrams/usecases/puml/` (PlantUML `.puml`)

> **Quy tắc Định dạng Bắt buộc:** Sơ đồ Use Case là sơ đồ **UML chuẩn**, **BẮT BUỘC dùng PlantUML (`.puml`, `@startuml ... @enduml`)**. **CẤM dùng Mermaid `.mmd` để giả lập Use Case.**

### 3.1 Quy tắc Ký hiệu UML Chính xác (Chống lỗi kinh điển)
- **Association (Actor ↔ Use Case — CẢ tác nhân chính lẫn tác nhân hệ thống ngoài `<<system>>`):**
  - **BẮT BUỘC dùng đường liền KHÔNG mũi tên (`--`)**: `Customer -- UC41`, `UC44 -- NotifSvc`, `UC45 -- Timer`.
  - **CẤM dùng `-->` hoặc `<--` cho Association.**
- **`<<include>>` (Bắt buộc luôn chạy cùng):** Mũi tên nét đứt trỏ **TỪ Use Case chính ĐẾN Use Case được include**:
  `UC12 ..> UC121 : <<include>>`
- **`<<extend>>` (Tùy chọn / Mở rộng khi thỏa điều kiện):** Mũi tên nét đứt trỏ **TỪ Use Case mở rộng ĐẾN Use Case gốc** (ngược chiều `<<include>>`!):
  `UC43 <.. UC431 : <<extend>>` (hoặc `UC431 ..> UC43 : <<extend>>`).
- **Kế thừa Tác nhân (Actor Generalization):** Mũi tên tam giác rỗng trỏ về tác nhân cha:
  `Customer --|> Guest : kế thừa quyền`, `Admin --|> Staff : kế thừa quyền`.
- **Giao diện đồng nhất:** Dùng `skinparam` chuẩn (không bóng đổ, bảng màu ấm rõ nét, `left to right direction`, `title` ghi rõ nguồn `docs/diagrams/usecases/DAC_TA_USE_CASES.md`, `note` làm rõ tiền điều kiện).

### 3.2 Template PlantUML Mẫu Chuẩn

```plantuml
@startuml UseCase_Overview
' File: docs/diagrams/usecases/puml/UseCase_Overview.puml (Mức 1 — Tổng quát toàn hệ thống)
skinparam monochrome false
skinparam shadowing false
skinparam defaultFontName Inter, Helvetica, sans-serif
skinparam ArrowColor #555
skinparam ActorBackgroundColor #FEF3E7
skinparam UsecaseBackgroundColor #FFFDF7
skinparam UsecaseBorderColor #B6855C
skinparam PackageBackgroundColor #F6EFE4
skinparam PackageBorderColor #B6855C
left to right direction

title [TÊN HỆ THỐNG] — Use-case diagram tổng quát (MVP)\nNguồn: PH1..PHn trong docs/DAC_TA_NGHIEP_VU.md

actor "Khách vãng lai\n(Guest)" as Guest
actor "Khách hàng\n(Customer)" as Customer
actor "Nhân viên\n(Staff)" as Staff
actor "Quản trị viên\n(Admin)" as Admin
actor "Cổng thanh toán" as PayGW <<system>>
actor "Dịch vụ Email/\nThông báo" as NotifSvc <<system>>

Customer --|> Guest : kế thừa quyền
Admin --|> Staff : kế thừa quyền

rectangle "HỆ THỐNG [TÊN HỆ THỐNG]" as System {
  usecase "PH1: Quản lý Tài khoản\n& Phân quyền" as PH1
  usecase "PH2: Tra cứu & Quản lý\nDanh mục" as PH2
}

Guest -- PH1
Guest -- PH2
Staff -- PH1
Admin -- PH1
PH1 -- NotifSvc

note bottom of PH1
  Tiền điều kiện xác thực:
  - Khách hàng phải đăng nhập (UC1.2) trước khi thực hiện các phân hệ giao dịch.
  Chi tiết từng phân hệ: docs/diagrams/usecases/puml/UC_PH1..PHn_*.puml
end note
@enduml
```

```plantuml
@startuml UC_PH1_TaiKhoanPhanQuyen
' File: docs/diagrams/usecases/puml/UC_PH1_TaiKhoanPhanQuyen.puml (Mức 2 — Chi tiết PH1)
skinparam monochrome false
skinparam shadowing false
skinparam defaultFontName Inter, Helvetica, sans-serif
skinparam ArrowColor #555
skinparam ActorBackgroundColor #FEF3E7
skinparam UsecaseBackgroundColor #FFFDF7
skinparam UsecaseBorderColor #B6855C
skinparam PackageBackgroundColor #F6EFE4
skinparam PackageBorderColor #B6855C
left to right direction

title PH1: Quản lý Tài khoản & Phân quyền — Use-case chi tiết\nNguồn: docs/diagrams/usecases/DAC_TA_USE_CASES.md

actor "Khách vãng lai\n(Guest)" as Guest
actor "Khách hàng\n(Customer)" as Customer
actor "Nhân viên\n(Staff)" as Staff
actor "Quản trị viên\n(Admin)" as Admin
actor "Dịch vụ Email/\nThông báo" as NotifSvc <<system>>

Customer --|> Guest : kế thừa quyền
Admin --|> Staff : kế thừa quyền

rectangle "PH1: Quản lý Tài khoản & Phân quyền" {
  usecase "UC1.1: Đăng ký\ntài khoản" as UC11
  usecase "UC1.2: Đăng nhập" as UC12
  usecase "UC1.2.1: Xác thực thông tin\n& Trạng thái tài khoản" as UC121
  usecase "UC1.3: Đăng xuất" as UC13
}

Guest -- UC11
Guest -- UC12
Customer -- UC13
Staff -- UC12
Staff -- UC13
UC11 -- NotifSvc
UC12 ..> UC121 : <<include>>
@enduml
```

---

## 4. Bước 2 — Đặc tả Chi tiết Theo Đúng N Phân hệ (`docs/diagrams/usecases/DAC_TA_USE_CASES.md`)

> **Chuẩn GearGo Cải tiến (100% Đầy đủ, Sắc nét, Không Boilerplate):**
> Kế thừa bố cục mạch lạc của `GearGo` (tách mịn UC chính, đánh số ngoại lệ phân cấp `2.1.` → `2.1.1.`, ghi rõ điểm mở rộng `EPk.y-<TEN>`, gom UC hỗ trợ vào `### Phụ lục: Các Use Case hỗ trợ Phân hệ k`), đồng thời **cải tiến 4 điểm vượt trội**:
> 1. **Thêm Ma trận Truy vết & Dòng Tổng kiểm (Audit Counter)** ngay đầu file để khóa cứng số lượng UC (Chính + Hỗ trợ = Tổng UC trên `.puml`).
> 2. **Cấm copy-paste dòng sự kiện phụ chung chung cho `UCk.y.z`** — mỗi UC hỗ trợ phải có ngoại lệ nghiệp vụ thật.
> 3. **Tách rõ Hậu điều kiện 2 vế** (*Thành công* vs *Cam kết tối thiểu khi thất bại — Minimal Guarantee*).
> 4. **Kèm Acceptance Criteria (Gherkin Declarative)** ngắn gọn để chuyển thẳng sang kiểm thử tự động Pha 7.

### 4.1 Cấu trúc Bắt buộc của File `docs/diagrams/usecases/DAC_TA_USE_CASES.md`

1. **Header & Tổng kiểm (Audit Summary):** Tổng số Phân hệ (`N`), Tổng số UC (`M = K Chính + H Hỗ trợ`), đối chiếu 1-1 với `docs/diagrams/bfd/` và `docs/diagrams/usecases/puml/`.
2. **Ma trận Truy vết Tổng hợp (`PHk ↔ BFD ↔ Mã UC ↔ Loại ↔ Tác nhân ↔ File .puml ↔ Bất biến INV-xx`).**
3. **Chi tiết từng Phân hệ `## PHÂN HỆ k (PHk): TÊN PHÂN HỆ`** (kèm 1 dòng mô tả phạm vi phân hệ):
   - Toàn bộ **Use Case chính (`### UCk.y – Tên Use Case`)**.
   - Cuối phân hệ là mục **`### Phụ lục: Các Use Case hỗ trợ Phân hệ k`** chứa toàn bộ **Use Case hỗ trợ (`### UCk.y.z – Tên Use Case`)** thuộc phân hệ đó.

### 4.2 Cấu trúc 10 Trường Chuẩn cho MỌI Use Case (`UCk.y` & `UCk.y.z`)

```markdown
### UC1.2 – Đăng nhập

- **Use Case ID:** `UC1.2`
- **Tên Use Case:** Đăng nhập
- **Cấp độ mục tiêu:** Sea Level (Use Case chính)
- **Tác nhân:** Khách vãng lai, Nhân viên *(Chính — Khách hàng kế thừa Khách vãng lai; Quản trị viên kế thừa Nhân viên)*
- **Tóm tắt:** Xác thực tài khoản và mở phiên làm việc đúng vai trò được cấp.
- **Tiền điều kiện:** Tài khoản đã tồn tại trong hệ thống; người dùng chưa có phiên đăng nhập hợp lệ cho lần truy cập này.
- **Dòng sự kiện chính:**
  1. Người dùng mở chức năng đăng nhập. Hệ thống hiển thị trường thông tin xác thực và liên kết khôi phục mật khẩu.
  2. Người dùng nhập định danh (email hoặc số điện thoại), mật khẩu và gửi yêu cầu. Hệ thống tiếp nhận thông tin và gọi **`UC1.2.1 – Xác thực thông tin & Trạng thái tài khoản`** (`«include»`).
  3. Hệ thống nhận kết quả xác thực hợp lệ, khởi tạo phiên làm việc gắn đúng vai trò hiện hành (`Khách hàng`, `Nhân viên`, `Quản trị viên`) và ghi nhận thời điểm đăng nhập (UTC).
  4. Hệ thống chuyển hướng người dùng vào không gian chức năng tương ứng với vai trò.
- **Dòng sự kiện phụ:**
  - 2.1. Sai thông tin đăng nhập hoặc tài khoản không tồn tại (`UC1.2.1` từ chối).
    - 2.1.1. Không cấp phiên; tăng bộ đếm thử sai; trả thông báo lỗi trung tính (không tiết lộ sai email hay mật khẩu) và quay lại bước 2.
  - 2.2. Tài khoản ở trạng thái `Bị khóa` hoặc vượt giới hạn thử sai.
    - 2.2.1. Từ chối truy cập ngay cả khi mật khẩu đúng; thông báo trạng thái khóa và kết thúc Use Case.
  - 3.1. Lỗi lưu trữ/khởi tạo phiên.
    - 3.1.1. Không cấp phiên nửa vời; báo lỗi an toàn để người dùng thử lại.
- **Hậu điều kiện:**
  - *Thành công:* Người dùng có phiên truy cập hợp lệ đúng vai trò; thời điểm đăng nhập được ghi nhận.
  - *Thất bại (Minimal Guarantee):* Không tạo phiên; không ghi mật khẩu rõ vào nhật ký hệ thống.
- **Quy tắc liên quan:** Mục 3 (`DAC_TA_NGHIEP_VU.md` — RBAC), `NFR-02` (chống brute-force, không lộ secret), Mục 6.2 (UTC).
- **Quan hệ UML:** `UC1.2 «include» → UC1.2.1`
- **Acceptance Criteria (Gherkin):**
  ```gherkin
  Scenario: Đăng nhập thành công và cấp đúng vai trò
    Given tài khoản "nv.kho@system.vn" đang ở trạng thái "Hoạt động" với vai trò "Nhân viên"
    When người dùng đăng nhập bằng đúng email và mật khẩu
    Then hệ thống cấp phiên làm việc với vai trò "Nhân viên"

  Scenario: Từ chối đăng nhập tài khoản đang bị khóa
    Given tài khoản "khach.khoa@example.com" đang ở trạng thái "Bị khóa"
    When người dùng gửi đúng email và mật khẩu để đăng nhập
    Then hệ thống từ chối truy cập và không cấp phiên làm việc
  ```
```

*(Với Use Case hỗ trợ `UCk.y.z`: giữ đủ các trường trên, **BẮT BUỘC** viết dòng sự kiện phụ cụ thể theo nghiệp vụ của `UCk.y.z`, chỉ cần 1 scenario Gherkin nếu gắn với bất biến `INV-xx` hoặc quy tắc bảo mật trọng yếu.)*

*(Với quan hệ `«extend»`: ghi rõ điểm mở rộng `EP` theo chuẩn GearGo, VD: `UC4.3.1 «extend» → UC4.3 tại EP4.3-VOUCHER khi khách hàng nhập mã khuyến mãi`.)*

---

## 5. Chiến lược Viết Cuốn Chiếu & Kiểm đếm Tự động (Cho Hệ thống 50–100+ UC)

1. **Viết cuốn chiếu theo đợt (Batch Writing):** Chia viết `DAC_TA_USE_CASES.md` theo từng đợt **2 phân hệ/lượt** (`PH1–PH2`, `PH3–PH4`, `PH5–PH6`, ...) để đảm bảo **100% Use Case có độ sâu đồng đều**, tuyệt đối không rút gọn hoặc viết qua loa ở các phân hệ cuối.
2. **Bắt buộc chạy Lệnh Kiểm đếm Tự động (Parity Check = 0 Drift):** Sau khi hoàn thành toàn bộ `DAC_TA_USE_CASES.md` và `puml/UC_PH*.puml`, chạy lệnh đối chiếu mã `UCk.y` / `UCk.y.z` giữa hai nguồn:
   - Tập mã `### UC...` trong `DAC_TA_USE_CASES.md` **PHẢI BẰNG ĐÚNG 100%** tập mã `UC...` trong `puml/UC_PH*.puml`.
   - Kiểm tra 0 dòng association dùng `-->` hoặc `<--` trong toàn bộ `puml/*.puml`.

---

## 6. Thích ứng cho Hệ thống Phi-Web (CLI / Desktop / Thuật toán / AI Pipeline)
- **Actor:** Mở rộng thành `Người dùng CLI`, `Trình lập lịch (Cron/Scheduler)`, `Hệ thống tệp / Cảm biến`, `Hệ thống gọi API ngoài`.
- **Dòng sự kiện chính:** Cặp `Đầu vào (flags/file/tín hiệu) ↔ Xử lý thuật toán & Bất biến INV-xx ↔ Đầu ra (file/stdout/Exit Code)`.
- **Gherkin:** Kiểm chứng trên cặp `Input Fixture → Output File / Exit Code`.

---

## 7. Anti-Patterns Cần TRÁNH
1. **Gộp Mega-UC:** Gộp nhiều hành vi độc lập (VD Đăng nhập + Đăng xuất, hoặc CRUD 3 thực thể) vào 1 UC làm vỡ ánh xạ 1-1 sang Sequence Diagram.
2. **Copy-paste dòng sự kiện phụ boilerplate cho UC hỗ trợ (`UCk.y.z`):** Viết câu rập khuôn chung chung cho mọi UC hỗ trợ.
3. **Lệch số lượng UC giữa `DAC_TA_USE_CASES.md` và `puml/UC_PH*.puml`:** Đặc tả có 80 UC nhưng sơ đồ chỉ vẽ 75 UC (hoặc ngược lại).
4. **Vẽ Use Case bằng Mermaid hoặc vẽ sai mũi tên UML:** Dùng `-->` cho association, hoặc vẽ ngược chiều `<<extend>>` (`UC_Goc ..> UC_MoRong` là SAI — chuẩn là `UC_MoRong ..> UC_Goc` hoặc `UC_Goc <.. UC_MoRong`).
5. **Viết Use Case như UI Script hoặc Pseudocode:** Nhắc nút màu xanh, HTTP 201, `orderRepo.save()`.

---

## 8. Checklist Tự Kiểm Định (Quality Gate — 10 Tiêu chí)

- [ ] **1.** Toàn bộ tài liệu nằm đúng trong `docs/diagrams/usecases/` (`DAC_TA_USE_CASES.md` + thư mục con `puml/UseCase_Overview.puml` & `puml/UC_PH1..PHn_*.puml`)?
- [ ] **2.** Danh sách `PH1..PHn` và mọi UC chính `UCk.y` khớp 100% với `docs/DAC_TA_NGHIEP_VU.md` và `docs/diagrams/bfd/BFD_Detail_*.mmd`?
- [ ] **3.** Mọi UC chính đều tách mịn đúng cấp Sea Level (EBP), không gộp mega-UC; mọi UC hỗ trợ (`UCk.y.z`) nằm trong `### Phụ lục: Các Use Case hỗ trợ Phân hệ k`?
- [ ] **4.** **Kiểm đếm tự động (Parity = 0):** 100% mã `UCk.y` & `UCk.y.z` trong `DAC_TA_USE_CASES.md` trùng khớp tuyệt đối với tổng số oval trên `puml/UC_PH*.puml`?
- [ ] **5.** 100% file `puml/*.puml` hợp lệ (`@startuml...@enduml`), **0 association dùng `-->`/`<--`** (chỉ dùng `--`), `<<include>>` & `<<extend>>` đúng chiều, kế thừa dùng `--|>`?
- [ ] **6.** 100% UC (cả chính lẫn hỗ trợ) đều có ngoại lệ phân cấp `x.y.` → `x.y.1.` đúng nghiệp vụ thật (0 boilerplate copy-paste) và Hậu điều kiện 2 vế (Thành công + Minimal Guarantee)?
- [ ] **7.** Quan hệ `«extend»` ghi rõ điểm mở rộng `EPk.y-<TEN>` và điều kiện kích hoạt?
- [ ] **8.** Có Bảng Ma trận Truy vết & Tổng kiểm đầu file, dẫn chiếu đúng mã `INV-xx` từ Pha 1?
- [ ] **9.** Acceptance Criteria viết chuẩn Gherkin Declarative, phủ luồng chính & ngoại lệ trọng yếu?
- [ ] **10.** Nội dung 100% trung lập công nghệ (Stack-Agnostic)?

---

## 9. Đầu ra Bắt buộc & Cổng duyệt (Gate)
- `docs/diagrams/usecases/DAC_TA_USE_CASES.md`
- `docs/diagrams/usecases/puml/UseCase_Overview.puml` & `docs/diagrams/usecases/puml/UC_PH1..PHn_*.puml`
- **Dừng lại chờ người dùng duyệt (`Accept`)**, sau đó đề xuất chuyển sang **`/ooad-sdlc erd-rdm-class`**.
