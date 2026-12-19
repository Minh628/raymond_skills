# `/dev-core plan` — Lập Kế Hoạch Thực Thi Cho Repo Có Sẵn / Không Cần OOAD

> **Độc lập 100% với `ooad-sdlc`:** Không yêu cầu `ERD/RDM/UC/Seq`. Lập kế hoạch trực tiếp từ **code thật** cho 4 kịch bản: **Bug-Bash / Stabilization**, **Feature còn thiếu (brownfield)**, **Team nhiều người**, hoặc **Solo**.
> **Độ chi tiết ngang `ooad-sdlc sprint-plan`:** Mọi Task Feature / Core / Refactor rủi ro **BẮT BUỘC đủ 8 tiểu mục `X.0 → X.G`** (không được nén thành 1–2 gạch đầu dòng). Đợt có **`≥ 6` task loại B** → **viết cuốn chiếu 2–3 lượt nối tiếp**, cấm cắt cụt task cuối!
> **Xuất mặc định:** Trả thẳng bản Plan ngay trong chat/artifact (giống `/plan`, **không tự ghi rác vào repo**). Chỉ lưu `docs/plans/PLAN_<slug>.md` khi user yêu cầu xuất file để gửi team.

---

## 0. Pre-Flight & Quét Code Thật (Bắt buộc trước khi viết Plan)

1. **Làm rõ (`deep-clarify` `targeted`):** Ưu tiên gọi `/deep-clarify` chế độ `targeted` để khóa:
   - Chế độ **Team** (`≥ 2` người + quỹ giờ + **1 Migration/Shared-File Owner**) hay **Solo** (giờ rảnh thực tế trừ 20% buffer).
   - Mục tiêu đợt: **Fix bug / Stabilization**, **Build feature thiếu**, **Refactor**, hay **hỗn hợp**.
   - Phạm vi `In-Scope` / `Out-of-Scope`, môi trường test (Unit/Integration/Playwright + Video UI), và danh sách yêu cầu ưu tiên.
   - *(Bỏ qua phỏng vấn chỉ khi user nói rõ `fast mode / tự quyết` — vẫn phải ghi rõ giả định ở đầu Plan.)*
2. **Định vị repo thật (Anti-Conflict & 0 Bịa Symbol):**
   - Dùng `graphify query`/`affected` (nếu có `graphify-out/`) hoặc `git grep -n` / `rg -n "<pattern>" .` (bắt cả chuỗi động HTML/CSS/route/config).
   - Liệt kê **đích danh** file dùng chung / điểm nóng dễ conflict (`Migration`, route tổng, schema/DTO dùng chung, `config/.env`, store toàn cục) và **tất cả caller bị tác động** (cấm ghi chung chung `"~N callers"` nếu chưa quét).
   - Chỉ đọc lát cắt `≤ 150 dòng` quanh điểm tác động; cấm đoán tên file, class, method hay cột DB khi chưa kiểm chứng.

---

## 1. Cấu Trúc Bản Plan (Team & Solo)

### 1.1 Phần Đầu Chung (Mọi Plan đều có)
- **Mục tiêu & Ranh giới đợt:** `In-Scope` | `Out-of-Scope` | Giả định (nếu có) | Nguồn code thật đã quét (files/endpoints/migrations).
- **Quy Ước Kỹ Thuật Đợt (bảng gọn, chỉ giữ mục liên quan repo):**
  1. `ActorContext` lấy từ JWT/DB (cấm tin ID/role/giá từ client); check quyền & trạng thái khóa ở server.
  2. Tiền dùng `Decimal`/integer minor-units (cấm `float`); thời gian lưu UTC.
  3. Upload kiểm tra extension + dung lượng + magic bytes + quyền theo thư mục + `X-Content-Type-Options: nosniff`.
  4. Response dùng DTO sạch (0 raw ORM Entity); Error Envelope thống nhất `{ maLoi/code, thongDiep/message, details? }`.
  5. Ghi đa bảng dùng 1 DB Transaction; khóa bản ghi theo ID tăng dần nếu có race; **KHÔNG giữ DB transaction mở** khi gọi HTTP/AI/Email ngoài (bắt buộc có `timeout`).
  6. FE giữ đủ 4 trạng thái (`loading/empty/error/success`), chặn double-click khi submit, cấm chỉ guard ở UI.
