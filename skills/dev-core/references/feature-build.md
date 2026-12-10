# TRIỂN KHAI TÍNH NĂNG (`feature-build`)

> **Mục tiêu:** Triển khai trọn vẹn 1 tính năng / task (Backend, Frontend, Pipeline, CLI hoặc Fullstack — **100% đa ngôn ngữ/stack**), **tự thích ứng theo nguồn spec đang có trong repo**, viết ít code mới nhất (`ponytail.md`), giữ đúng ranh giới kiến trúc và vượt qua toàn bộ ca kiểm chứng.

---

## 1. Bước 1 — Nạp ngữ cảnh tự thích ứng & tiết kiệm token (`graphify-first`)

1. **Tự nhận diện nguồn Spec đang có trong repo (Progressive Disclosure — chỉ đọc đúng những gì repo thực sự dùng):**
   - **Trường hợp A — Dự án `ooad-sdlc` (có `docs/plans/Plan_WeekN.md` hoặc `Solo_Plan_SprintN.md`):**
     - Đọc đúng mục task `W#-Tn` / `S#-xx` và lấy danh sách mã trong thẻ **`[Refs: UCx.y | SCR-xx | RDM: ... | Seq: ...]`**.
     - Chỉ tra đúng đoạn `UCx.y` (`DAC_TA_USE_CASES.md`), đúng bảng trong `RDM.mmd` / `GIAI_THICH_ENTITIES.md`, đúng trạng thái trong `StateMachines.md`, đúng file `seq_PHk_UCx.y.puml`, đúng endpoint trong `API_CONTRACT.md` và đối chiếu thẩm mỹ/UX với `prototype/` (nếu làm FE) — tuyệt đối không đọc tràn lan cả 8 pha.
   - **Trường hợp B — Dự án `quick-ship` (có `docs/MINI_SPEC.md`):**
     - Đọc `docs/MINI_SPEC.md` (khóa phạm vi + phần *KHÔNG làm*) và đối chiếu `prototype/` (nếu có). Không đòi hỏi BFD/UC/RDM/API Contract.
   - **Trường hợp C — Dự án `ai-eval-lab` (có `docs/PIPELINE_SPEC.md`):**
     - Đọc `docs/PIPELINE_SPEC.md`, tập trung vào **I/O Contract (Schema)**, **DAG luồng dữ liệu**, **Guardrails / Kill-Switch** và Failure Modes. **Bỏ qua checklist RBAC và Frontend 4 trạng thái UI ở Mục 2.2–2.3 nếu dự án không có giao diện người dùng.**
   - **Trường hợp D — Không có file spec nào (Script, CLI, Tool nội bộ, Sửa nhanh):**
     - Không đòi hỏi viết spec giấy — code thẳng theo đúng yêu cầu người dùng, tuân thủ nghiêm `ponytail.md` + `graphify-first.md` + `security-standards.md`.
2. **Định vị mã nguồn theo `graphify-first.md`:**
   - Đã biết file/hàm cần sửa → dùng `rg -n` hoặc `Select-String`, chỉ đọc 50–150 dòng quanh vùng sửa.
   - Cần dò luồng xuyên nhiều file/caller → chạy `graphify query "<câu hỏi>" --budget 1500` hoặc đọc `graphify-out/GRAPH_REPORT.md` (**không đọc `graph.json`**).
