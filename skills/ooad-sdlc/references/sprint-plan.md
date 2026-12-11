# PHA 5: LẬP KẾ HOẠCH SPRINT & PHÂN CÔNG SIÊU CHI TIẾT (`sprint-plan`)

> **Mục tiêu:** Sinh bộ kế hoạch tuần **`docs/plans/Plan_WeekN.md`** (và **`docs/plans/PhanCong_WeekN.md`** nếu cần tách file giao việc) đạt mức chi tiết kỹ thuật cao nhất — **khóa cứng 1-1 với `RDM.mmd` (`ERD.mmd` / `GIAI_THICH_ENTITIES.md`) & `API_CONTRACT.md`**, **tự thích ứng theo đúng Tech Stack BE & FE của dự án** (không đóng khung bất kỳ ngôn ngữ nào), chia **Vertical Slice song song BE + FE**, và **cầm tay chỉ rõ CÁCH CODE từng task (`W#-Tn`) theo chuẩn 8 tiểu mục `X.0 → X.G`** để cả nhóm (kể cả thành viên yếu) code đúng ngay lần đầu, không dẫm chân Git và không vỡ tiến độ.

## 0. Điều kiện đầu vào, Phỏng Vấn Sâu (`Team` vs `Solo`) & Decision Lock

1. **BẮT BUỘC Phỏng Vấn Sâu bằng `ask_question` trước khi lập Plan** *(tuyệt đối không tự đoán Team hay Solo, số người, hay phạm vi Sprint — chỉ bỏ qua nếu người dùng nói rõ `fast mode`)*:
   - **Chế độ thực thi:** **Team Mode** (≥ 2 người → xuất `docs/plans/Plan_WeekN.md` + `PhanCong_WeekN.md` đủ 8 Khối) hay **Solo Mode** (`/ooad-sdlc sprint-plan solo` → nhảy thẳng xuống mục **`## CHẾ ĐỘ SOLO MODE`** xuất `docs/plans/Solo_Plan_SprintN.md`)?
   - **Đội ngũ & Quỹ thời gian:** Danh sách thành viên thật (tên + thế mạnh: Core/DB, FE, QA/E2E, hay mới học), số ngày/giờ rảnh thực tế của Sprint, ai giữ vai trò **Migration Owner**.
   - **Phạm vi mục tiêu tuần này:** Các phân hệ `PHk` / Use Case nào ưu tiên làm trước (song song BE + FE hay tập trung Core trước)?
   - **Quy chuẩn Test & Security trong Sprint:** Xác nhận stack test thực tế (Unit/Int + Playwright hoặc Chrome DevTools MCP) và yêu cầu bắt buộc viết test + video bằng chứng *(Soft Hook `/dev-core test-code` nếu có, hoặc tự chạy Unit/Int + Video UI)* ngay trong từng task để Pha 7 tổng hợp.
   - **Decision Lock:** Tóm tắt `Chế độ | Nhân sự/Quỹ giờ | Phạm vi PH/UC | Quy tắc Test & Video` → **DỪNG chờ người dùng xác nhận (`Accept`)** rồi mới sinh toàn bộ Plan dài.
2. **Đọc đủ nguồn chân lý trong repo:** `docs/DAC_TA_NGHIEP_VU.md`, `docs/diagrams/usecases/DAC_TA_USE_CASES.md`, `docs/diagrams/erd/ERD.mmd`, `docs/diagrams/rdm/RDM.mmd` *(+ `docs/diagrams/erd/GIAI_THICH_ENTITIES.md`)*, `docs/diagrams/erd/StateMachines.mmd`, `docs/API_CONTRACT.md` (+ `docs/openapi.yaml`), `docs/diagrams/ui-spec/UI_SPEC.md` (hoặc `CLI_UX_SPEC.md`), `prototype/PROTOTYPE_NOTES.md` *(nếu đã dựng Pha 3d)*, `docs/ADRs.md`, và `Plan_Week<N-1>.md` (nếu có).
   - **Bắt buộc gắn 2 thẻ trên MỖI task `W#-Tn` / `S#-xx`:**
     - **Thẻ Truy vết Phạm vi:** **`[Refs: UCx.y | SCR-xx | RDM: bang_a, bang_b | Seq: seq_PHk_UCx.y.puml]`** để sang Pha 6 (`feature-build`), AI/dev chỉ đọc đúng mảnh spec liên quan.
     - **Thẻ Shift-Left Security (từ `security-hunt`):** **`[Sec: IDOR, RBAC, Mass-Assignment, Race, Upload...]`** cho mọi task chạm Auth, dữ liệu theo user, tiền/kho, upload, webhook hoặc LLM — để dev chủ động phòng thủ và test ngay khi code.
3. **Thích ứng 100% theo Stack (Không Khuôn Mẫu Cứng):** Mọi đường dẫn file, bảng chuyển kiểu ERD, chữ ký method, tên middleware, lệnh build/migration/test trong bản Plan **phải viết theo đúng ngôn ngữ BE & FE dự án đã chốt ở Pha 4** (không nhồi phần thương mại/kho/cọc nếu đề tài không có).
5. **Cắt Vertical Slice chuẩn (SPIDR & Kích thước Task):**
   - Chia task theo **lát cắt dọc nghiệp vụ** (đi xuyên DB → Service/Logic → API → UI/Test), **KHÔNG** cắt ngang kiểu "Tuần 1 làm toàn bộ DB, Tuần 2 làm toàn bộ API, Tuần 3 mới làm UI".
   - Nếu 1 Use Case quá lớn (> 2.5 ngày làm việc), tách theo **SPIDR**: theo *bước quy trình* (Happy path trước, ngoại lệ/hủy/hoàn sau), theo *biến thể dữ liệu* (đơn thường trước, hàng loạt/voucher sau), hoặc theo *quy tắc phức tạp*. Mỗi subtask con trong `X.D` có kích thước kiểm soát được (< 1 ngày) để mở PR ngắn gọn (Trunk-Based / Short-Lived Feature Branch, ẩn UI chưa xong bằng Feature Flag nếu cần).
6. **Chống AI viết sơ sài khi Plan lớn:** Nếu tuần có từ 6 task trở lên (dài ~600–1200 dòng), **chia viết thành 2–3 lượt nối tiếp** (Lượt 1: Khối 1–3 + Task T1–T3; Lượt 2: Task T4–T7; Lượt 3: Task còn lại + Khối 5–8) để giữ nguyên 100% độ sâu `X.0 → X.G`, **TUYỆT ĐỐI KHÔNG rút gọn hay tóm tắt qua loa các task cuối!**

---

## CẤU TRÚC BẮT BUỘC 8 KHỐI CỦA `docs/plans/Plan_WeekN.md`

### KHỐI 1 — Header Khóa Nguồn Chân Lý, Phạm Vi & Ranh Giới Tuần
Bắt buộc ghi rõ ở đầu file:
1. **Nguồn dữ liệu & Tài liệu chuẩn:** Ghi chính xác tên/phiên bản `ERD.mmd`, `RDM.mmd`, `GIAI_THICH_ENTITIES.md`, `DAC_TA_NGHIEP_VU.md`, `StateMachines.mmd`, `API_CONTRACT.md` và trạng thái các tuần trước. Khẳng định: **Mọi Model/Entity/Schema phải khớp 1-1 với RDM/ERD (tên bảng, cột, kiểu, FK, unique) — tuyệt đối không tự thêm/bớt cột hay sửa tài liệu nguồn.**
2. **Thông tin Nhóm & Nền tảng:**
   - Danh sách tên thành viên thật (ghi rõ: *"Tên thành viên là người phát triển, không phải role tài khoản trong hệ thống"*).
   - Tech Stack & kiến trúc đang chạy trong repo (BE + FE + DB).
   - **Cách đọc tài liệu:** Mã task `W<Tuần>-T<Số>`; lưu ý mọi ID/ngày giờ trong JSON ví dụ chỉ là fixture (phải thay bằng seed thật & dùng đồng hồ kiểm thử phù hợp); Ngày 1–5 là ngày làm việc.
