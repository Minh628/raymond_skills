# TEMPLATES — PHA 2b: USE CASE (`usecase-template`)

> **Chỉ nạp sau khi đã khóa Decision Lock ở `references/usecase.md`.** Trích nguyên văn 100% mẫu PlantUML & đặc tả 10 trường.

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
