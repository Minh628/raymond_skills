# PHA 3b: SƠ ĐỒ TUẦN TỰ BCE 1-1 CHO 100% USE CASE CHÍNH (`sequence`)

> **Mục tiêu:** Dựa trên bộ hồ sơ đã khóa cứng từ **`/ooad-sdlc usecase`** và **`/ooad-sdlc erd-rdm-class`**, sinh **100% Sequence Diagram BCE (PlantUML `.puml`) tương ứng 1-1 với TOÀN BỘ Use Case CHÍNH (`UCk.y`)** trong `docs/diagrams/usecases/DAC_TA_USE_CASES.md`, lưu gọn trong **`docs/diagrams/sequences/`**.
> *(Ví dụ: `DAC_TA_USE_CASES.md` có 65 hay 80 Use Case chính → Bắt buộc vẽ đủ 65 hay 80 file Sequence `.puml` trong `docs/diagrams/sequences/PH1..PHn/`. Các Use Case hỗ trợ `UCk.y.z` KHÔNG cần tách file Sequence riêng mà được thể hiện trực tiếp bên trong Sequence của Use Case chính gọi nó.)*

---

## 0. Điều kiện đầu vào & Luật Phủ 100% (1-to-1 Main UC Parity)

1. Đọc bắt buộc:
   - `docs/diagrams/usecases/DAC_TA_USE_CASES.md` (lấy trọn danh sách **Use Case chính `UCk.y`**, dòng sự kiện chính/phụ, `«include»`/`«extend»`, `INV-xx`).
   - `docs/diagrams/class/CLASS_SPEC.md` & `docs/diagrams/class/ClassDiagram_*.puml` (lấy **chính xác tên lớp `control`/`entity`/`interface` và tên phương thức**).
   - `docs/diagrams/rdm/RDM.mmd` & `docs/diagrams/erd/STATE_MACHINES.md` (lấy **chính xác tên bảng, cột, khóa, trạng thái & Guard `409`**).
   Nếu chưa hoàn thành 2 pha trên, chạy `/ooad-sdlc usecase` và `/ooad-sdlc erd-rdm-class` trước.
2. **LUẬT PHỦ 100% USE CASE CHÍNH (Zero Skipping Rule):**
   - **1 Use Case chính (`UCk.y`) = 1 file Sequence Diagram (`.puml`) riêng biệt.** Cấm gộp nhiều UC chính vào 1 file hoặc chỉ vẽ vài UC "tiêu biểu" rồi bỏ qua phần còn lại.
   - **Use Case hỗ trợ (`UCk.y.z` — `«include»`/`«extend»`):** **KHÔNG cần tạo file Sequence riêng**; tích hợp trực tiếp các bước xử lý của `UCk.y.z` vào trong Sequence của UC chính gọi nó (dùng comment `' [UCk.y.z]` hoặc khung `ref over ... : UCk.y.z` / `opt` khi là `«extend»`).
3. **LUẬT KHỚP 1-1 VỚI `erd-rdm-class`:**
   - Mọi `entity` Service và phương thức trên mũi tên phải khớp tên với `CLASS_SPEC.md` / `ClassDiagram_*.puml`.
   - Mọi câu truy vấn/cập nhật vào `database` phải dùng đúng tên bảng & cột trên `RDM.mmd`.
   - Mọi bước chuyển trạng thái phải dùng đúng tên trạng thái & điều kiện chặn trên `STATE_MACHINES.md`.
4. **Pre-Flight Clarification Gate (`ask_question`):**
   - Trước khi vẽ hàng loạt file `.puml`, rà các luồng tương tác phức tạp (tác vụ đồng bộ vs bất đồng bộ/queue, webhook callback bên ngoài, gọi dịch vụ AI/Email/Thanh toán, chiến lược retry/timeout hoặc luồng không có UI) → nếu còn điểm chưa chốt ở pha trước, **gọi `ask_question`** làm rõ với người dùng rồi mới sinh trọn bộ `docs/diagrams/sequences/` *(trừ khi user nói `fast mode`)*.

---