- **Cut-list `P0 / P1 / P2`:**
  - `P0 (Blocker)`: Chết luồng chính, sai tiền/kho/bảo mật, không demo được → giữ 100%.
  - `P1 (Major)`: Nghiệp vụ phụ, lỗi UI nặng, timeout/fallback thiếu → làm nếu kịp.
  - `P2 (Minor)`: Chỉnh nhỏ, text/spacing, nợ kỹ thuật không gấp → cắt trước khi hết giờ.
- **Ví Dụ Số Chuẩn (bắt buộc nếu đợt chạm tiền/tồn kho/lịch/mốc biên):** Bảng 2–4 ca dễ nhầm: `Kịch bản | Input | Công thức/Mốc biên | Kết quả bắt buộc (BE = FE)`.

### 1.2 Team Mode (≥ 2 người)
- **Bảng phân công & Chống conflict Git:** `Người | Mảng/Module | File/Route sở hữu | Task | Phụ thuộc | Ngày`.
- **Luật sở hữu cứng:**
  - Gom các task **đụng chung 1 file/module cho cùng 1 người** (tránh 2 người sửa chung file rồi conflict).
  - Chỉ định **1 người duy nhất giữ file nền** (`Migration`, route tổng, config chung, contract dùng chung).
- **Nhịp phối hợp & Phá vòng phụ thuộc:** Chốt contract/blocker Day 1 (FE dùng mock nếu BE chưa xong) → **Checkpoint 48h** (mở Draft PR build xanh để gỡ kẹt sớm) → Đóng băng tính năng mới ngày cuối → Task tích hợp cuối (`T_Last`) + Regression E2E demo.
- **Câu giao việc:** 2 dòng/người (nhiệm vụ chính + nhánh git + điều kiện xong).

### 1.3 Solo Mode
- Bỏ ceremony nhóm (phân công, checkpoint 48h).
- Có **Timebox** (giờ rảnh − 20% buffer), xếp hàng đợi Vertical Slice theo **`P0 → P1 → P2 × mở khóa demo sớm`** (mỗi task đi xuyên `DB/Core → Service/API → FE 4 states → Test + Video → Commit`).
- Có **`Parking Lot`**: ý tưởng nảy sinh giữa chừng ghi vào đây, cấm rẽ ngang khi task đang mở chưa xanh test.

---

## 2. Khung Thích Ứng Theo Loại Task (Chi tiết đúng cỡ)

### A. Task Bug / Stabilization / Fix nhỏ (Gọn 5–7 dòng)
```markdown
- **[BUG-01] [P0] <Tên lỗi ngắn>** — Owner: `<tên>` | Branch: `fix/bug-01-<slug>`
  - **Tái hiện:** <bước ngắn / endpoint / input gây lỗi>
  - **Root cause dự kiến & File sửa:** `<file:line>` (`<Symbol>`) (+ caller bị ảnh hưởng: `<...>`)
  - **Ràng buộc / `[Sec]`:** <không đổi contract / kiểm tra RBAC, race, tiền...>
  - **Verify:** <unit test / curl / Playwright E2E / Video UI ngắn>
  - **Lệnh bàn giao:** `/dev-core fast-fix` → `/dev-core test-code`
```

### B. Task Feature Còn Thiếu / Core / Refactor Rủi Ro (BẮT BUỘC Đủ `X.0 → X.G` Ngang `ooad-sdlc sprint-plan`)

Mỗi `TASK-0X` loại B **BẮT BUỘC** trình bày đủ 8 tiểu mục `X.0 → X.G` theo khung mẫu chuẩn dưới đây (tự thay tên đuôi file & API khớp stack repo thật):