3. **Đối chiếu Golden Reference (nếu repo đã có code):** Mở nhanh 1 module/feature mẫu chuẩn nhất trong repo để kế thừa 100% quy ước đặt tên, cấu trúc thư mục, chuẩn trả lỗi, auth middleware, ORM/query pattern và UI component có sẵn.
4. **Làm rõ điểm mơ hồ & Cổng duyệt thông minh (Smart Clarification + Smart Gate):**
   - **Nếu yêu cầu còn điểm mơ hồ** (chưa rõ hành vi biên, tích hợp dịch vụ ngoài/AI provider, thêm thư viện mới ngoài spec/ADRs) → **BẮT BUỘC gọi `ask_question`** (đa vòng nếu cần) và dừng chờ người dùng chốt; **cấm tự áp đặt** (VD: tự chọn OpenAI hay cài package lạ).
   - **Task nhỏ hoặc đã có spec (`W#-Tn` / `MINI_SPEC.md` / `PIPELINE_SPEC.md`) rõ ràng, 0 giả định ngầm** → **Code thẳng luôn**, không hỏi lặt vặt.
   - **Task lớn** (đụng ≥ 2 module, thay đổi schema DB/I/O Contract lớn, hoặc chưa chốt phạm vi) → Trình bày **Micro-Plan 5–8 dòng** rồi chờ người dùng duyệt:
     ```markdown
     - **Mục tiêu:** <1 câu>
     - **File dự kiến thêm/sửa:** <danh sách file + vai trò ngắn>
     - **Thay đổi DB / Contract / Guardrail:** <Không | Mô tả ngắn>
     - **Rủi ro / Caller / Tag bảo mật `[Sec: ...]`:** <caller ảnh hưởng & rủi ro bảo mật cần kiểm>
     - **Kế hoạch Test & Video (`test-code`):** <Unit/Int + Playwright/Chrome + đường dẫn video/report>
     ```
5. **Tra cứu Web có Mục tiêu (`search_web`):** Khi phải tích hợp SDK/API mới, gặp tính năng phiên bản mới của framework, hoặc xử lý lỗi lạ → gọi `search_web` kiểm tra tài liệu hiện hành thay vì đoán theo kiến thức cũ.

---

## 2. Bước 2 — Triển khai Code (`ponytail` + `security-standards`)

### 2.1. Nguyên tắc tối giản (`ponytail.md`)
- **Ít code mới nhất mà giải quyết trọn vẹn 100% yêu cầu:** Tái sử dụng helper, error handler, validator, HTTP client và UI component sẵn có của repo.
- **Cấm over-engineering:** Không tự chế abstraction, repository/wrapper thừa, config "để dành sau" hay tính năng ngoài spec. Nếu phải chọn đánh đổi tạm thời có giới hạn biết trước, gắn comment đúng chuẩn: `shortcut: <giới hạn>, <khi nào cần nâng cấp>`.
- **Comment tiếng Việt bắt buộc:** Giải thích *tại sao* (không lặp lại *làm gì*) cho mọi đoạn logic nghiệp vụ quan trọng: tính tiền/chiết khấu, chuyển trạng thái, khóa đồng thời, xử lý múi giờ, hoặc kiểm tra quyền đặc thù.

### 2.2. Checklist thực thi Backend / Core Engine (áp dụng mọi ngôn ngữ: TS/Node, Python, Go, Java, C#/.NET, PHP, Ruby...)
*(Với dự án `ai-eval-lab` / CLI / Script không có User/Auth: giữ chặt mục Validate đầu vào, Guardrails/Idempotency, Outbound Timeout, Không hardcode secret; bỏ qua mục AuthN/AuthZ RBAC nếu không áp dụng.)*
- [ ] **Đúng ranh giới module:** Code đúng trong thư mục module/feature của phân hệ; giao tiếp sang module khác **chỉ qua `contracts/` / interface công khai**, không chọc thẳng vào bảng DB hoặc file nội bộ của module khác.
- [ ] **Validate đầu vào tại tầng biên (Controller/Handler/Router):** Kiểm tra kiểu, giới hạn độ dài/min-max, enum hợp lệ; **allowlist field** đầu vào (chống Mass Assignment — không bao giờ bind thẳng `role`, `status`, `totalPrice`, `userId` từ body client).
- [ ] **Bảo mật 3 lớp (`security-standards.md`):**
  - *AuthN:* Đọc user từ token/session đã xác thực (không tin header giả mạo).
  - *AuthZ (RBAC + IDOR):* Kiểm tra vai trò **và quyền sở hữu tài nguyên** (`record.ownerId == currentUser.id`) trước khi xem/sửa/xóa.
  - *Trạng thái tài khoản:* Với thao tác nhạy cảm (đặt hàng, thanh toán, đổi quyền), xác minh tài khoản chưa bị khóa/thu hồi trên DB/cache.