## 1. Cấu trúc Thư mục Đầu ra Bắt buộc (`docs/diagrams/sequences/`)

```text
docs/diagrams/sequences/
├── SEQUENCE_INDEX.md                           # Bảng đối chiếu 100% UC chính ↔ File .puml + ghi chú UC hỗ trợ lồng ghép
├── PH1/
│   ├── seq_PH1_UC1.1_<TenNgan>.puml
│   ├── seq_PH1_UC1.2_<TenNgan>.puml
│   └── ...
├── PH2/
│   └── ...
└── PHn/
    └── ...
```

---

## 2. Quy chuẩn Vẽ Sequence Diagram BCE (PlantUML `.puml` — Stack-Agnostic)

> **Quy tắc Định dạng Bắt buộc:** **BẮT BUỘC dùng PlantUML (`.puml`, `@startuml ... @enduml`)** theo mô hình **BCE (Boundary – Control – Entity)**. **CẤM dùng Mermaid `.mmd`** cho Sequence Diagram.

### 2.1 Ánh xạ 5 Vai trò BCE Chuẩn OOAD
```text
actor → boundary (Giao diện UI / Client) → control (Controller / API Handler) → entity (Domain Services theo CLASS_SPEC) → database (CSDL theo RDM) [↔ boundary External Gateway]
```
- `actor`: Tác nhân khởi phát (Khách vãng lai, Khách hàng, Nhân viên, Quản trị viên, Hệ thống Lịch tự động).
- `boundary`: Điểm chạm biên — **Giao diện người dùng (`UI`)** và **Hệ thống ngoài (`Payment Gateway`, `Notification Service`)**. **CẤM `boundary` UI truy vấn trực tiếp `entity` hay `database`.**
- `control`: Bộ điều phối yêu cầu (`AuthController`, `OrderController`, ...) — xác thực phiên/RBAC, kiểm tra định dạng đầu vào, chống IDOR, ủy quyền cho `entity` Service.
- `entity`: Các lớp dịch vụ miền trong `CLASS_SPEC.md` (`OrderService`, `StockService`, `PricingService`, ...) — giữ bất biến `INV-xx` và tương tác `database`.
- `database`: Cơ sở dữ liệu (`Database`).

### 2.2 Quy chuẩn Trực quan & Luồng Xử lý (Bắt buộc cho MỌI File)
- **Header chuẩn:** Luôn có `autonumber`, `title`, `skinparam BoxPadding 10`, `skinparam maxMessageSize 220`, `<style> participant { Padding 8 } </style>`.
- **Comment truy vết đầu file:** Ghi rõ `' File: ...`, `' Tham chiếu: UCk.y (+ UCk.y.z nếu có) | INV-xx | Class: ...`.
- **Chia giai đoạn:** Dùng `== 1. ... ==`, `== 2. ... ==` với các UC nhiều bước.
- **Tô màu khối điều kiện (`alt` / `else` / `opt`):**
  - `alt #LightYellow` — fast-path / idempotent replay / cache hit.
  - `alt #LightPink` — nhánh lỗi, vi phạm quy tắc (`400`/`401`/`403`/`404`/`409`), xung đột OCC, rollback.
  - `else #LightGreen` — nhánh thành công / tiếp tục hoàn tất.
  - `else #White` — nhánh rẽ thông thường.
  - `opt` — bước tùy chọn (`«extend»` hoặc gửi thông báo hậu kỳ).
- **Cân bằng `activate` / `deactivate` 100%:** Mọi lệnh `activate X` bắt buộc có đúng 1 lệnh `deactivate X` đóng lại (kể cả trong nhánh rẽ `alt`/`else`).
- **Ranh giới DB Transaction & OCC/Lock:**
  - Mọi UC ghi dữ liệu đa bảng hoặc nhạy cảm tranh chấp phải thể hiện rõ `Mở Transaction` → truy vấn/cập nhật (kèm `note over` ghi điều kiện OCC `WHERE id = ? AND version = ?` hoặc `SELECT ... FOR UPDATE`) → `Commit Transaction` / `Rollback Transaction`.
  - **CẤM MỞ DB TRANSACTION KHI GỌI DỊCH VỤ NGOÀI:** Bắt buộc `Commit` / đóng Transaction **TRƯỚC** khi gọi `External Gateway` (Cổng thanh toán, Email).

