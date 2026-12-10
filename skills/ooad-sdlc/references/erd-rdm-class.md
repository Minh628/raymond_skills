# PHA 3a: THIẾT KẾ DỮ LIỆU & CẤU TRÚC LỚP — ERD, RDM, STATE MACHINE & CLASS DIAGRAM (`erd-rdm-class`)

> **Mục tiêu:** Chuyển hóa toàn bộ Thực thể, Bất biến (`INV-xx`), Vòng đời trạng thái từ `docs/DAC_TA_NGHIEP_VU.md` và **100% Use Case** từ `docs/diagrams/usecases/DAC_TA_USE_CASES.md` thành **3 thư mục riêng biệt nhưng KHỚP NHAU 100% (3-Way Parity)** trước khi vẽ Sequence Diagram:
> 1. **`docs/diagrams/erd/`** — ERD mức logic (`ERD.mmd`), Từ điển Dữ liệu & Chiến lược Index (`GIAI_THICH_ENTITIES.md`), State Machine (`StateMachines.mmd` & `STATE_MACHINES.md`).
> 2. **`docs/diagrams/rdm/`** — RDM mức vật lý 3NF (`RDM.mmd` + tùy chọn `RDM.dbml`).
> 3. **`docs/diagrams/class/`** — Sơ đồ Lớp PlantUML (`ClassDiagram_*.puml`) & Đặc tả Lớp (`CLASS_SPEC.md`).

---

## 0. Điều kiện đầu vào & Luật Khớp 3 Chiều (3-Way Parity Rule)

1. Đọc kỹ `docs/DAC_TA_NGHIEP_VU.md` (Mục 5 Thực thể, Mục 6 Bất biến & Công thức, Mục 7 Trạng thái, Mục 8 Ngoại lệ) và `docs/diagrams/usecases/DAC_TA_USE_CASES.md`. Nếu chưa chốt Use Case, chạy `/ooad-sdlc usecase` trước.
2. **LUẬT KHỚP 3 CHIỀU TUYỆT ĐỐI (`ERD ↔ RDM ↔ Class` + bám `Domain & Use Case`):**
   - **Bám Domain & Use Case:** 100% thực thể nghiệp vụ trong `DAC_TA_NGHIEP_VU.md` và mọi dữ liệu đọc/ghi của **100% UC** trong `DAC_TA_USE_CASES.md` phải được lưu trữ đầy đủ trên `ERD.mmd` và `RDM.mmd`.
   - **ERD ↔ RDM:** Mọi thực thể trên `ERD.mmd` chuyển hóa 1-1 sang bảng vật lý 3NF trên `RDM.mmd`; mọi quan hệ N-N trên `ERD.mmd` đều được tách tường minh thành bảng trung gian trên `RDM.mmd`; 100% bảng/cột/index trên `RDM.mmd` được giải thích đầy đủ trong `docs/diagrams/erd/GIAI_THICH_ENTITIES.md`.
   - **RDM ↔ Class:** Mọi thực thể lõi trên `ERD.mmd`/`RDM.mmd` đều có lớp `<<entity>>` tương ứng trên `ClassDiagram_*.puml` (khớp tên thuộc tính, kiểu dữ liệu, bản số quan hệ) + đủ lớp `<<control>>` / `<<service>>` / `interface` phục vụ **100% Use Case** để bước `/ooad-sdlc sequence` dùng lại **chính xác tên lớp & phương thức**.
3. **100% Trung lập Công nghệ (Stack-Agnostic):** Chuẩn SQL/UML độc lập ngôn ngữ lập trình và framework cụ thể.
4. **Pre-Flight Clarification Gate (`ask_question` + Decision Lock):**
   - Trước khi sinh trọn bộ 3 thư mục `erd/`, `rdm/`, `class/`, **BẮT BUỘC gọi `ask_question`** làm rõ các quyết định mô hình dữ liệu còn mở (không tự giả định):
     - Chiến lược khóa chính (`BIGINT/UUID/ULID`), xóa mềm (`soft delete` vs `status`), lịch sử kiểm toán (`audit_logs` mức nào), đa chi nhánh/multi-tenant hay đơn tổ chức.
     - Chính sách lưu **Snapshot** (bảng riêng hay JSONB), yêu cầu lưu lịch sử trạng thái và mức độ tách bảng 3NF vs phi chuẩn hóa có chủ đích cho báo cáo.
     - Nếu có đối tượng đặc thù (lịch định kỳ, ma trận quyền động, vector/embedding AI, dữ liệu chuỗi thời gian) → dùng `search_web` kiểm tra pattern mô hình dữ liệu chuẩn hiện hành trước khi đề xuất.
   - Chốt **Decision Lock** ngắn gọn với người dùng rồi mới xuất 3 thư mục `erd/`, `rdm/`, `class/` *(trừ khi user nói `fast mode`)*.