- [ ] **State Machine Guard & Tính nguyên tử (Transaction/Locking):**
  - Xác thực chuyển trạng thái hợp lệ ở tầng domain/service; chuyển sai trả `409 Conflict` kèm mã lỗi rõ ràng.
  - Dùng transaction + khóa phù hợp (pessimistic `SELECT ... FOR UPDATE`, atomic conditional `UPDATE ... WHERE stock >= ?`, hoặc optimistic `version`) cho tranh chấp tồn kho/lịch/tiền.
  - **Không bao giờ giữ DB transaction mở khi gọi API bên ngoài** (thanh toán, email, AI, storage).
  - Với endpoint tạo giao dịch/callback dễ bị gửi lặp, hỗ trợ `Idempotency-Key` hoặc ràng buộc `UNIQUE`.
- [ ] **Hiệu năng Truy vấn & Outbound Resilience:** Chống lỗi **N+1 Query** (dùng batch load / `JOIN` / `WHERE IN`), bắt buộc giới hạn `pageSize` tối đa, và **luôn đặt `timeout` tường minh** (connect/read timeout) cho mọi lệnh gọi HTTP/gRPC/dịch vụ ngoài.
- [ ] **Không hardcode secret & Lỗi chuẩn hóa:** Đọc mọi key/credential từ `.env`; trả lỗi theo định dạng chung của repo (VD: `{ code, message, traceId }`), không lộ stack trace/SQL ra client; log có cấu trúc không ghi mật khẩu/token rõ.

### 2.3. Checklist thực thi Frontend (chỉ áp dụng khi tính năng có UI: React, Next.js, Vue, Nuxt, Angular, Svelte, Flutter...)
- [ ] **Đúng ranh giới feature:** Đặt UI, hooks/composables/stores, API calls và schema validation trong `features/<ten-phan-he>/`; tái sử dụng UI primitives ở `shared/` hoặc `components/`.
- [ ] **Khớp 100% API Contract & Type Safety:** Dùng đúng kiểu dữ liệu/DTO theo `docs/API_CONTRACT.md`; không tự bịa field hoặc hardcode URL API (đọc từ biến môi trường).
- [ ] **Đủ 4 trạng thái UI bắt buộc:** `Loading` (skeleton/spinner) — `Empty` (trạng thái rỗng có hành động gợi ý) — `Error` (thông báo thân thiện + nút thử lại) — `Success`.
- [ ] **Chống gửi trùng & đồng bộ dữ liệu:** Validate form bằng schema thư viện của repo; disable nút submit trong lúc đang gọi API (chống double-click); invalidate/refetch cache sau khi tạo/sửa/xóa thành công.
- [ ] **Trải nghiệm & A11y cơ bản:** Đồng bộ filter/search/page với URL query khi phù hợp; gán `label` / `aria-label` rõ cho input và button (vừa chuẩn A11y vừa giúp Playwright test bắt locator bền vững). Nếu cần dựng màn hình mới giàu thẩm mỹ, kết hợp skill `frontend-design`.

---

## 3. Bước 3 — Gọi `test-code` (Kiểm Chứng, Video Bằng Chứng & Security Smoke Check)

> **Bắt buộc:** Sau khi hoàn thành code tính năng, **nạp và thực thi trực tiếp quy trình [`references/test-code.md`](test-code.md)** (tuyệt đối không báo "xong" khi chưa có test thực thi xanh).

### 3.1. Chạy Build / Type-check / Lint / Test theo Stack
Chạy lệnh phù hợp với công nghệ thực tế của repo (tuyệt đối không đoán là "chắc chạy được"):