3. **Bảng Phạm vi & Đầu ra Cuối tuần:**
   `Nghiệp vụ / UC (PHk) | Phạm vi BE tuần N | Phạm vi FE tuần N (nếu có) | Đầu ra nghiệm thu`
4. **Giới hạn Triển khai (Ranh giới Tuần — Cực kỳ quan trọng):**
   - Liệt kê dứt khoát từng điểm **CHƯA làm trong tuần này** (dời sang tuần sau), các phần nền tảng tuần trước **KHÔNG làm lại**, và các **ràng buộc cứng** (không mock tính năng đã cam kết làm thật, không commit secret, không skip test).
   - Nếu là **Tuần có tạo Entities/Migration mới**: ghi rõ **CHỈ DUY NHẤT 1 NGƯỜI (Migration Owner)** chạy lệnh tạo migration (thành viên khác hoàn thiện Model/Schema → Migration Owner tích hợp & tạo migration → cả nhóm pull chạy migrate trên DB sạch).

---

### KHỐI 2 — Bảng Phân Công Theo Năng Lực & Phân Định Quyền Ghi Dữ Liệu
1. **Nguyên tắc chia việc chống "gánh team" & chống Git Conflict:**
   - *Phân theo năng lực:* Core/Migration/Locking/Transaction/Thanh toán/Tích hợp chung → giao thành viên cứng; Phân hệ nghiệp vụ độc lập trọn dọc → nhóm khá; CRUD/UI theo **Golden Reference mẫu** hoặc test Playwright `codegen` + Seed data → thành viên yếu hơn.
   - *Sở hữu dọc & 1 File/1 Module = 1 Người sửa chính:* Nhờ kiến trúc `backend/src/modules/<ph>/` và `frontend/src/features/<ph>/`, mỗi người giữ trọn module/feature của mình (chỉ 1 người ghép cấu hình chung/DI nếu cần).
   - *Chia song song BE + FE* (tránh dồn toàn bộ FE sang tuần cuối): FE dùng mock MSW từ `API_CONTRACT.md` ở Day 1–2, nối API thật từ Day 3–4.
2. **Bảng Phân công Tổng quan:**
   `Người | Phụ trách chính | Module / Service BE (mới & mở rộng) | Feature / Màn hình FE (SCR-xx) | Controller / Route sở hữu | Mã Task | Ước lượng (ngày)`
3. **Phân định Ranh giới Quyền Ghi Nghiệp vụ Nhạy cảm (nếu tuần có tài chính/kho):**
   - Ghi rõ thành viên nào quyết định nghĩa vụ, thành viên nào ghi thu, thành viên nào ghi hoàn, thành viên nào ghi kho — **cấm 2–3 service cùng tạo một giao dịch cho cùng một nghĩa vụ**.

---

### KHỐI 3 — Quy Ước Kỹ Thuật Bắt Buộc Trước Khi Code (Đa Ngôn Ngữ)

#### 3.1 Chuyển kiểu ERD → Ngôn ngữ BE & DB đã chọn + Cấu trúc JSON Snapshot *(bắt buộc ở tuần đầu hoặc khi có bảng/JSON mới)*
- Bảng `Kiểu ERD | Kiểu trong Ngôn ngữ BE & ORM đang dùng | Kiểu SQL/DB | Ghi chú bắt buộc` (nhấn mạnh tiền dùng kiểu thập phân chính xác `decimal`/`BigDecimal`/`Decimal.js`/integer cents — **cấm `float/double`**, ID không dùng `int` 32-bit nếu ERD là `bigint`/`uuid`, enum lưu chuỗi).
- Bảng **Các trường JSON Snapshot quan trọng** (`Tên bảng.cột | Cấu trúc JSON & ý nghĩa`).

#### 3.2 Cấp phụ thuộc FK (Cấp 0 → Cấp N) & Bảng "Quan hệ ERD dễ nhầm phải dùng chính xác"
- Nếu tuần có tạo Entity/Migration: vẽ sơ đồ **Cấp 0 → Cấp N** (ít phụ thuộc làm trước, nhiều phụ thuộc làm sau).
- **Luôn có bảng "Các Quan hệ ERD dễ nhầm"** riêng cho tuần này: `Quan hệ / Trường | Cách dùng chính xác (và lỗi hay nhầm phải tránh)` (VD: FK `NOT NULL` bắt buộc có bản ghi cha, unique ghép `(ma_don, lan_tra)`, 1-1 vs 1-N, cột nào trỏ `Account` thay vì `Staff`, cột tính toán không tồn tại trong DB thì không tự thêm cột).

#### 3.3 Quy ước Trạng thái, Phân quyền, Tiền & Giao dịch
- Không có endpoint chung kiểu `PUT /status` cho phép nhảy trạng thái tùy ý — mỗi hành động nghiệp vụ có điều kiện Guard riêng.
- Phân biệt rõ **Trạng thái lưu DB** vs **Nhãn tính toán động** (VD: `Overdue`, `PartialReturn`).
- Chính sách & giá trị luôn đọc từ **Snapshot gắn với đơn**, không dùng giá/chính sách mới nhất tính lại đơn cũ.

#### 3.4 Bảng 14 Quy Ước Triển Khai Áp Dụng Cho Toàn Bộ Task Trong Tuần
Bắt buộc có bảng tóm tắt chuẩn hóa đủ 14 hàng (tự đổi thuật ngữ khớp stack dự án):

