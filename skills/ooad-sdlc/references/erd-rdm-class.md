# PHA 3a: ERD, RDM 3NF, STATE MACHINE & CLASS DIAGRAM (`erd-rdm-class`)

> Biến Thực thể, `INV-xx`, Vòng đời & 100% UC thành **3 thư mục tách biệt nhưng KHỚP 3 CHIỀU 100% (`ERD ↔ RDM ↔ Class`)**: `docs/diagrams/{erd,rdm,class}/` (100% Stack-Agnostic).

## 0. Đầu Vào, 3-Way Parity & Pre-Flight Gate
1. Đọc `docs/DAC_TA_NGHIEP_VU.md` (Mục 5–8) và `docs/diagrams/usecases/DAC_TA_USE_CASES.md`.
2. **Luật Khớp 3 Chiều:** 100% thực thể & dữ liệu đọc/ghi của mọi UC phải hiện diện nhất quán tên/thuộc tính/bản số ở `docs/diagrams/erd/ERD.mmd` (logic) ↔ `docs/diagrams/rdm/RDM.mmd` (3NF tách hết N-N) ↔ `docs/diagrams/class/ClassDiagram_*.puml` & `CLASS_SPEC.md` (`<<entity>>` + đủ `<<service>>`/method phục vụ 100% UC để Pha 3b gọi lại chính xác).
3. **Pre-Flight (`deep-clarify` `targeted`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`targeted`** tập trung làm rõ: chiến lược khóa chính (`BIGINT`/`UUIDv7`), xóa mềm vs `status`, mức `audit_logs`, multi-tenant, lưu Snapshot (cột vs JSONB), đặc thù NoSQL/Vector/Time-series. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

## 1. Khối `docs/diagrams/erd/`
- **`ERD.mmd`** *(Mermaid `erDiagram` mức Logic)*: Crow's Foot (`||--o{`, `}o--|{`), giữ N-N ở mức khái niệm. **CẤM dấu phẩy/khoảng trắng trong cột kiểu** (viết `decimal total_payable "DECIMAL(18,2)"`, KHÔNG viết `decimal(18,2)`):
```mermaid
%% File: docs/diagrams/erd/ERD.mmd
%% ERD Mức Logic (Crow's Foot) — Thực thể nghiệp vụ & bản số quan hệ
erDiagram
    USER {
        bigint id PK
        varchar email UK
        varchar full_name
        varchar role
        varchar status
    }
    ORDER {
        bigint id PK
        varchar order_code UK
        varchar status
        decimal total_payable
        timestamptz hold_expires_at
    }
    PRODUCT {
        bigint id PK
        varchar sku UK
        varchar name
        decimal unit_price
    }
    USER ||--o{ ORDER : "đặt"
    ORDER }o--|{ PRODUCT : "gồm (N-N mức logic)"
```
- **`GIAI_THICH_ENTITIES.md`** (đủ 4 phần):
  1. Bảng tổng hợp theo `PH1..PHn` ánh xạ `ERD ↔ RDM ↔ Class`.
  2. Data Dictionary từng bảng (`Cột | Kiểu | Ràng buộc | Nghiệp vụ`) + **Index:** Composite ESR (cột `=` trước → `ORDER BY`/range sau), Index mọi FK, **Soft-Delete Unique Trap** (Partial Unique Index `WHERE deleted_at IS NULL`), Partial Index tập nóng, Unique `idempotency_key`. *(NoSQL: thêm Collection Schema + Access Pattern Matrix).*
  3. **FK Dependency Tiers (Cấp 0 → Cấp N)** làm thứ tự Migration & Seed.
  4. **Lưu ý dễ nhầm:** FK `NOT NULL`, 1-1 vs 1-N, cột Snapshot bất biến, Soft-Delete Unique.
- **`StateMachines.mmd`** *(thuần Mermaid `stateDiagram-v2`)* & **`STATE_MACHINES.md`**: Guard Matrix (`Current | Event | Role | Guard | Next | Side Effects`), danh sách **Chuyển trạng thái CẤM (`409 Conflict`)**, phân biệt trạng thái lưu DB vs nhãn tính động.

## 2. Khối `docs/diagrams/rdm/`
- **Quy chuẩn bất biến:** Chuẩn hóa 3NF (chỉ phi chuẩn hóa có chủ đích cho **Snapshot bất biến** `unit_price_snapshot`/`address_snapshot` và cột tổng hợp cập nhật cùng tx); tiền tệ `DECIMAL(18,2)`/`BIGINT` (**CẤM `FLOAT/DOUBLE`**); thời gian 100% **UTC** (`TIMESTAMPTZ`); enum `VARCHAR(32)` + `CHECK`; cột `version INT NOT NULL DEFAULT 1` (OCC) trên bảng tranh chấp (Đơn, Kho, Nhập, Voucher).
- **Đầu ra:** `RDM.mmd` (Mermaid `erDiagram` 3NF tách 100% N-N, rõ `PK`/`FK`/`UK`, 0 dấu phẩy trong kiểu) + tùy chọn `RDM.dbml`.

## 3. Khối `docs/diagrams/class/` (PlantUML `.puml` Bắt Buộc)
- **`ClassDiagram_PH1_4.puml`, `ClassDiagram_PH5_8.puml`...** (8–18 lớp/file, gom `package "PHk: ..."`): bắt buộc `@startuml...@enduml`, `skinparam classAttributeIconSize 0`, `skinparam shadowing false`; đúng quan hệ `*--`, `o--`, `-->`, `<|--`, `<|..`, `..>`:
```plantuml
@startuml ClassDiagram_PH4_Sample
skinparam classAttributeIconSize 0
skinparam shadowing false
package "PH4: Đặt đơn" {
  class Order <<entity>> { +id: bigint \n +status: varchar \n +version: int \n +canTransitionTo(next): bool }
  class OrderItem <<entity>> { +unitPriceSnapshot: decimal \n +qty: int }
  class OrderService <<service>> { +createOrder(userId, payload, idempotencyKey): Order }
  Order "1" *-- "1..*" OrderItem : gồm
  OrderService --> Order : điều phối
}
@enduml
```
- Chống Anemic Model & God Class: `<<entity>>` giữ method bảo vệ bất biến (`canTransitionTo()`, `reserveStock()`); `<<service>>` phủ 100% method cho mọi UC chính.
- **`CLASS_SPEC.md`:** Bảng `Tên lớp | PHk | Stereotype | Bảng RDM | Thuộc tính/Phụ thuộc | Phương thức lõi | Use Case phục vụ`.

## 4. Quality Gate & Cổng Duyệt
- [ ] Đủ 3 thư mục `erd/`, `rdm/`, `class/`; **khớp 3 chiều 100%** tên thực thể/bảng/lớp/method & phủ 100% UC.
- [ ] `ERD.mmd` & `RDM.mmd` hợp lệ (0 dấu phẩy trong kiểu), 100% tiền `DECIMAL`/`BIGINT`, 100% giờ `UTC`, có `version` OCC + Snapshot + Soft-Delete Unique Trap.
- [ ] `StateMachines.mmd` thuần `stateDiagram-v2` + `STATE_MACHINES.md` có Guard Matrix & danh sách cấm `409`.
- [ ] `ClassDiagram_*.puml` dùng PlantUML hợp lệ, `CLASS_SPEC.md` đủ ánh xạ RDM & UC; 100% Stack-Agnostic.
- **DỪNG chờ `Accept`** → chuyển sang `/ooad-sdlc sequence`.