---

## 3. Template PlantUML Sequence BCE Mẫu Chuẩn

```plantuml
@startuml seq_PH4_UC4_4_TaoDonHang
' File: docs/diagrams/sequences/PH4/seq_PH4_UC4.4_TaoDonHang.puml
' Tham chiếu: UC4.4 (include UC4.4.1) | INV-01, INV-03 | Class: OrderController, OrderService, StockService
autonumber
title Sequence Diagram — UC4.4: Tạo đơn hàng & Giữ tồn kho tạm thời
skinparam BoxPadding 10
skinparam maxMessageSize 220
<style>
participant {
  Padding 8
}
</style>

actor "Khách hàng" as User
boundary "Giao diện Thanh toán\n(Checkout UI)" as FE
control "OrderController" as OC
entity "OrderService" as OS
entity "StockService" as SS
database "Cơ sở dữ liệu" as DB

User -> FE : Xác nhận đặt đơn hàng
activate User
activate FE

FE -> OC : createOrder(Auth Token, Idempotency-Key, payload)
activate OC
OC -> OC : Xác thực phiên (role = CUSTOMER) & validate đầu vào
OC -> OS : createOrder(userId, payload, idempotencyKey)
activate OS

OS -> DB : SELECT * FROM orders WHERE customer_id = ? AND idempotency_key = ?
activate DB
DB --> OS : existingOrder | null
deactivate DB

alt #LightYellow Đã tồn tại đơn cùng idempotency_key
    OS --> OC : existingOrder (replayed = true)
    OC --> FE : 200 OK (Idempotent-Replayed)
    FE --> User : Chuyển đến trang đơn hàng đã tạo
else #White Tạo đơn mới
    ' [UC4.4.1] Tính giá, phí ship & chụp snapshot bất biến
    OS -> DB : Mở Transaction
    activate DB
    OS -> SS : reserveStock(tx, items)
    activate SS
    note over SS, DB
      OCC bảo vệ INV-01:
      UPDATE books SET reserved_stock = reserved_stock + qty, version = version + 1
      WHERE id = ? AND version = ? AND (physical_stock - reserved_stock) >= qty
    end note
    SS -> DB : UPDATE books (giữ tồn kho nguyên tử)
    alt #LightPink Hết tồn khả dụng hoặc xung đột version (updated = 0)
        DB --> SS : updated = 0
        SS --> OS : OutOfStockError
        deactivate SS
        OS -> DB : Rollback Transaction
        deactivate DB
        OS --> OC : 409 Conflict (OUT_OF_STOCK)
        OC --> FE : 409 Conflict
        FE --> User : Thông báo sản phẩm không đủ tồn kho
    else #LightGreen Giữ tồn thành công
        DB --> SS : updated = 1
        SS --> OS : OK
        deactivate SS
        OS -> DB : INSERT orders + order_items (snapshot) + order_status_history
        OS -> DB : Commit Transaction
        deactivate DB
        OS --> OC : createdOrder
        OC --> FE : 201 Created { orderCode, totalPayable, holdExpiresAt }
        FE --> User : Hiển thị đơn hàng thành công / chuyển bước thanh toán
    end
end

deactivate OS
deactivate OC
deactivate FE
deactivate User
@enduml
```

---

## 4. Chiến lược Viết Cuốn Chiếu & Tự Kiểm Định (Cho 50–100+ Sequence)