| # | Quy ước | Chuẩn bắt buộc áp dụng cho toàn bộ Task (Đa ngôn ngữ) |
|---|---|---|
| 1 | **Danh tính thực thi (`ActorContext`)** | Dựng từ JWT/Session + trạng thái tài khoản hiện tại ở server; client cấm tự gửi `userId`/`role`. |
| 2 | **Kiểu dữ liệu & Tiền tệ** | ID (`bigint`/`uuid`), số lượng, tiền tệ làm tròn thống nhất qua 1 helper thập phân (cấm `float/double`); thời gian lưu/truyền UTC (`Z`) & hiển thị `UTC+7`. |
| 3 | **Chữ ký Method / Service** | Thống nhất chuẩn trả về (`Result<T>` / typed DTO + `AppBusinessException`) của stack đang dùng. |
| 4 | **Phân trang** | `page >= 1`, `pageSize` mặc định 20 (tối đa 100), response `{ items, totalCount, page, pageSize }`, `ORDER BY` luôn có khóa ID phụ cho ổn định. |
| 5 | **Giới hạn Request & Upload** | Giới hạn độ dài khớp ERD; ảnh/bằng chứng qua tham chiếu tệp hợp lệ (kiểm tra magic bytes, không nhận blob/base64 không giới hạn). |
| 6 | **Response Mutation** | Tạo mới `201`, cập nhật/truy vấn `200`; trả DTO sạch gồm mã chứng từ, trạng thái, số liệu server tính — **không trả raw ORM Entity**. |
| 7 | **Chuẩn Lỗi HTTP** | `400`, `401`, `403`, `404`, `409`, `500`, `503`; Body thống nhất `{ code, message, details?, traceId? }`, không lộ secret/stack trace ở prod. |
| 8 | **Transaction DB** | 1 use case ghi nhiều bảng = 1 transaction chính; helper/service phụ dùng chung DB session/transaction của bên gọi, **không tự commit sớm**; kiểm tra rồi ghi nằm trong cùng transaction. |
| 9 | **Gọi Dịch vụ ngoài (Gateway/Email/AI)** | Lưu yêu cầu + `requestId` bền vững (hoặc bảng Outbox) → **commit** → gọi mạng ngoài → ghi kết quả ở transaction khác. Không giữ transaction DB mở khi chờ mạng; timeout ≠ thất bại. |
| 10 | **Đồng thời & Thứ tự khóa (Concurrency)** | Dùng khóa DB (`SELECT ... FOR UPDATE`) / `UPDATE ... WHERE status = ...` có điều kiện / `version` / unique constraint; khóa nhiều ID theo **thứ tự tăng dần** để tránh deadlock; không chỉ dùng mutex trong RAM. |
| 11 | **Phạm vi khóa** | Khi ảnh hưởng tồn kho/khả dụng, khóa cả cam kết theo sản phẩm lẫn vật phẩm cụ thể; thu/hoàn khóa đơn + nghĩa vụ + nguồn tiền theo thứ tự chung. |
| 12 | **Retry an toàn & Idempotency** | Chỉ retry DB transaction khi chắc chắn rollback sạch; thao tác tạo đơn/thu/hoàn dùng `Idempotency-Key`/`requestId` cố định, retry dùng lại đúng mã cũ để đối chiếu, không sinh mã mới sau timeout. |
| 13 | **Chứng từ đã chốt** | Bất biến (giữ snapshot, người chốt, thời điểm); sửa sai sau chốt đi qua phiếu điều chỉnh có phê duyệt. |
| 14 | **Quyền & Tài khoản bị khóa** | Luôn kiểm tra quyền & trạng thái hiện tại ở DB/cache (kể cả khi JWT còn hạn); khách bị khóa không tạo giao dịch mới nhưng nhân viên vẫn xử lý tiếp nghĩa vụ/callback đã phát sinh của khách đó. |

*(Với tuần có Frontend, BẮT BUỘC bổ sung hàng 15: **Quy ước FE** — Server state qua Query Library, Form validate bằng schema khớp BE, bắt buộc xử lý đủ **4 trạng thái `Loading / Empty / Error / Success`**, luôn `invalidateQueries` sau mutation, cấm kiểm tra quyền chỉ ở UI mà bỏ kiểm tra ở BE).*

---

### KHỐI 4 — Chi Tiết Từng Task `W<Tuần>-T<Số>` (CHUẨN 8 TIỂU MỤC `X.0 → X.G`)

> **BẮT BUỘC** mọi task nghiệp vụ đều phải viết đủ **8 tiểu mục `X.0 → X.G`** như dưới đây (nhờ vậy dev đọc vào là biết **chính xác cách code từ đầu tới cuối**, không phải đoán mò!).

#### Bảng Ánh xạ Nhanh Thành phần `X.0 → X.G` Theo Họ Ngôn Ngữ (Polyglot Task Mapping)
| Họ Ngôn ngữ / Mô hình | Điểm vào (`X.0`) | `Contract / DTO (X.B)` | `Service / Handler (X.C)` | `Lỗi / Trả về (X.F)` | `Tự test cục bộ (X.D / X.G)` |
|---|---|---|---|---|---|
| **Node / TS** (Nest/Express) | `*.controller.ts` / Router | `zod` schema / DTO class | `*.service.ts` + Prisma/TypeORM tx | Custom `AppError` + HTTP code | `vitest` / `supertest` / `curl` |
| **Python** (FastAPI/Django) | `router.py` / `views.py` | `Pydantic` BaseModel | `service.py` + `async with session.begin()` | `HTTPException` / Exception handler | `pytest` + `httpx` / `curl` |
| **Go** (Gin/Fiber/Chi) | `handler.go` + `routes.go` | Struct + `validator` tags | `service.go` + `pgx.Tx` / GORM tx | Sentinel error + JSON error map | `go test -race ./...` + `curl` |
| **Rust** (Axum/Actix) | `handlers.rs` + Router | Struct `serde` + `validator` | `service.rs` + `sqlx::Transaction` | `AppError` impl `IntoResponse` | `cargo nextest run` + `curl` |
| **Java / Kotlin / .NET / PHP** | Controller / Minimal API | Record / DTO / FormRequest | Service + `@Transactional` / `DbContext` | Exception Middleware / Global Filter | `JUnit`/`xUnit`/`Pest` + `curl` |
| **Frontend / Mobile** | Page / Screen (`SCR-xx`) | `zod` / Form Validator + Types | Query/Mutation hook / Store / Bloc | Toast / Inline Error / `ErrorFallback` | Browser DevTools + `Playwright` / `Maestro` |
| **CLI / Engine (C++/Rust/Py)** | Subcommand (`CMD-xx`) | Args / Config File Schema | Core Solver / Pipeline Function | `stderr` JSON/text + **Exit Code** | Golden Input/Output fixtures + `CTest` |

#### `X.0` Phạm vi, Quy tắc Nghiệp vụ & Bảng API / Màn hình
- **Use Case:** `UCk.y` | **Phụ thuộc:** `Cần xong W#-Tm trước` | **Tham khảo mẫu:** `Golden Reference <Module/Feature>`
- **Thành phần sở hữu:** Service/Handler/Controller (BE) và/hoặc Feature/Pages/Hooks (FE).
- **Danh sách Method / Hook chính cần viết** (ghi rõ tên hàm).
- *(Nếu task tạo Entity mới: in kèm **ERD Schema rút gọn** dạng cây cột + kiểu + constraint ngay tại đây để dev không phải mở qua lại file ERD).*
- **Checklist Nghiệp vụ Chi tiết (`- [ ]`):** Chia theo nhóm hành động (VD: *Lập nháp*, *Chốt trong 1 transaction 1→N*, *Khóa chứng từ & phối hợp*, *Giao diện 4 trạng thái*). Mỗi gạch đầu dòng nêu rõ quy tắc nghiệp vụ, điều kiện biên, quy ước làm tròn/hết hạn (`Now < hạn` vs `Now >= hạn`).
- **Bảng API Endpoint đề xuất:** `Method | Endpoint | Quyền | Ghi chú` *(và nếu có FE: bảng `Màn hình SCR-xx | Route | Vai trò | API gọi`)*.

#### `X.A` Thành phần phải bàn giao (File Checklist)
- Liệt kê **đúng đường dẫn tương đối** từng file cần tạo mới hoặc mở rộng trong `backend/` và/hoặc `frontend/` (khớp 100% kiến trúc thư mục của stack đã chọn ở Pha 4), dạng `- [ ] path/to/file`.

#### `X.B` Hợp đồng DTO / Request-Response / Form Schema
- Bảng 3 cột: `Tên DTO / Schema | Trường phải có hoặc phải trả | Validation & Nguồn chuẩn (server vs client)`
- Ghi rõ những trường **client CẤM gửi** (server tự tính/lấy từ phiên đăng nhập như `userId`, `totalAmount`, `status`).

#### `X.C` Hợp đồng từng Method / Service / Hook
- Bảng 3 cột: `Method & Input | Output nghiệp vụ | Đọc / Ghi / Ranh giới Transaction & Quyền`
- Ghi rõ method nào chỉ đọc, method nào mở transaction, method nào dùng chung transaction bên gọi (không tự commit).