---

## 1. Khối 1 — Thư mục `docs/diagrams/erd/` (ERD Logic, Data Dictionary & State Machine)

### 1.1 `docs/diagrams/erd/ERD.mmd` (Mermaid `erDiagram` — Mức Logic / Khái niệm)
- Thể hiện thực thể nghiệp vụ, thuộc tính cốt lõi (`PK`/`UK`) và bản số Crow's Foot (`||--o{`, `}o--|{`, được giữ N-N ở mức khái niệm).
- **Quy tắc Mermaid `erDiagram` an toàn:** Không vẽ hộp `flowchart` thủ công; **CẤM** đặt dấu phẩy hoặc khoảng trắng trong cột kiểu dữ liệu (VD: viết `decimal total_payable "DECIMAL(18,2)"`, KHÔNG viết `decimal(18,2) total_payable`).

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

### 1.2 `docs/diagrams/erd/GIAI_THICH_ENTITIES.md` (Data Dictionary + Index + FK Tiers)
Bắt buộc đủ **4 phần**:
1. **Bảng Tổng hợp tất cả Bảng dữ liệu** gắn theo từng phân hệ `PH1..PHn` (kèm ánh xạ sang thực thể trên `ERD.mmd`, bảng trên `RDM.mmd` và lớp `<<entity>>` trên `ClassDiagram`).
2. **Mô tả chi tiết từng bảng:** `Tên cột | Kiểu dữ liệu | Ràng buộc (PK/FK/UQ/NOT NULL/Default/Check) | Diễn giải nghiệp vụ` + **Chiến lược Index**:
   - **Composite Index theo quy tắc ESR (Leftmost Prefix):** Cột lọc bằng (`=`) trước → cột sắp xếp (`ORDER BY`) / lọc khoảng (`created_at`) sau.
   - **Index trên mọi Foreign Key** hay dùng để JOIN/lọc.
   - **Bẫy Soft-Delete Unique Trap (Bắt buộc):** Dùng Partial/Filtered Unique Index `WHERE deleted_at IS NULL` (PostgreSQL/SQLite/SQL Server) hoặc cột sinh ảo (MySQL 8+) thay vì `UNIQUE(email)` thô.
   - **Partial Index tập nóng** (VD `ON orders (hold_expires_at) WHERE status = 'PENDING_PAYMENT'`) và **Unique chống trùng (`idempotency_key`)**.
3. **Bảng Phân tầng Phụ thuộc FK (Cấp 0 → Cấp N):** Thứ tự chuẩn cho Migration & Seed Data ở Pha 4–5.
4. **Mục "Lưu ý ERD/RDM dễ nhầm":** Chỉ rõ FK `NOT NULL`, quan hệ 1-1 vs 1-N, cột Snapshot cấm sửa sau khi chốt, và xử lý Soft-Delete Unique Trap.

### 1.3 `docs/diagrams/erd/StateMachines.mmd` & `docs/diagrams/erd/STATE_MACHINES.md`
- **`StateMachines.mmd`:** Thuần cú pháp Mermaid `stateDiagram-v2` (để render trực tiếp không lỗi) cho mọi thực thể có vòng đời phức tạp (Đơn hàng, Phiếu nhập, Đổi/Trả, Giao dịch thanh toán...), ghi rõ `[*]`, Sự kiện, `[Guard]`, `/ Side Effect`.
- **`STATE_MACHINES.md`:**
  1. **Ma trận Canh gác (Guard Matrix):** `Trạng thái hiện tại | Sự kiện | Vai trò | Guard | Trạng thái mới | Side Effects`.
  2. **Danh sách Chuyển trạng thái CẤM (Forbidden Transitions):** Liệt kê tường minh `(From → To)` bất hợp pháp — Backend **BẮT BUỘC từ chối `409 Conflict`**.
  3. **Phân biệt Trạng thái lưu DB vs Nhãn tính toán động** (tránh stale state).

---

## 2. Khối 2 — Thư mục `docs/diagrams/rdm/` (RDM Vật lý 3NF)