````markdown
### TASK-0X `[P0|P1|P2]` — <Tên Task ngắn gọn>
> **`[Sec: IDOR/RBAC/Mass-Assignment/Race/Upload/Webhook/LLM...]`** *(bắt buộc nếu chạm vùng nhạy cảm)*
- **Owner:** `<Tên hoặc Solo>` | **Branch:** `feature|refactor/task-0x-<slug>` | **Ước lượng:** `<Xh>` | **Phụ thuộc:** `<TASK-.. hoặc Không>`

#### X.0 Phạm vi, Quy tắc Nghiệp vụ & Bảng API / Màn hình
- **Thành phần sở hữu:** `<module BE>` + `<module FE>` (tham khảo mẫu: `<file có sẵn nếu có>`)
- **Method / Hook chính cần tạo hoặc sửa:** BE: `...` | FE: `...`
- **Schema / Entity thay đổi (nếu có migration):** `<bảng>: <cột (kiểu, nullable, constraint)>`
- **Checklist Nghiệp vụ Chi tiết:**
  - [ ] <Quy tắc kiểm tra đầu vào / quyền / trạng thái>
  - [ ] <Invariant lõi: tiền, kho, atomic/lock, timeout, fallback...>
  - [ ] <FE 4 trạng thái: Loading / Empty / Error / Success + chống double-click>
- **Bảng API Endpoint & Màn hình (nếu có):**
  | Method | Endpoint / Route | Quyền | Ghi chú |
  |---|---|---|---|
  | `POST` | `/api/...` | `...` | `...` |

#### X.A Thành phần phải bàn giao (File Checklist Chi Tiết)
| Thao tác | Đường dẫn file chính xác (từ repo thật) | Thành phần (class/method/component/symbol) & thay đổi cụ thể |
|---|---|---|
| `[CREATE]` | `backend/.../<File>.<ext>` | Tạo `<Class>.<Method>()` (Core thuần `≤ 250 dòng`, 0 I/O). |
| `[MODIFY]` | `backend/.../<Existing>.<ext>` | Sửa `<Method>()`: bổ sung `<logic cụ thể>` (giữ nguyên `<caller>`). |
| `[DELETE]` | `frontend/.../<DeadFile>.<ext>` | Xóa `<file/symbol cũ>` sau khi chuyển caller sang `<file mới>`. |
| `[CREATE]` | `tests/playwright/.../<spec>.spec.ts` | E2E + Security Smoke + Video UI. |

#### X.B Hợp đồng DTO / Request-Response / Form Schema *(ghi rõ trường client CẤM gửi)*
| Tên DTO / Schema | Trường phải có / phải trả | Validation & Nguồn chuẩn (Server vs Client) |
|---|---|---|
| `<ReqDto>` | `fieldA: type`, `fieldB?: type` | `fieldA` bắt buộc... **CẤM client gửi:** `userId`, `price`, `status`, `role`... |
| `<ResDto>` | `id`, `...` | Toàn bộ tiền/trạng thái do server tính; 0 raw ORM Entity. |

#### X.C Hợp đồng từng Method / Service / Hook
| Method / Hook & Input | Output nghiệp vụ | Đọc / Ghi / Ranh giới Transaction, Lock & Quyền |
|---|---|---|
| `<Service.Method(actor, req)>` | `<ResDto>` | Kiểm quyền `<Policy/Role>`; đọc/khóa `<bảng>` trong 1 Tx (hoặc 0 mở Tx khi gọi HTTP ngoài, timeout `Xs`). |
| `<useFeatureHook()>` | `{ state, action }` | Chặn submit lặp khi `isPending`; `invalidateQueries` / refresh state sau thành công. |