#### `X.D` Trình tự Triển khai, CÁCH CODE & Tích hợp (Hướng dẫn từng bước 1 → N)
> **Đây là phần chỉ tay cách code quan trọng nhất!** Viết thành **6–10 bước đánh số tuần tự** theo đúng thứ tự dev ngồi gõ phím:
1. Chốt DTO/Contract & validation schema với bên phụ thuộc ở Day 1.
2. Thứ tự kiểm tra trong Service/Handler (pseudocode rõ ràng: kiểm tra quyền hiện tại → kiểm tra `Idempotency-Key` → khóa DB theo thứ tự tăng dần → đọc lại trạng thái mới nhất → kiểm tra Guard/State Machine → tính toán dùng helper chung → `UPDATE ... WHERE` có điều kiện → ghi bảng liên quan + lịch sử/audit/outbox trong cùng transaction → commit → gọi side-effect ngoài sau commit).
3. Cách nối Controller/Route (hoặc nối Query/Mutation hook + Form + xử lý 4 trạng thái `Loading / Empty / Error / Success` + invalidate cache ở FE).
4. **Cảnh báo các lỗi hay dính (Pitfalls)** ngay đúng bước dễ sai (VD: không dùng `MAX + 1` thiếu khóa, không trừ kho 2 lần, không sửa snapshot, không quên kiểm tra ID con thuộc ID cha trên route).
5. Cách tự test cục bộ bằng `curl`/Swagger/DevTools trước khi gửi tích hợp.

#### `X.E` Ví dụ Contract (JSON Request / Response mẫu)
- Cung cấp 1–2 block JSON ví dụ thực tế cho endpoint quan trọng nhất của task + ghi chú rõ trường nào là fixture, trường nào server tự tính (client không gửi).

#### `X.F` Bảng Mã lỗi đề xuất
- Bảng 3 cột: `Mã lỗi (Code) | HTTP Status | Khi nào xảy ra & Dữ liệu chi tiết cần trả`

#### `X.G` Bảng Ca Kiểm tra Riêng của Task (`W#-Tn-A01..A0n`), Test Deliverables & Tiêu chí Đóng Task
- **Bảng Ca Kiểm tra:** 3 cột `Mã ca | Dữ liệu / Hành động | Kết quả phải quan sát được` — Bắt buộc có đủ: **Happy path**, **Boundary/Biên thời gian hoặc số lượng**, **Concurrency/Idempotency**, **Shift-Left Security theo tag `[Sec: ...]`** (IDOR/RBAC/Mass Assignment), và **Rollback khi lỗi giữa transaction**.
- **Test Deliverables Bắt Buộc (Bàn giao file test ngay trong task để Pha 7 gom vào `TEST_INVENTORY.md`):**
  - Liệt kê rõ đường dẫn file test bắt buộc phải viết cùng code trong task này:
    - Unit / Integration BE: `backend/.../<slug>.test.<ext>`
    - Component / E2E UI (nếu có FE): `frontend/.../<slug>.test.<ext>` và/hoặc `tests/playwright/frontend/phan_he_XX/<slug>.spec.ts`
  - **Chạy kiểm chứng bắt buộc** khi code xong *(Soft Hook `/dev-core test-code` nếu có, hoặc tự chạy Build + Unit/Int + Browser)*: xuất Video Evidence vào `tests/evidence/videos/feature/` cho màn mới/luồng tương tác UI, hoặc report log vào `tests/evidence/reports/` nếu thuần BE/CLI.
- **Nhánh Git & Commit mẫu:** `feature/w#-t#-ten-ngan` | `feat(<scope>): ...`
- **Điều kiện Đóng Task:** Bàn giao đủ file mục `X.A` **+ file test mục `X.G`**, contract được bên dùng xác nhận, chạy bộ kiểm chứng xanh và ghi rõ kết quả **`Pass / Fail / Blocked` kèm link file test & video/report bằng chứng** (cấm đánh dấu xong chỉ vì viết xong code nguồn mà chưa có test).

---

### KHUNG MẪU CHUẨN (SKELETON TEMPLATE) CHO 1 TASK `W#-Tn` (ĐA NGÔN NGỮ — FULL-STACK BE + FE)

> **Hướng dẫn cho AI khi sinh `Plan_WeekN.md`:** Mọi task `W#-Tn` sinh ra phải đạt **đúng cấu trúc và độ chi tiết tương đương** khung mẫu dưới đây. Tự thay thế tên đường dẫn, đuôi file (`<ext>`) và API thư viện khớp 100% với Tech Stack dự án đã chọn ở Pha 4 (Node/NestJS, .NET, Spring Boot, Python FastAPI/Django, Go, Laravel và React/Next/Vue/Nuxt/Angular/SvelteKit/Flutter/RN).

````markdown
### Task W2-T3 — Chốt đơn, giữ tồn kho nguyên tử & Màn hình Xác nhận Đơn (`ConfirmOrder`)
- **Người phụ trách:** `<Tên thành viên>` | **Ước lượng:** `2.0 ngày` | **Ưu tiên:** `P0 (Golden Path)`

#### 3.0 Phạm vi, Quy tắc Nghiệp vụ & Bảng API / Màn hình
- **Use Case:** `UC3.2 (Chốt đơn & Giữ tồn)` | **Phụ thuộc:** `W2-T1 (Tạo đơn nháp)` | **Tham khảo mẫu:** `Golden Reference modules/catalog + features/catalog`
- **Thành phần sở hữu:** `modules/orders/features/confirm-order/` (BE) + `features/orders/` (FE — màn hình `SCR-08`)
- **Method / Hook chính cần viết:**
  - BE: `ConfirmOrderService.execute(actor, orderId, idempotencyKey, input)` | `InventoryContract.reserveItemsInTx(tx, sortedItems)`
  - FE: `useOrderDetailQuery(orderId)` | `useConfirmOrderMutation()` | `ConfirmOrderActionPanel`
- **RDM/ERD Schema rút gọn liên quan (khớp 1-1 `RDM.mmd` & `GIAI_THICH_ENTITIES.md`):**
  - `orders`: `id (bigint PK)`, `code (varchar UNIQUE)`, `customer_id (bigint FK)`, `status (varchar: DRAFT|CONFIRMED|CANCELLED)`, `total_amount (decimal(18,2))`, `policy_snapshot_json (jsonb)`, `confirmed_by (bigint NULL)`, `confirmed_at (timestamptz NULL)`, `version (int)`
  - `order_items`: `id (bigint PK)`, `order_id (bigint FK)`, `product_id (bigint FK)`, `quantity (int > 0)`, `unit_price (decimal(18,2))`
  - `products`: `id (bigint PK)`, `available_qty (int >= 0)`
- **Checklist Nghiệp vụ Chi tiết:**
  - *Kiểm tra đầu vào & quyền:*
    - [ ] Chỉ `STAFF`/`ADMIN` đang `ACTIVE` trong DB mới được chốt (không chỉ tin JWT).
    - [ ] Kiểm tra `Idempotency-Key` bắt buộc; nếu cùng `(key, actorId, requestHash)` đã xử lý thành công → trả nguyên kết quả cũ (`200`), không trừ kho lần 2.
  - *Chốt đơn trong 1 Transaction nguyên tử:*
    - [ ] Chỉ cho phép chốt khi đơn đang ở `DRAFT` và `Now < order.expires_at` (biên: `Now >= expires_at` coi là hết hạn → `409 ORDER_EXPIRED`).
    - [ ] Khóa `orders` trước, sau đó khóa danh sách `products` theo **`product_id` tăng dần** để triệt tiêu deadlock.
    - [ ] Trừ `available_qty` bằng `UPDATE ... WHERE id = ? AND available_qty >= ?`; thiếu bất kỳ sản phẩm nào → rollback toàn bộ transaction, trả `409 INSUFFICIENT_STOCK` kèm danh sách sản phẩm thiếu.
    - [ ] Đóng băng `policy_snapshot_json` và `total_amount` do server tính lại từ `order_items`; ghi nhận bản ghi `order_status_history` + `outbox_messages` (sự kiện gửi email xác nhận) trong **cùng transaction**.
  - *Giao diện FE (`SCR-08`):*
    - [ ] Hiển thị đủ 4 trạng thái: `Loading` (Skeleton), `Empty` (404/không tìm thấy), `Error` (kèm nút Retry), `Success`.
    - [ ] Nút "Xác nhận đơn" mở `ConfirmDialog`, disable khi đang submit (chống double-click), tự sinh `Idempotency-Key` (UUID) gắn theo lần thao tác; khi thành công → toast + invalidate cache danh sách & chi tiết đơn.