### 2.1 Quy chuẩn Kiểu dữ liệu Bất biến (Chống lỗi Production Kinh điển)
- **Chuẩn hóa 3NF** cho toàn bộ bảng lõi; chỉ **Phi chuẩn hóa có chủ đích** cho: (1) **Cột Snapshot bất biến** trên chứng từ (`unit_price_snapshot`, `shipping_address_snapshot`, `policy_snapshot`), (2) **Cột tổng hợp đọc nhiều** cập nhật trong cùng transaction.
- **Tiền tệ (Money):** **CẤM tuyệt đối `FLOAT` / `DOUBLE`**. Dùng `DECIMAL(18,2)` / `DECIMAL(19,4)` (hoặc `BIGINT` minor units) + `CHAR(3)` nếu đa tiền tệ.
- **Thời gian (UTC First):** 100% lưu **UTC** (`TIMESTAMPTZ` / `DATETIME` UTC); quy đổi múi giờ địa phương chỉ ở tầng hiển thị.
- **Khóa chính (PK):** Thống nhất 1 chiến lược toàn dự án (`BIGINT` tự tăng / Snowflake hoặc `UUIDv7`, tránh `UUIDv4` trên bảng ghi cao).
- **Trạng thái / Enum:** `VARCHAR(32)` có nghĩa + `CHECK` / bảng tra cứu.
- **Optimistic Locking:** Cột `version INT NOT NULL DEFAULT 1` trên bảng nhạy cảm tranh chấp đồng thời (Đơn hàng, Kho/Tài nguyên, Phiếu nhập, Voucher).

### 2.2 Đầu ra trong `docs/diagrams/rdm/`
- **`docs/diagrams/rdm/RDM.mmd`** *(Bắt buộc — Mermaid `erDiagram`)*: Tách 100% N-N thành bảng trung gian, tường minh `PK`/`FK`/`UK`, chi tiết kiểu & ràng buộc đặt trong chuỗi mô tả `"..."` (0 dấu phẩy trong cột kiểu).
- **`docs/diagrams/rdm/RDM.dbml`** *(Tùy chọn)*: Đồng bộ 1-1 với `RDM.mmd` để render trực quan bằng `dbdiagram.io` / `dbml-erd-visualizer`.

---

## 3. Khối 3 — Thư mục `docs/diagrams/class/` (Sơ đồ Lớp PlantUML & `CLASS_SPEC.md`)

> **Chuẩn UML (PlantUML `.puml`):** **BẮT BUỘC dùng PlantUML `.puml` (`@startuml...@enduml`)**, không dùng Mermaid `.mmd`.

### 3.1 Quy tắc Thiết kế Class Diagram Sạch & Khớp 1-1 với RDM + Use Case
- **Tách gọn theo nhóm phân hệ:** `docs/diagrams/class/ClassDiagram_PH1_4.puml`, `ClassDiagram_PH5_8.puml`... (mỗi hình 8–18 lớp, gom theo `package "PHk: ..."`).
- **Ký hiệu UML chuẩn:** Luôn có `skinparam classAttributeIconSize 0` (hiện `+`, `-`, `#`, `~`), `skinparam shadowing false`. Dùng đúng:
  - Composition (`*--`), Aggregation (`o--`), Association (`-->`), Inheritance (`<|--`), Realization (`<|..`), Dependency (`..>`).
- **Tránh Anemic Model & God Class:** Lớp `<<entity>>` giữ các phương thức bảo vệ bất biến của chính nó (`confirmPayment()`, `canTransitionTo()`, `reserveStock()`); lớp `<<service>>` điều phối theo phân hệ và **phủ đủ 100% phương thức cho mọi Use Case chính** (để bước `/ooad-sdlc sequence` gọi lại chính xác).
- **Đối chiếu 3 chiều trong `docs/diagrams/class/CLASS_SPEC.md`:**
  ```markdown
  | Tên lớp | Phân hệ | Stereotype | Ánh xạ Bảng RDM | Thuộc tính / Phụ thuộc chính | Phương thức nghiệp vụ cốt lõi | Use Case phục vụ |
  | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
  | `Order` | `PH4` | `<<entity>>` | `orders` | `orderCode`, `status`, `totalPayable`, `version` | `confirmPayment()`, `cancel()`, `canTransitionTo()` | `UC4.4`, `UC5.1`, `UC6.1` |
  | `OrderService` | `PH4` | `<<service>>` | *(OrderRepo, StockService, VoucherService)* | `createOrder()`, `expireUnpaidOrders()` | `UC4.4`, `UC4.5` |
  ```

---