#### X.D Trình tự Triển khai, CÁCH CODE (5–8 bước) & Pitfalls
1. **Core thuần túy + Unit test trước:** Viết `<CoreHelper>` (0 I/O) & test xanh.
2. **Backend / Adapter (Pseudocode lõi nếu có nhánh phức tạp/lock/tx):**
   ```text
   // 1. Validate biên + AuthZ
   // 2. Check tồn kho / state / idempotency / rate-limit
   // 3. Ghi DB nguyên tử (hoặc gọi HTTP timeout ngoài Tx)
   // 4. Map DTO sạch & trả về
   ```
3. **Nối Route / Config / Seeder (nếu có)** → chạy build & unit test BE.
4. **Frontend (API → Hook → UI 4 trạng thái → a11y/semantic locators)** → chạy build & unit test FE.
5. **⚠️ Pitfalls hay dính (PHẢI TRÁNH):**
   - *<Bẫy cụ thể từ code thật của repo, ví dụ: phân biệt `app.setPage` vs `paging.setPage`, seeder idempotent cho DB cũ, gộp dòng trùng ID...>*

#### X.E Ví dụ Contract (JSON Request / Response mẫu) *(khi có đổi hoặc thêm API)*
```json
// Request
{ "...": "..." }
```
```json
// Response 200/201
{ "...": "..." }
```

#### X.F Bảng Mã Lỗi *(khi có API mới hoặc đổi xử lý lỗi)*
| Mã lỗi (`code/maLoi`) | HTTP Status | Điều kiện xảy ra & `details` cần trả |
|---|---|---|
| `<ERR_CODE>` | `400 / 403 / 409 / 429` | `<Điều kiện cụ thể>` |

#### X.G Bảng Ca Kiểm Tra (`T0X-A01..A0n`), Test Deliverables & Đóng Task
| Mã ca | Kịch bản (Happy / Boundary / Error-409 / Concurrency / `[Sec]` / Rollback) | Kết quả bắt buộc quan sát được |
|---|---|---|
| `T0X-A01` | **Happy path:** ... | `200/201`, DB bền vững sau F5, 0 Console error. |
| `T0X-A02` | **Boundary / Error / 409:** ... | `400/409`, không ghi dở dang (rollback sạch). |
| `T0X-A03` | **`[Sec]` AuthZ / Injection / Upload:** ... | `403/400/429`, không lộ secret/stacktrace. |

- **Test Deliverables bắt buộc:**
  - Pure Core / BE Unit & Integration: `<đường dẫn file test BE>`
  - FE Unit / Playwright E2E + Video UI: `<đường dẫn file spec>` → `tests/evidence/videos/feature/<YYYYMMDD>_task0x_<slug>.webm`
- **Lệnh bàn giao:** `/dev-core feature-build` (hoặc `/dev-core refactor`) → `/dev-core test-code`
- **Điều kiện Đóng Task:** Đủ 100% file ở `X.A`, `≤ 250–300 dòng/file`, toàn bộ ca `T0X-A01..A0n` xanh + có link bằng chứng Video/Log.
````

---

## 3. Quality Gate & Cổng Duyệt
- [ ] Mọi đường dẫn file, symbol, method, caller, endpoint đều lấy từ code thật đã quét (0 bịa, 0 viết chung chung `"~N callers"`).
- [ ] Mọi task loại B có đủ **`X.0 → X.G`** (không cắt cụt task cuối; nếu `≥ 6` task phải viết cuốn chiếu 2–3 lượt).
- [ ] Team mode đã gom task theo chủ file, có 1 người giữ file nền/migration, không để 2 người đụng chung file nóng.
- [ ] Có đủ Quy ước kỹ thuật đợt, Cut-list `P0/P1/P2`, thẻ `[Sec]` cho vùng nhạy cảm, Ví dụ số chuẩn (nếu chạm tiền/kho/lịch) và **lệnh bàn giao** rõ trên từng task.
- [ ] Mặc định trả Plan trực tiếp (không tự tạo file rác trong repo trừ khi user yêu cầu).
- **DỪNG chờ `Accept`** trước khi bắt đầu sửa code qua `/dev-core fast-fix`, `/dev-core feature-build`, hoặc `/dev-core refactor` (kết thúc bằng `/dev-core test-code`).