- **Bảng API Endpoint:**
  | Method | Endpoint | Quyền | Ghi chú |
  |---|---|---|---|
  | GET | `/api/v1/orders/{id}` | `STAFF, ADMIN, CUSTOMER (owner)` | Trả chi tiết đơn + items + snapshot |
  | POST | `/api/v1/orders/{id}/confirm` | `STAFF, ADMIN` | Bắt buộc header `Idempotency-Key` |
- **Bảng Màn hình FE:**
  | Màn hình | Route | Vai trò | API gọi |
  |---|---|---|---|
  | `SCR-08` Chi tiết & Chốt đơn | `/orders/:id` | `STAFF, ADMIN` | `GET /api/v1/orders/{id}`, `POST /api/v1/orders/{id}/confirm` |

#### 3.A Thành phần phải bàn giao (File Checklist)
*(Tự đổi đuôi file theo stack: `.ts`/`.cs`/`.java`/`.py`/`.go`/`.php` cho BE và `.tsx`/`.vue`/`.svelte`/`.dart` cho FE)*
- [ ] `backend/src/modules/orders/features/confirm-order/dto.<ext>` (Request/Response DTO & Validator)
- [ ] `backend/src/modules/orders/features/confirm-order/service.<ext>` (Nghiệp vụ chốt đơn + locking)
- [ ] `backend/src/modules/orders/features/confirm-order/controller.<ext>` (Route + RBAC + parse `Idempotency-Key`)
- [ ] `backend/src/modules/orders/features/confirm-order/confirm-order.test.<ext>` (Unit + Integration test)
- [ ] `frontend/src/features/orders/api/confirmOrder.<ext>` (API call + `useConfirmOrderMutation`)
- [ ] `frontend/src/features/orders/schemas/confirmOrderSchema.<ext>` (Form validation khớp BE)
- [ ] `frontend/src/features/orders/components/ConfirmOrderDialog.<ext>` (Hộp thoại nhập ghi chú & xác nhận)
- [ ] `frontend/src/features/orders/pages/OrderDetailPage.<ext>` (Màn hình `SCR-08` đủ 4 trạng thái)
- [ ] `frontend/src/testing/handlers/orders.<ext>` (MSW mock cho Day 1–2)

#### 3.B Hợp đồng DTO / Request-Response / Form Schema
| Tên DTO / Schema | Trường phải có / phải trả | Validation & Nguồn chuẩn (Server vs Client) |
|---|---|---|
| `ConfirmOrderRequest` | `note?: string`, `expectedVersion: int` | `note` tối đa 500 ký tự (trim); `expectedVersion >= 1`. **Header:** `Idempotency-Key` (UUID bắt buộc). **CẤM client gửi:** `status`, `totalAmount`, `confirmedBy`, `confirmedAt`. |
| `OrderDetailResponse` | `id`, `code`, `status`, `items[]`, `totalAmount`, `expiresAt`, `confirmedAt`, `confirmedByName`, `version` | Toàn bộ số tiền (`decimal` string/minor unit) & mốc thời gian (UTC ISO-8601) do **server tính và trả**. Không trả raw ORM Entity. |
| `ConfirmOrderFormSchema` (FE) | `note: string` | Optional, max 500 ký tự, hiển thị bộ đếm ký tự và lỗi inline ngay dưới ô nhập. |

#### 3.C Hợp đồng từng Method / Service / Hook
| Method / Hook & Input | Output nghiệp vụ | Đọc / Ghi / Ranh giới Transaction & Quyền |
|---|---|---|
| `ConfirmOrderService.execute(actor, orderId, key, dto)` | `OrderDetailResponse` | **Mở 1 DB Transaction chính**. Kiểm tra quyền `STAFF/ADMIN` active. Đọc+khóa `orders`, gọi `InventoryContract` trong cùng `tx`, ghi `order_status_history` + `outbox_messages`, rồi **commit**. |
| `InventoryContract.reserveItemsInTx(tx, sortedItems)` | `void` (hoặc throw `INSUFFICIENT_STOCK`) | **BẮT BUỘC dùng chung `tx` của bên gọi, CẤM tự commit**. Khóa và `UPDATE` tồn kho theo thứ tự `product_id ASC`. |
| `useConfirmOrderMutation()` (FE) | `{ mutate, isPending, error }` | Gửi `POST /orders/:id/confirm` kèm `Idempotency-Key`. OnSuccess: `invalidateQueries(['orders'])` và `['orders', id]`. |

#### 3.D Trình tự Triển khai, CÁCH CODE & Tích hợp (1 → 8)
1. **Day 1 sáng — Chốt Contract:** Đối chiếu `ConfirmOrderRequest`, `OrderDetailResponse` và `InventoryContract.reserveItemsInTx` với người giữ `modules/catalog` + cập nhật MSW handler cho FE.
2. **Backend — Validation & Auth Guard ở Controller/Router:**
   - Bắt buộc đọc `actor` từ `ActorContext` (đã xác thực JWT + trạng thái `ACTIVE` trong DB).
   - Validate header `Idempotency-Key` (UUID) và body `ConfirmOrderRequest`; thiếu hoặc sai → trả `400 VALIDATION_ERROR`.
3. **Backend — Pseudocode lõi trong `ConfirmOrderService.execute(...)`:**
   ```text
   // 1. Kiểm tra Idempotency trước khi thao tác ghi
   existing = idempotencyRepo.find(key, actor.id)
   if existing != null:
       if existing.requestHash != hash(orderId, dto): throw 409 IDEMPOTENCY_KEY_REUSED
       return existing.savedResponse

   // 2. Mở 1 DB Transaction duy nhất (timeout 5s)
   BEGIN TRANSACTION (tx):
       // 2a. Khóa bản ghi đơn hàng trước
       order = orderRepo.findByIdForUpdate(tx, orderId)   // SELECT ... FOR UPDATE
       if order == null: throw 404 ORDER_NOT_FOUND
       if order.version != dto.expectedVersion: throw 409 STALE_ORDER_VERSION
       if order.status != 'DRAFT': throw 409 INVALID_ORDER_STATE
       if clock.nowUtc() >= order.expiresAt: throw 409 ORDER_EXPIRED

       // 2b. Tải items, gom nhóm & SẮP XẾP productId TĂNG DẦN (chống deadlock)
       items = orderItemRepo.findByOrderId(tx, orderId)
       if items.isEmpty(): throw 400 EMPTY_ORDER
       sortedItems = aggregateAndSortByProductIdAsc(items)

       // 2c. Trừ tồn kho nguyên tử trong CÙNG tx (không tự commit)
       inventoryContract.reserveItemsInTx(tx, sortedItems)
       // Bên trong reserveItemsInTx: UPDATE products SET available_qty = available_qty - qty
       // WHERE id = ? AND available_qty >= ?  --> rowsAffected == 0 => throw 409 INSUFFICIENT_STOCK

       // 2d. Tính lại tổng tiền bằng MoneyHelper (cấm float), khóa snapshot & cập nhật đơn
       totalAmount = moneyHelper.sum(items, i => i.unitPrice * i.quantity)
       order.confirm(actor.id, clock.nowUtc(), totalAmount, buildPolicySnapshot(), dto.note)
       orderRepo.save(tx, order)  // tăng version = version + 1

       // 2e. Ghi lịch sử trạng thái + Outbox gửi email + lưu Idempotency trong CÙNG tx
       historyRepo.insert(tx, order.id, 'DRAFT', 'CONFIRMED', actor.id, dto.note)
       outboxRepo.insert(tx, eventType='ORDER_CONFIRMED', payload={ orderId, customerId })
       response = mapper.toDetailDto(order, items)
       idempotencyRepo.save(tx, key, actor.id, hash(orderId, dto), 200, response)
   COMMIT TRANSACTION
   // 3. Tuyệt đối KHÔNG gọi SMTP/Email trực tiếp trong tx — Background Worker sẽ đọc outbox sau commit!
   return response
   ```