1. **Sinh cuốn chiếu từng phân hệ (`PH1` → `PH2` → ... → `PHn`):** Mỗi lượt sinh trọn 1 phân hệ rồi kiểm tra ngay cú pháp trước khi sang phân hệ kế tiếp để giữ chất lượng đồng đều 100%, không cắt xén ở các phân hệ cuối.
2. **Duy trì `docs/diagrams/sequences/SEQUENCE_INDEX.md`:** Liệt kê đủ bảng `PHk | Mã UC chính | Tên UC | UC hỗ trợ lồng ghép | File Sequence .puml | Lớp & Bảng chính`, kèm dòng Tổng kiểm `Tổng số file .puml = Tổng số UC chính trong DAC_TA_USE_CASES.md`.
3. **Chạy Script Kiểm tra Tự động (Bắt buộc):**
   - Số lượng file `seq_*.puml` == đúng số lượng UC chính trong `DAC_TA_USE_CASES.md` (0 UC bị sót).
   - 100% file có `@startuml` và `@enduml`.
   - 100% file có số lệnh `activate` == số lệnh `deactivate` (cân bằng tuyệt đối).

---

## 5. Anti-Patterns Cần TRÁNH
1. **Bỏ sót UC chính:** Đặc tả có 80 UC chính nhưng chỉ vẽ 8–10 Sequence "đại diện".
2. **Tách file thừa cho UC hỗ trợ (`UCk.y.z`):** Gây phình file không cần thiết thay vì lồng trực tiếp trong UC chính.
3. **Lệch tên Lớp/Bảng so với `erd-rdm-class`:** Dùng tên Service/Table tự chế không tồn tại trong `CLASS_SPEC.md` và `RDM.mmd`.
4. **Phá vỡ BCE:** Vẽ `FE` gọi thẳng `DB` hoặc bỏ qua `control`.
5. **Giữ DB Transaction mở khi gọi dịch vụ ngoài** hoặc **lệch cặp `activate`/`deactivate`** gây lỗi render PlantUML.

---

## 6. Checklist Tự Kiểm Định (Quality Gate — 8 Tiêu chí)

- [ ] **1.** Toàn bộ file nằm trong `docs/diagrams/sequences/PH1..PHn/` kèm `SEQUENCE_INDEX.md`?
- [ ] **2.** **Độ phủ 100% UC chính (1-to-1):** Số lượng file `seq_PHk_UCk.y_*.puml` bằng **chính xác** tổng số UC chính trong `docs/diagrams/usecases/DAC_TA_USE_CASES.md` (0 UC bị bỏ sót)?
- [ ] **3.** Toàn bộ UC hỗ trợ (`UCk.y.z`) đã được lồng ghép/dẫn chiếu hợp lý bên trong Sequence của UC chính gọi nó (không tạo file lẻ thừa) và ghi chú trong `SEQUENCE_INDEX.md`?
- [ ] **4.** 100% tên `control`/`entity`/method khớp `docs/diagrams/class/CLASS_SPEC.md`, 100% tên bảng/cột khớp `docs/diagrams/rdm/RDM.mmd`, trạng thái khớp `docs/diagrams/erd/STATE_MACHINES.md`?
- [ ] **5.** 100% file viết bằng **PlantUML `.puml`** hợp lệ (`@startuml...@enduml`), đủ header `autonumber`/`title`/`BoxPadding`/`maxMessageSize`, đúng icon BCE và tô màu `alt`/`else`/`opt`?
- [ ] **6.** Kiểm tra tự động đạt **100% file cân bằng `activate == deactivate`**?
- [ ] **7.** Mọi UC ghi dữ liệu/tranh chấp đều thể hiện tường minh Transaction + OCC/Lock và **KHÔNG giữ DB Transaction mở khi gọi External Gateway**?
- [ ] **8.** Phủ đủ nhánh ngoại lệ chính (validation `400`, auth/RBAC/IDOR `401`/`403`, conflict/state `409`, lỗi ngoài `502`) theo đúng Dòng sự kiện phụ của `DAC_TA_USE_CASES.md`?

---

## 7. Đầu ra Bắt buộc & Cổng duyệt (Gate)
- `docs/diagrams/sequences/SEQUENCE_INDEX.md`
- `docs/diagrams/sequences/PH1..PHn/seq_PHk_UCk.y_<TenNgan>.puml` *(đủ 100% UC chính)*
- **Dừng lại chờ người dùng duyệt (`Accept`)**, sau đó đề xuất chuyển sang **`/ooad-sdlc ui`**.
