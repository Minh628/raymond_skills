# TEMPLATES — PHA 5: SPRINT PLAN TASK SKELETON (`sprint-plan-task-skeleton`)

> **Chỉ nạp sau khi đã khóa Decision Lock ở `references/sprint-plan.md`** khi viết chi tiết Task (dùng cho cả Khối 4 Team Mode và bảng Polyglot Solo Mode).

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

---

### KHUNG MẪU CHUẨN (SKELETON TEMPLATE) CHO 1 TASK `W#-Tn` (ĐA NGÔN NGỮ — FULL-STACK BE + FE)

> **Hướng dẫn cho AI khi sinh `Plan_WeekN.md`:** Mọi task `W#-Tn` sinh ra phải đạt **đúng cấu trúc và độ chi tiết tương đương** khung mẫu dưới đây. Tự thay thế tên đường dẫn, đuôi file (`<ext>`) và API thư viện khớp 100% với Tech Stack dự án đã chọn ở Pha 4 (Node/NestJS, .NET, Spring Boot, Python FastAPI/Django, Go, Laravel và React/Next/Vue/Nuxt/Angular/SvelteKit/Flutter/RN).

````markdown
### Task W2-T3 — Chốt đơn, giữ tồn kho nguyên tử & Màn hình Xác nhận Đơn (`ConfirmOrder`)
> **`[Refs: UC4.4, UC4.4.1 | SCR-08 | RDM: orders, order_items, books, order_status_history | Seq: seq_PH4_UC4.4_TaoDonHang.puml]`** | **`[Sec: IDOR, RBAC, Race-Condition, Mass-Assignment, Idempotency]`**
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

- **Test Deliverables bắt buộc (đường dẫn file test + video):**
  - Pure Core / BE Integration & Concurrency Test: `backend/tests/orders/confirm_order.test.<ext>`
  - FE E2E & Video Evidence: `tests/playwright/frontend/phan_he_04/w2_t3_confirm_order.spec.ts` → `tests/evidence/videos/feature/<YYYYMMDD>_w2_t3_confirm_order.<webm|mp4>`
- **Nhánh Git & Commit mẫu:** `feature/w2-t3-confirm-order` | `feat(orders): implement atomic confirm order with stock locking and SCR-08 UI`
- **Điều kiện Đóng Task:** Đủ 100% file ở `3.A`; `InventoryContract` được bên `catalog` xác nhận; CI xanh (lint + boundary + test); báo cáo bảng `W2-T3-A01..A06` kèm trạng thái **`Pass / Fail / Blocked`** và bằng chứng (log test / video / screenshot).
````