4. **⚠️ Pitfalls hay dính (PHẢI TRÁNH):**
   - *Quên sort `product_id ASC`:* Đơn A đặt `[P2, P1]`, Đơn B đặt `[P1, P2]` chạy đồng thời → **Deadlock 100%**.
   - *Kiểm tra tồn trước, trừ sau mà không khóa / không có `WHERE available_qty >= ?`:* 2 request cuối cùng cùng qua check → **tồn kho âm**.
   - *Dùng `SELECT MAX(id) + 1` sinh mã đơn không khóa:* Gây trùng mã khi đồng thời → dùng Sequence/UUIDv7 hoặc Unique retry.
   - *Gửi email trong transaction:* SMTP treo 15 giây làm giữ lock bảng `orders` + `products`, treo toàn hệ thống.
5. **Frontend — Query & 4 Trạng thái (`OrderDetailPage`):**
   - Dùng `useOrderDetailQuery(id)`:
     - `isLoading` → render `<OrderDetailSkeleton />`
     - `isError` → phân biệt `404` (`<EmptyState title="Không tìm thấy đơn" />`) vs lỗi mạng/5xx (`<ErrorFallback onRetry={refetch} />`)
     - `data` → hiển thị thông tin đơn, format tiền qua `formatMoney()`, format ngày giờ UTC → `UTC+7` qua `formatDateTimeVN()`.
6. **Frontend — Mutation, Chống Double-Click & Invalidate Cache:**
   - Sinh 1 `idempotencyKey = crypto.randomUUID()` khi mở `ConfirmOrderDialog` (giữ nguyên key này nếu user bấm Retry do mất mạng, chỉ sinh key mới khi đóng mở lại phiên thao tác mới).
   - Khi submit: gửi `{ note, expectedVersion: data.version }` + header `Idempotency-Key`; disable nút khi `isPending === true`.
   - `onSuccess`: đóng dialog, hiện toast thành công, gọi `queryClient.invalidateQueries({ queryKey: ['orders'] })` và `['orders', id]`.
   - `onError`: map mã `INSUFFICIENT_STOCK` / `STALE_ORDER_VERSION` / `ORDER_EXPIRED` thành thông báo tiếng Việt rõ ràng; nếu `STALE_ORDER_VERSION` thì tự động `refetch()` đơn mới nhất.
7. **Tự kiểm tra cục bộ trước khi đẩy PR:**
   - Chạy Integration Test gửi **2 request đồng thời** vào cùng 1 sản phẩm chỉ còn đủ cho 1 đơn → xác minh đúng 1 đơn `200`, 1 đơn `409 INSUFFICIENT_STOCK` và `available_qty >= 0`.
   - Kiểm tra trên trình duyệt DevTools Network: throttle Slow 3G, bấm nút xác nhận liên tục → chỉ gửi đúng 1 request (hoặc cùng `Idempotency-Key`).
8. **Mở Draft PR cuối Day 2** (đủ DTO + khung Service + Page build xanh) và hoàn thiện nối thật BE–FE vào Day 3–4.

#### 3.E Ví dụ Contract (JSON Request / Response mẫu)
*(Mọi ID/thời gian dưới đây là fixture minh họa — thay bằng seed thật khi test.)*
```http
POST /api/v1/orders/1005/confirm
Authorization: Bearer <staff_access_token>
Idempotency-Key: 9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d
Content-Type: application/json
```
```json
// Request Body (Client KHÔNG được gửi status, totalAmount, confirmedBy)
{
  "expectedVersion": 1,
  "note": "Đã gọi xác nhận với khách hàng"
}
```
```json
// Response 200 OK (Toàn bộ số liệu & mốc thời gian do Server tính)
{
  "id": "1005",
  "code": "ORD-202604-0005",
  "status": "CONFIRMED",
  "totalAmount": "450000.00",
  "expiresAt": "2026-04-12T10:00:00Z",
  "confirmedAt": "2026-04-12T08:15:30Z",
  "confirmedByName": "Nguyễn Văn B",
  "version": 2,
  "items": [
    { "productId": "201", "productName": "Sản phẩm A", "quantity": 2, "unitPrice": "225000.00" }
  ]
}
```

#### 3.F Bảng Mã lỗi đề xuất
| Mã lỗi (`code`) | HTTP Status | Khi nào xảy ra & `details` cần trả |
|---|---|---|
| `VALIDATION_ERROR` | `400` | Thiếu `Idempotency-Key`, `note > 500` ký tự, `expectedVersion < 1`, hoặc đơn không có item. `details: { fields: [...] }` |
| `FORBIDDEN_ROLE` / `ACCOUNT_LOCKED` | `403` | Token là `CUSTOMER` hoặc tài khoản `STAFF` đã bị khóa trong DB. |
| `ORDER_NOT_FOUND` | `404` | Không tồn tại `orderId`. |
| `INVALID_ORDER_STATE` | `409` | Đơn không ở trạng thái `DRAFT` (`details: { currentStatus }`). |
| `ORDER_EXPIRED` | `409` | `Now >= expiresAt` (`details: { expiresAt }`). |
| `STALE_ORDER_VERSION` | `409` | Đơn vừa bị người khác sửa trước đó (`details: { expectedVersion, currentVersion }`). |
| `INSUFFICIENT_STOCK` | `409` | Không đủ tồn kho (`details: { shortages: [{ productId, requested, available }] }`). |
| `IDEMPOTENCY_KEY_REUSED` | `409` | Tái sử dụng `Idempotency-Key` cũ cho payload/đơn hàng khác. |