## 4. Thích ứng NoSQL / Polyglot Persistence
- Khi dự án dùng NoSQL (MongoDB, Redis, Vector DB): bổ sung **Collection Schema + Access Pattern Matrix** (Embedding vs Referencing, TTL/Vector Index) vào `docs/diagrams/erd/GIAI_THICH_ENTITIES.md`, vẫn giữ tuyệt đối quy tắc tiền tệ (`Decimal128`/integer, cấm `double`).

---

## 5. Anti-Patterns Cần TRÁNH
1. **Lệch tên giữa ERD, RDM và Class:** ERD gọi `Book`, RDM gọi `products`, Class gọi `ItemModel` → gãy truy vết sang Sequence & Code.
2. **Dùng `FLOAT`/`DOUBLE` cho tiền hoặc lưu giờ địa phương trong DB.**
3. **Dính bẫy Soft-Delete Unique Trap** (`UNIQUE(email)` không lọc `deleted_at IS NULL`).
4. **Thiếu cột Snapshot trên chứng từ** (`unit_price_snapshot`, `address_snapshot`, `policy_snapshot`).
5. **Bỏ sót phương thức trên `ClassDiagram` / `CLASS_SPEC.md`:** Sang bước `/ooad-sdlc sequence` lại phải tự bịa tên Service/Method không có trong Class Diagram.
6. **Gộp chung file ERD/RDM/Class vào một chỗ** thay vì chia đúng 3 thư mục `erd/`, `rdm/`, `class/`.

---

## 6. Checklist Tự Kiểm Định (Quality Gate — 10 Tiêu chí)

- [ ] **1.** Đủ 3 thư mục tách biệt đúng chuẩn: `docs/diagrams/erd/`, `docs/diagrams/rdm/`, `docs/diagrams/class/`?
- [ ] **2.** **Khớp 3 chiều (`ERD ↔ RDM ↔ Class`):** 100% thực thể trong `DAC_TA_NGHIEP_VU.md` & dữ liệu của 100% UC trong `DAC_TA_USE_CASES.md` đều xuất hiện nhất quán ở cả 3 thư mục?
- [ ] **3.** `ERD.mmd` (logic) và `RDM.mmd` (vật lý 3NF tách hết N-N) dùng Mermaid `erDiagram` hợp lệ, 0 dấu phẩy trong cột kiểu?
- [ ] **4.** 100% cột tiền tệ dùng `DECIMAL`/`BIGINT` (0 `FLOAT`/`DOUBLE`) và 100% cột thời gian quy ước **UTC**?
- [ ] **5.** `GIAI_THICH_ENTITIES.md` đủ 4 phần: Bảng tổng hợp theo `PHk`, Data Dictionary + Index ESR/Partial/Soft-Delete Unique Trap, FK Tiers Cấp 0→N, Lưu ý dễ nhầm?
- [ ] **6.** Có `StateMachines.mmd` (`stateDiagram-v2` thuần) và `STATE_MACHINES.md` (Guard Matrix, Chuyển trạng thái CẤM `409`, Trạng thái DB vs Nhãn động)?
- [ ] **7.** Toàn bộ bảng nhạy cảm tranh chấp có `version` (OCC) và chứng từ lịch sử có cột Snapshot bất biến?
- [ ] **8.** `ClassDiagram_*.puml` dùng PlantUML `.puml` hợp lệ (`@startuml...@enduml`, `skinparam classAttributeIconSize 0`), đúng ký hiệu UML (`*--`, `o--`, `-->`, `<|--`, `<|..`, `..>`), không God Class / Anemic Model?
- [ ] **9.** `CLASS_SPEC.md` có đầy đủ cột ánh xạ **Bảng RDM** và **Use Case phục vụ** (phủ 100% UC chính để bước `/ooad-sdlc sequence` dùng lại nguyên vẹn)?
- [ ] **10.** Toàn bộ tài liệu 100% trung lập công nghệ (Stack-Agnostic)?

---

## 7. Đầu ra Bắt buộc & Cổng duyệt (Gate)
- `docs/diagrams/erd/`: `ERD.mmd`, `GIAI_THICH_ENTITIES.md`, `StateMachines.mmd`, `STATE_MACHINES.md`
- `docs/diagrams/rdm/`: `RDM.mmd` *(+ tùy chọn `RDM.dbml`)*
- `docs/diagrams/class/`: `ClassDiagram_*.puml`, `CLASS_SPEC.md`
- **Dừng lại chờ người dùng duyệt (`Accept`)**, sau đó đề xuất chuyển sang **`/ooad-sdlc sequence`**.
