# PHA 3b: SƠ ĐỒ TUẦN TỰ BCE 1-1 CHO 100% USE CASE CHÍNH (`sequence`)

> Sinh **100% Sequence Diagram BCE (PlantUML `.puml`) tương ứng 1-1 mọi Use Case CHÍNH (`UCk.y`)** lưu tại **`docs/diagrams/sequences/PH1..PHn/`** + **`SEQUENCE_INDEX.md`**.

## 0. Đầu Vào & Luật Phủ 100% (Zero Skipping)
1. Đọc `docs/diagrams/usecases/DAC_TA_USE_CASES.md`, `docs/diagrams/class/CLASS_SPEC.md` + `docs/diagrams/class/ClassDiagram_*.puml`, `docs/diagrams/rdm/RDM.mmd`, `docs/diagrams/erd/STATE_MACHINES.md`.
2. **1 UC chính (`UCk.y`) = 1 file `docs/diagrams/sequences/PHk/seq_PHk_UCk.y_<TenNgan>.puml`.** Cấm gộp UC hay chỉ vẽ vài UC đại diện.
3. **UC hỗ trợ (`UCk.y.z`):** KHÔNG tách file riêng — lồng thẳng trong UC chính gọi nó qua `' [UCk.y.z]` hoặc `ref`/`opt`.
4. **Khớp 1-1 `erd-rdm-class`:** Đúng 100% tên `control`/`entity`/method (`CLASS_SPEC.md`), bảng/cột (`RDM.mmd`), trạng thái & Guard `409` (`STATE_MACHINES.md`).
5. **Pre-Flight (`deep-clarify` `targeted`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`targeted`** tập trung làm rõ: các luồng bất đồng bộ/queue, webhook callback ngoài, retry/timeout hoặc luồng không có UI còn mở. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

## 1. Quy Chuẩn PlantUML Sequence BCE (Cấm Mermaid)
- **5 vai trò BCE:** `actor` → `boundary` (UI / External Gateway — **CẤM UI gọi thẳng `entity`/`database`**) → `control` (auth/RBAC/IDOR/validate) → `entity` (Domain Services) → `database`.
- **Header chuẩn mọi file:** `@startuml`, comment `' File: ...` & `' Tham chiếu: UCk.y | INV-xx | Class: ...`, `autonumber`, `title`, `skinparam BoxPadding 10`, `skinparam maxMessageSize 220`, `<style> participant { Padding 8 } </style>`.
- **Màu khối điều kiện:** `alt #LightYellow` (idempotent/cache fast-path) | `alt #LightPink` (lỗi `400/401/403/404/409`, OCC conflict, rollback) | `else #LightGreen` (thành công) | `else #White` (nhánh thường) | `opt` (`«extend»`/thông báo). Dùng `== 1. ... ==` chia giai đoạn cho UC dài.
- **Cân bằng `activate`/`deactivate` theo từng nhánh thực thi** *(kiểm bằng `plantuml -checkonly` hoặc parser nhánh `alt/else`, không đếm tổng chuỗi thô gây báo lỗi giả)*.
- **Transaction & OCC/Lock:** UC ghi đa bảng/tranh chấp phải vẽ rõ `Mở Transaction` → `note over` (OCC `WHERE id=? AND version=?` hoặc `FOR UPDATE`) → `Commit`/`Rollback`. **CẤM giữ DB Transaction mở khi gọi External Gateway** (phải `Commit` trước).

## 2. Template PlantUML Sequence BCE Mẫu Chuẩn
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

## 3. Sinh Cuốn Chiếu & Kiểm Định Tự Động (Quality Gate)
1. **Sinh cuốn chiếu từng phân hệ (`PH1 → PHn`)** để giữ chất lượng đồng đều 100%.
2. **`docs/diagrams/sequences/SEQUENCE_INDEX.md`:** Bảng `PHk | UC chính | Tên | UC hỗ trợ lồng | File .puml | Lớp & Bảng chính` + dòng tổng kiểm `Số file .puml == Tổng UC chính`.
3. **Script kiểm tự động bắt buộc:**
   - [ ] Tổng file `seq_*.puml` == đúng số UC chính trong `docs/diagrams/usecases/DAC_TA_USE_CASES.md` (0 UC sót, 0 file lẻ cho `UCk.y.z`).
   - [ ] 100% file có `@startuml`/`@enduml`, đủ header BCE, **100% cân bằng `activate`/`deactivate` theo từng nhánh thực thi** *(kiểm bằng `plantuml -checkonly` hoặc parser nhánh `alt/else`, không đếm tổng chuỗi thô gây báo lỗi giả)*.
   - [ ] 100% khớp `CLASS_SPEC.md`/`RDM.mmd`/`STATE_MACHINES.md`; đủ nhánh lỗi (`400/401/403/404/409/502`); 0 DB tx mở khi gọi ngoài.
- **DỪNG chờ `Accept`** → chuyển sang `/ooad-sdlc ui`.