#### 3.G Bảng Ca Kiểm tra Riêng của Task (`W2-T3-A01..A06`) & Tiêu chí Đóng Task
| Mã ca | Dữ liệu / Hành động | Kết quả phải quan sát được |
|---|---|---|
| `W2-T3-A01` | **Happy path:** Staff chốt đơn `DRAFT` còn hạn, đủ tồn kho. | `200`, `status = CONFIRMED`, `available_qty` giảm đúng, có 1 dòng `order_status_history` + 1 dòng `outbox_messages`; FE cập nhật UI ngay. |
| `W2-T3-A02` | **Boundary thời gian:** Chốt đúng mốc `Now == expiresAt`. | `409 ORDER_EXPIRED`, tồn kho và trạng thái đơn không đổi. |
| `W2-T3-A03` | **Idempotency:** Gửi lại y nguyên request với cùng `Idempotency-Key`. | Trả đúng response `200` cũ, tồn kho **KHÔNG** bị trừ lần 2, không sinh thêm outbox. |
| `W2-T3-A04` | **Concurrency (Đua tồn kho):** 2 đơn cùng chốt 1 sản phẩm chỉ còn đủ cho 1 đơn (chạy song song). | Đúng 1 đơn `200`, 1 đơn `409 INSUFFICIENT_STOCK`, tồn kho cuối `>= 0`, không deadlock. |
| `W2-T3-A05` | **Phân quyền / Tài khoản khóa:** Gọi bằng token `CUSTOMER` hoặc token `STAFF` vừa bị khóa trong DB. | `403`, không thay đổi dữ liệu. |
| `W2-T3-A06` | **Rollback giữa transaction:** Đơn có 2 item `[P1 đủ, P2 thiếu]`. | `409 INSUFFICIENT_STOCK`; tồn kho của `P1` **không bị trừ sót** (rollback sạch 100%). |

- **Nhánh Git & Commit mẫu:** `feature/w2-t3-confirm-order` | `feat(orders): implement atomic confirm order with stock locking and SCR-08 UI`
- **Điều kiện Đóng Task:** Đủ 100% file ở `3.A`; `InventoryContract` được bên `catalog` xác nhận; CI xanh (lint + boundary + test); báo cáo bảng `W2-T3-A01..A06` kèm trạng thái **`Pass / Fail / Blocked`** và bằng chứng (log test / screenshot).
````

---

### KHỐI 5 — Các Ví Dụ Số Chuẩn Để Cả Nhóm Dùng Chung
- Chọn **2–4 kịch bản tính toán/nghiệp vụ dễ hiểu nhầm nhất** của tuần (VD: tính ngày trễ mốc 0 phút / 1 phút / 24h / 24h1p; bảng đối soát cọc 4 trường hợp; hủy đơn ở mốc 72h / 36h / <24h; tính khả dụng 2 đơn không giao nhau).
- Trình bày bằng **bảng số cụ thể** để BE, FE và Tester đối chiếu ra đúng **1 kết quả duy nhất**:
  `Kịch bản | Dữ liệu đầu vào cụ thể | Công thức / Mốc biên áp dụng | Kết quả bắt buộc (BE & FE phải khớp 100%)`

---

### KHỐI 6 — Hợp Đồng Phối Hợp, Mốc Bàn Giao & Phá Vòng Phụ Thuộc
1. **Bảng Hợp đồng giữa các Service & FE:**
   `Bên cung cấp | Bên sử dụng | Hợp đồng / Interface / DTO cần chốt | Mốc (Day 1 / Day 2 / Day 3)`
2. **Cách tránh chờ nhau & Giải pháp Phá vòng Phụ thuộc:**
   - Vẽ rõ luồng phụ thuộc **1 chiều** (VD: `orders → catalog/contracts`, `payments → orders/contracts`) để không bị circular dependency giữa các module.
   - Nếu có vòng phụ thuộc giữa 2 người (VD: Người A cần entity/contract của Người B sớm hơn mốc hoàn thành task của B): viết rõ **giải pháp tách bàn giao Entity/Contract Interface + MSW Mock sớm cuối Day 1–2**, dùng mock/seed tạm trước khi nối thật ở Day 3–4.
   - Ghi rõ **⚠️ Cảnh báo thành viên tải nặng** và phân công ai hỗ trợ từ Day 3 nếu cần.

---

### KHỐI 7 — Lịch Làm Việc 5 Ngày (`Day 1 → Day 5`), Checkpoint 48h & Cảnh Báo Overload
1. **Bảng Lịch 5 ngày theo từng thành viên:** `Người | Day 1 | Day 2 | Day 3 | Day 4 | Day 5`
   - **Luật Day 5:** Day 5 **CHỈ** dành cho tích hợp End-to-End, chạy ca cạnh tranh/concurrency và sửa lỗi — **CẤM bắt đầu feature/module mới vào Day 5**.
2. **Các mốc nhóm bắt buộc (Day 1 → Day 5) & Checkpoint 48h chống "gánh team":**
   - **Cuối Day 1:** Chốt 100% DTO/OpenAPI Contract + Migration Owner merge migration nền tảng (nếu tuần có bảng mới).
   - **Cuối Day 2 (Checkpoint 48h — BẮT BUỘC):** Mọi thành viên phải mở **Draft PR** (có DTO/Schema + khung Service/Page + CI build xanh). Ai chưa có Draft PR sau 48h → họp gỡ kẹt 10 phút hoặc tái phân công ngay lập tức!
   - **Cuối Day 3:** FE tắt MSW Mock, nối BE thật cho luồng chính (Golden Path).
   - **Cuối Day 4:** Merge toàn bộ PR tính năng vào nhánh tích hợp, đóng băng tính năng (Feature Freeze).
   - **Day 5:** Chạy `W#-T_Last` (tích hợp + E2E + concurrency) & Demo sống (live demo phần mềm chạy thật, không demo slide).
3. **Cảnh báo Overload & Cut-list (nếu tổng người-ngày vượt năng lực nhóm):**
   - Xếp hạng cắt giảm động tại mốc Day 3 theo 3 tầng:
     - **P0 (Bắt buộc giữ — Golden Path):** Luồng nghiệp vụ lõi từ đầu đến cuối + bảo mật + transaction an toàn.
     - **P1 (Giữ nếu kịp Day 3):** Bộ lọc nâng cao, xuất báo cáo phụ, thông báo bổ sung.
     - **P2 (Cắt đầu tiên dời sang tuần sau nếu vỡ tiến độ):** Tiện ích phụ, tối ưu giao diện thứ yếu.

---

### KHỐI 8 — Task Tích Hợp & Nghiệm Thu Cuối Tuần (`W#-T_Last`), Câu Giao Việc Ngắn & Roadmap
1. **Task Tích hợp `W#-T_Last`** (cũng đủ cấu trúc `X.0 → X.G` cho người điều phối tích hợp):
   - **Luồng Demo End-to-End bắt buộc** (đánh số từng bước `1 → 9` đi qua dữ liệu thật từ đầu đến cuối).
   - **Bảng Checklist Nghiệm thu Tổng hợp (15–26 tình huống):** `# | Tình huống (kể cả concurrency, idempotency, IDOR, rollback, token bị khóa) | Kết quả bắt buộc | Người kiểm tra chính`.
   - **Hồ sơ bàn giao cuối tuần (`- [ ]`)**: build & CI xanh, không trùng route, bộ collection/test chạy được, không làm hỏng luồng tuần trước (regression pass), liệt kê trung thực phần chưa làm.
2. **Câu Giao việc Ngắn cho Từng Người (2 dòng/người):** Tóm tắt gọn (Mã task + phạm vi chính + mốc Draft PR Day 2) để trưởng nhóm copy dán thẳng vào nhóm chat.
3. **Điểm kết thúc của Tuần N & Roadmap Tuần tiếp theo** (mục tiêu tuần N+1, N+2... để cả nhóm thấy bức tranh tổng thể).

---

## CHẾ ĐỘ SOLO MODE — TỰ PLAN CHO BẢN THÂN LÀM (`docs/plans/Solo_Plan_SprintN.md`)

> **Khi nào dùng:** Khi bạn tự làm đồ án/sản phẩm cá nhân 1 mình (hoặc muốn tự lập lộ trình ngắn gọn cho riêng mình), kích hoạt bằng `/ooad-sdlc sprint-plan solo`. Giữ nguyên 100% độ chặt kỹ thuật (khớp ERD, Transaction/Locking, Idempotency, 4 states UI, Playwright E2E), nhưng **cắt bỏ toàn bộ thủ tục quản lý nhóm**.