| Stack | Build / Type-check | Lint | Chạy Test liên quan |
|---|---|---|---|
| **JS / TS (Node/Web)** | `npm run build` / `tsc --noEmit` | `npm run lint` | `npm test -- <path>` / `npx vitest run <path>` |
| **Python** | `mypy .` / `pyright` | `ruff check .` | `pytest <path> -q` |
| **Go** | `go build ./...` | `golangci-lint run` | `go test -race ./<pkg>/... -v` |
| **Rust** | `cargo check --all-targets` | `cargo clippy -- -D warnings` | `cargo test` / `cargo nextest run` |
| **Java / Kotlin** | `mvn test-compile` / `./gradlew compileJava` | `checkstyle` / `spotlessCheck` / `detekt` | `mvn test -Dtest=<Cls>` / `./gradlew test --tests <Cls>` |
| **C# / .NET** | `dotnet build` | `dotnet format --verify-no-changes` | `dotnet test --filter <Name>` |
| **PHP / Laravel** | `composer dump-autoload` | `./vendor/bin/pint --test` | `php artisan test --filter=<Name>` |
| **C / C++** | `cmake --build build` / `g++ -std=c++17 -Wall -Wextra` | `clang-tidy` / `cppcheck` | `ctest --test-dir build --output-on-failure` |
| **Flutter / Dart** | `flutter build` / `dart analyze` | `flutter analyze` | `flutter test <path>` |

### 3.2. Viết Test Khóa Tính Năng, Video & Security Smoke Check (Theo `test-code.md`)
- **Lưu file test đúng chuẩn phân hệ** (Unit/Integration trong module + E2E trong `tests/playwright/...`) để Pha 7 tự động tổng hợp vào `docs/TEST_INVENTORY.md`.
- **Phủ tối thiểu:** 1 Happy Path + 1 Error/Boundary Path (`400`/`403`/`409`) + 1 Test khóa logic phức tạp (tính tiền, state machine, concurrency, parser).
- **Smart Video Evidence:**
  - Nếu tính năng có **UI / Fullstack Web** → **Bắt buộc chạy trên trình duyệt thật** bằng **Playwright** (`recordVideo` + `trace`) hoặc **Chrome DevTools MCP** (`screencast_start`/`stop`) kiểm đủ 4 trạng thái UI + 0 lỗi Console/Network 5xx và lưu video vào `tests/evidence/videos/feature/<YYYYMMDD>_<slug>.<webm|mp4>`.
  - Nếu tính năng **thuần Backend API / CLI / Pipeline** → chạy automated test + lưu log/HTML report vào `tests/evidence/reports/`.
- **Shift-Left Security Smoke Check (`security-hunt`):** Nếu task có tag `[Sec: ...]` hoặc đụng Auth/IDOR/Tiền/Kho/Upload/Webhook → chạy test kiểm chứng IDOR, RBAC, Mass Assignment ngay trong bộ test của task.

### 3.3. Đồng bộ có chọn lọc (Không làm thừa)
- Chỉ chạy `graphify update .` khi có **thêm/xóa file** hoặc **đổi chữ ký hàm/class công khai**.
- Chỉ cập nhật `docs/API_CONTRACT.md` hoặc `README.md` khi có **thêm/đổi endpoint, biến môi trường mới, hoặc đổi cấu trúc thư mục** (không sửa `README.md` vô ích).

---

## 4. Chuẩn báo cáo kết thúc lượt (Bắt buộc)

1. **Không in lại toàn bộ file code vào chat** — mọi chỉnh sửa thực hiện qua tool; trong chat chỉ trả **tóm tắt ngắn + diff trọng tâm** (kèm link file code, file test và link video/report trong `tests/evidence/`).
2. **Chốt 1–2 dòng cuối theo `ponytail.md`:**
   - Đã chạy kiểm chứng gì qua `test-code` (Pass/Fail trung thực + link bằng chứng).
   - Phần nào đã bỏ qua / chưa kiểm tra và rủi ro cần lưu ý (nếu có).