### 1. Loại bỏ Overhead Nhóm (Zero-Ceremony)
- **KHÔNG viết:** Bảng phân công nhiều người, Bảng hợp đồng bàn giao giữa A–B, Checkpoint 48h họp nhóm, Câu giao việc ngắn.
- **Thay thế:** Một nguồn chân lý duy nhất `docs/plans/Solo_Plan_SprintN.md` gọn sắc, nhìn vào là code được ngay.

### 2. Header Solo, Timebox Thực tế & Parking Lot Chống Scope Creep
- **Khóa Nguồn Chân Lý & Tech Stack:** Ghi rõ `ERD.mmd`, `RDM.mmd`, `API_CONTRACT.md`, `StateMachines.mmd`, Stack BE + FE + DB đang dùng (đa ngôn ngữ, tuân thủ 1-1 `PH1..PHn`).
- **Quỹ thời gian thực tế (`Timebox`):**
  - Tính đúng số giờ rảnh thực tế của bản thân trong tuần (VD: `2.5 giờ/tối × 5 ngày + 8 giờ cuối tuần = ~20 giờ`), **trừ đi 20% buffer (~4 giờ)** cho debug/deploy → chỉ lên lịch tối đa **16 giờ công việc**.
  - Ghi rõ **Scope Sprint N** (đủ MVP demo) vs **Ngoài Scope Sprint N**.
- **Bảng `Parking Lot` (Bẫy hay gặp khi làm 1 mình):**
  - Khi đang code giữa chừng mà nảy ra ý tưởng hay (VD: "thêm dark mode", "thêm AI gợi ý", "tối ưu cache Redis") → **ghi thẳng vào bảng `Parking Lot` và quay lại làm nốt Slice hiện tại**. Cấm tuyệt đối rẽ ngang khi Slice đang mở chưa pass test!

### 3. Hàng đợi Vertical Slice (`S#-01..S#-0k`) — Chạy trọn từ DB lên UI mỗi ngày
- Xếp các lát cắt dọc theo thứ tự **Phụ thuộc FK (Cấp 0 → N) × Giá trị Demo sớm nhất**.
- **Kích thước chuẩn:** Mỗi Solo Slice dài **0.5 – 1.5 ngày (~3–8 giờ)**, bắt buộc đi xuyên suốt từ đầu đến cuối trong 1 lượt:
  `Migration/Model → Service (Transaction/Lock/Guard) → API Route → FE Screen (4 states) → Playwright/Unit Test → Atomic Commit`
- **Cấm:** Code toàn bộ Backend 2–3 tuần rồi mới đụng Frontend (vì khi làm 1 mình rất dễ kiệt sức hoặc vỡ contract ở tuần cuối).

### 4. Cấu trúc Gọn Sắc Cho Từng Solo Slice (`S#-xx`)
Mỗi Slice giữ đúng các phần kỹ thuật cốt lõi (bỏ phần bàn giao cho người khác):
1. **Định danh, Timebox & Tags:** `S#-xx | UCk.y | Ước lượng: X giờ | Phụ thuộc: S#-yy | [Refs: ...] | [Sec: ...]`.
2. **ERD & Hợp đồng API rút gọn:** Các bảng/cột đụng tới, `Method + Endpoint + Request/Response JSON mẫu + Mã lỗi (400/403/404/409)`.
3. **Danh sách File BE + FE + Test cần sửa/tạo:** Đường dẫn chính xác theo kiến trúc `modules/`, `features/` và **file test bắt buộc** (`backend/.../*.test.*`, `tests/playwright/.../*.spec.ts`) để Pha 7 tự động tổng hợp.
4. **Playbook CÁCH CODE nhanh (BE + FE) & Pitfalls:**
   - *BE:* Pseudocode 5 bước (Validate/Auth3 lớp → Khóa DB tăng dần + State Guard → Tính toán `MoneyHelper`/Snapshot → `UPDATE ... WHERE` + Audit/Outbox → Commit → Post-commit side effect).
   - *FE:* Query/Mutation hook + Schema validate + 4 trạng thái (`Loading/Empty/Error/Success`) + Disable chống double-click + `invalidateQueries`.
   - *Pitfalls:* 2–3 bẫy chết người đặc thù của đúng Slice này.
5. **Bộ Test Khóa Slice (`S#-xx-A01..A0n`) & Video Bằng Chứng:**
   - Ít nhất 1 Happy path + 1 Boundary/409 + 1 Shift-Left Security test theo `[Sec: ...]` + 1 Race/Idempotency (nếu là luồng tiền/kho).
   - **Chạy kiểm chứng bắt buộc ngay cuối mỗi Slice** *(Soft Hook `/dev-core test-code` nếu có, hoặc tự chạy Build + Unit/Int + Browser)*: xuất video Playwright/Chrome vào `tests/evidence/videos/feature/` cho màn mới/luồng tương tác UI, hoặc report log vào `tests/evidence/reports/` nếu thuần BE/CLI.
6. **Branch & Atomic Commit mẫu:** `feat/<scope>-s#-xx` → `feat(<scope>): ...`

### 5. Nhịp Làm Việc Cá Nhân & "Đồng đội Ảo" (`Build → Verify + Video → Self-Review → CI Sharding`)
1. **Nhịp 4 bước cho mỗi Slice:** `Code xong BE+FE → Chạy kiểm chứng + xuất Video/Report (Soft Hook /dev-core test-code) → Self-Review Diff Pass (hoặc Soft Hook /ponytail-review nếu có) → Commit sạch & gạch [x]`.
2. **Dùng công cụ làm "Đồng đội QA & Reviewer":**
   - Review code: chạy **Self-Review Diff Pass** *(hoặc Soft Hook `/ponytail-review` nếu môi trường có)* trước khi merge PR về `main` để bắt bug biên, code thừa và lỗ hổng bảo mật.
   - Kiểm thử diện rộng: đẩy PR lên GitHub để **CI Sharding (`e2e-api` + 5 shards `e2e-frontend` + `e2e-merge-report`)** chạy thay mình toàn bộ các phân hệ cũ (chống regression khi tự làm 1 mình).
3. **Cut-list Cá nhân chống Burnout (3 tầng `P0 / P1 / P2`):** Nếu tới ngày cuối tuần mà quỹ giờ cạn, cắt thẳng `P2` sang Sprint sau hoặc cho vào `Parking Lot`, giữ 100% `P0` chạy ổn định + xanh test.

---

## Cổng duyệt (Gate) & Bước tiếp theo
- **Tự rà soát trước khi trình duyệt:**
  - [ ] Đúng 100% Tech Stack BE/FE đã chốt ở Pha 4 (không lẫn cú pháp/đường dẫn của ngôn ngữ khác).
  - [ ] Khớp 1-1 với `RDM.mmd` (`ERD.mmd` / `GIAI_THICH_ENTITIES.md`), `StateMachines.mmd`, `API_CONTRACT.md` và `PH1..PHn`.
  - [ ] **Không có bất kỳ task nào bị cắt cụt `X.0 → X.G`** (đặc biệt các task cuối & `W#-T_Last`).
  - [ ] Đã có Ví dụ số chuẩn (Khối 5), Phá vòng phụ thuộc (Khối 6), Checkpoint 48h + Cut-list (Khối 7).
- Dừng lại chờ người dùng duyệt (`Accept`), sau đó triển khai từng task *(Soft Hook `/dev-core feature-build` nếu có, hoặc tự code theo Vertical Slice + Pure Core/Shell ≤ 250–300 dòng/file)*.
