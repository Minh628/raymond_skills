# PHA 7: TỔNG HỢP TEST PHA 6, KẾ HOẠCH VIDEO KIỂM THỬ, PLAYWRIGHT E2E, `security-hunt` & UAT (`test-verify`)

> **Mục tiêu:** Không làm lại từ con số 0 ở tuần cuối! Pha 7 bắt đầu bằng **tổng hợp & kiểm toán toàn bộ file test nhóm/solo đã viết xuyên suốt Pha 6 (`TEST_INVENTORY.md`)**, **phỏng vấn lập Kế hoạch Bộ Video Kiểm thử Tổng hợp (`Video_Test_Plan.md` — VD 10–20 video kịch bản)**, lấp lỗ hổng bằng **Playwright E2E / Chrome DevTools + State Machine Boundary + Concurrency/Idempotency**, chạy **Active Security Hunt qua `/security-hunt`**, và chốt **UAT + Bug Triage** (**100% đa ngôn ngữ/stack**).

---

## 0. Bước 0 — Tổng Hợp Test Từ Pha 6 (`docs/TEST_INVENTORY.md`) & Phỏng Vấn Kế Hoạch Video

### 0.1. Kiểm kê & Tổng hợp File Test Đã Có (Test Inventory Rollup)
Trước khi viết thêm bất kỳ file test nào, quét toàn bộ repo (`backend/`, `frontend/`, `tests/`, `tests/evidence/`) để tổng hợp những gì nhóm/solo đã làm trong Pha 6 *(từ Soft Hook `/dev-core test-code` hoặc tự test)*, đối chiếu ngược 1-1 với `DAC_TA_USE_CASES.md`, `StateMachines.mmd` & `STATE_MACHINES.md`, `UI_SPEC.md` và xuất **`docs/TEST_INVENTORY.md`**:

| Phân hệ (`PHk`) | Use Case / Màn hình (`UC` / `SCR`) | Unit/Int Test đã có | E2E / Browser Test đã có | Video Pha 6 đã có (`tests/evidence/`) | Lỗ hổng còn thiếu cần bù ở Pha 7 |
|---|---|---|---|---|---|
| `PH1` | `UC1.1..UC1.x` / `SCR-01..` | `<đường dẫn + số test>` | `<đường dẫn>` | `<file hoặc Chưa có>` | `<VD: Thiếu test Locked User 403>` |

### 0.2. `Web Search First` + Deep Interview Chốt Kế Hoạch Bộ Video Kiểm Thử (`docs/plans/Video_Test_Plan.md`)
1. **Tra cứu web (`search_web`):** Kiểm tra phiên bản/best practice mới nhất của Playwright (hoặc Maestro/framework test của stack) và danh sách OWASP API Top 10 / CVE hiện hành cho stack dự án; ghi ngày tra cứu vào `docs/TEST_PLAN.md`.
2. **Bắt buộc gọi `ask_question` đa vòng** (không tự ấn định quy mô!) để chốt với người dùng:
   - **Quy mô bộ Video Kiểm thử tổng hợp:** Gói gọn (*8–10 video Golden Paths*), Gói tiêu chuẩn (*10–20 video phủ đủ `PH1..PHn` + phân quyền RBAC/IDOR + ngoại lệ/cạnh tranh*), hay Gói tùy chỉnh theo số phân hệ thực tế?
   - **Công cụ & Chất lượng quay:** Playwright (`recordVideo` + `slowMo: 300`, viewport `1440×900`) và/hoặc Chrome DevTools MCP (`screencast_start`/`stop`); có cần xuất kèm ảnh gắn badge Chương 7 (`capture_ucs.mjs`) không?
   - **Phạm vi Security Hunt (`/security-hunt`):** Chỉ chạy OWASP Quick Audit hay chạy đầy đủ 6 bước `security-hunt` trên `localhost`/staging được cấp phép (kèm 7-Question Validation Gate)?
   - **Môi trường chạy & Dữ liệu seed:** Local Docker hay Staging URL, danh sách tài khoản test.
3. **Cổng Khóa Quyết Định (Decision Lock):** Trình bày **Bảng Kế Hoạch Bộ Video (`docs/plans/Video_Test_Plan.md`)** gồm mã `V01..VN` (VD `V01_PH1_Auth_RBAC`, `V02_PH2_Catalog_Search` ... `V15_PH6_Return_Refund` — nêu rõ Actor, Kịch bản, File `.spec.ts` nguồn, Trạng thái tái sử dụng từ Pha 6 hay viết mới) → **DỪNG chờ người dùng duyệt (`Accept`)** rồi mới viết test bù và chạy quay hàng loạt *(trừ khi user gõ `fast mode`)*.

### 0.3. Đầu ra Mục lục Video Chuẩn (`docs/evidence/VIDEO_INDEX.md`)
Sau khi chạy toàn bộ kịch bản trong `Video_Test_Plan.md`, gom video thành phẩm đặt tên sạch vào `tests/evidence/videos/suite/` (`V01_<slug>.webm/.mp4` ... `VN_<slug>.webm/.mp4`) và xuất file **`docs/evidence/VIDEO_INDEX.md`** ánh xạ `Mã Video | Phân hệ | UC/SCR | Kịch bản kiểm chứng | File spec nguồn | Đường dẫn video | Kết quả Pass/Fail` để phục vụ trực tiếp Pha 8 (Báo cáo & Dự phòng bảo vệ).

---

## 1. Bước 1 — Seed Data Idempotent (Chuẩn DB/ORM của dự án)

> **Nguyên tắc vàng:** Chạy lệnh seed **10 lần liên tiếp** trên cùng 1 DB phải cho kết quả y hệt nhau (dùng `UPSERT` / `ON CONFLICT DO NOTHING` / `findOrCreate`), **tuyệt đối không sinh trùng dữ liệu** và không phá vỡ dữ liệu test đang dùng.

Kiểm tra/bổ sung đủ dữ liệu mẫu thực tế, sạch đẹp để phục vụ **cả test tự động lẫn demo**:
- **Đủ tài khoản cho mọi vai trò (Role):** Admin, Nhân viên/Quản lý, Khách hàng bình thường (User A & User B để test IDOR chéo), và **Khách hàng bị khóa/vô hiệu hóa** (ghi rõ thông tin đăng nhập dev trong `SETUP.md`, không dùng mật khẩu thật của cá nhân).
- **Đúng thứ tự phụ thuộc khóa ngoại (FK):** Danh mục → Sản phẩm/Tài nguyên (+ ảnh seed hợp lệ) → Kho/Lịch trống → Chính sách/Bảng giá đang hiệu lực → Mã khuyến mãi test → 2–3 giao dịch ở các trạng thái khác nhau (Mới tạo, Đã xác nhận, Đang xử lý, Hoàn tất) để test chuyển trạng thái, đối soát và báo cáo.

---

## 2. Bước 2 — Kế hoạch Kiểm thử theo Tháp Test (`docs/TEST_PLAN.md` gọn)

Bám trực tiếp **Acceptance Criteria (AC)** trong `docs/diagrams/usecases/DAC_TA_USE_CASES.md` và biểu đồ trong `docs/diagrams/erd/StateMachines.mmd` — chỉ đầu tư vào các ca kiểm thử mang lại giá trị cao nhất:

1. **Playwright E2E (4–6 Golden Paths sống còn):**
   - Đăng nhập & phân quyền theo từng Role (kèm chặn route ngoài quyền).
   - Luồng tìm kiếm / lọc / xem chi tiết.
   - Luồng giao dịch lõi (Tạo đơn / Đặt lịch / Giỏ hàng → F5 xác nhận bền vững).
   - Luồng thanh toán / webhook sandbox (hoặc mô phỏng hợp lệ).
   - Luồng quản trị CRUD của Admin/Nhân viên & luồng hậu kỳ (Nhận/Trả, Đối soát, Hủy).
2. **State Machine Boundary Tests (Bắt buộc — Backend Integration):**
   - Bắn trực tiếp các cú chuyển trạng thái **CẤM** theo `StateMachines.mmd` (VD: bàn giao đơn chưa thanh toán, hoàn tất đơn khi còn tranh chấp, hủy đơn đã bàn giao/đã hoàn tất).
   - **Kỳ vọng:** Backend bắt buộc từ chối bằng `409 Conflict` (hoặc mã lỗi domain đã chốt) và **không thay đổi trạng thái trong DB**.
3. **Concurrency, Idempotency & Edge Cases (Backend Integration — mọi ngôn ngữ):**
   - **Race Condition:** Bắn đồng thời ≥ 2–5 request (`Promise.all` / `asyncio.gather` / goroutines / `Task.WhenAll` / `CompletableFuture.allOf`) đặt cùng 1 đơn vị tồn kho/slot cuối cùng → **đúng 1 request thành công (`200/201`), các request còn lại nhận `409 Conflict`**, tồn kho không bao giờ âm.
   - **Idempotency:** Gửi lặp webhook thanh toán / hoàn tiền / tạo đơn với cùng `Idempotency-Key` hoặc `transactionId` 2–3 lần → hệ thống trả kết quả nhất quán, **không cộng/trừ tiền hay sinh đơn 2 lần**.
   - **Snapshot / Đổi giá giữa chừng:** Sửa giá/chính sách sau khi đơn đã tạo → đơn cũ giữ nguyên snapshot giá cũ; đơn mới áp giá mới.
   - **Hết hạn (Expiration / Timeout):** Test bằng **đồng hồ giả lập (Fake Clock / TimeProvider / `freezegun` / `vi.useFakeTimers`)** hoặc gọi thẳng service xử lý hết hạn — **cấm dùng `sleep` chờ job thật**.

### 2.1. Integration Test với DB Thật (`Testcontainers`) & Contract Testing Đa Ngôn Ngữ
- **DB Thật thay vì In-Memory giả lập:** Dùng Docker / **`Testcontainers`** (hỗ trợ sẵn cho Java, .NET, Go, Node/TS, Python, Rust) để chạy Integration Test trên đúng engine DB production (PostgreSQL/MySQL/SQL Server) — *SQLite in-memory không bắt được lỗi `FOR UPDATE`, Partial Unique Index, JSONB hay Deadlock!*
- **Kiểm tra Contract Drift (`docs/openapi.yaml` ↔ Code thật):** Dùng `schemathesis run docs/openapi.yaml --url=http://localhost:<PORT>` (chạy tự động cho **mọi ngôn ngữ Backend**) hoặc validator theo stack để phát hiện lệch status code / schema DTO.

---

## 3. Bước 3 — Tổ chức Playwright theo Phân hệ (`PH1..PHn`), CI Sharding & Auto-Screenshot

### 3.1 Cấu trúc thư mục Playwright chuẩn Dual-Project (Khớp 1-1 `PH1..PHn`)
Thay vì để file test rời rạc, chia chuẩn 2 project trong cùng 1 `playwright.config.ts` (chạy được cho **mọi ngôn ngữ BE & FE**):
```text
tests/playwright/
├── playwright.config.ts            # 2 projects: `backend` (API) & `frontend` (E2E) + `webServer` tự khởi động BE/FE
├── helpers/
│   ├── globalSetup.ts              # Seed data idempotent + sinh storageState theo từng Role
│   ├── auth.setup.ts               # Đăng nhập 1 lần → playwright/.auth/{admin,staff,customer}.json
│   └── apiClient.ts                # Helper gọi API tạo/dọn dữ liệu nền
├── backend/                        # Kiểm thử API sâu (nhẹ, chạy nhanh)
│   ├── rbac_comprehensive.spec.ts  # Quét toàn bộ ma trận quyền (401/403/IDOR)
│   ├── phan_he_01_<ten>/
│   │   ├── phan_he_01.spec.ts      # Happy path chuẩn của PH1
│   │   └── phan_he_01_deep.spec.ts # Negative, Boundary 409, Race, Idempotency của PH1
│   └── ... (đến phan_he_N)
├── frontend/                       # Kiểm thử E2E trình duyệt + quay video .webm
│   ├── phan_he_01_<ten>/
│   │   ├── phan_he_01.spec.ts
│   │   └── phan_he_01_deep.spec.ts
│   └── ... (đến phan_he_N)
├── run_all_playwright.mjs          # Runner hỗ trợ local (full) và CI (SHARD_INDEX / SHARD_TOTAL + blob merge)
└── capture_ucs.mjs                 # Script tự mở từng SCR-xx/UCk.y, gắn badge số 1..N & xuất manifest_ucs.json
```

### 3.2 Chiến lược GitHub Actions CI Sharding (Tối ưu tốc độ gấp 4–5×)
Với hệ thống lớn (VD: 10 phân hệ, 60–100+ spec), **KHÔNG chạy tuần tự 1 job duy nhất** (dễ tốn 25–40 phút). Tách thành **2 tầng chạy song song + 1 job gộp báo cáo**:
1. **Tầng 1 — Job `e2e-api` (chạy song song với E2E, hoặc gắn ở `shard=1` để tiết kiệm container):**
   - Chạy toàn bộ `npx playwright test --project=backend --reporter=list,blob` (nhanh, chỉ ~1–3 phút).
2. **Tầng 2 — Job `e2e-frontend` chia Matrix 5 Shards (10 phân hệ → 5 máy chạy đồng thời, mỗi máy ~2 phân hệ):**
   - Dùng `strategy.matrix.shard: [1, 2, 3, 4, 5]`, mỗi runner dựng container DB độc lập + `globalSetup` seed sạch → **0% xung đột dữ liệu giữa các shard!**
   - Chạy `npx playwright test --project=frontend --shard=${{ matrix.shard }}/5 --reporter=list,blob` (bật `workers: 1` trong mỗi shard nếu các test trong cùng phân hệ có thứ tự phụ thuộc DB; bật `fullyParallel: true` nếu test cô lập dữ liệu hoàn toàn bằng UUID/tenant riêng).
   - Upload artifact `blob-report-shard-${{ matrix.shard }}` (và trên CI hằng ngày chỉ upload video fail trong `test-results/` để tiết kiệm dung lượng GitHub Actions).
3. **Tầng 3 — Job `e2e-merge-report` (`needs: [e2e-api, e2e-frontend]`, `if: always()`):**
   - Tải toàn bộ blob `.zip` của Backend + 5 Shards Frontend về 1 thư mục chung, chạy `npx playwright merge-reports --reporter=html ./all-blob-reports` → xuất **1 bản `playwright-report/index.html` duy nhất hợp nhất toàn bộ 10 phân hệ**.

> **Tách 2 Profile Cấu Hình Video (Local Suite vs CI Hằng Ngày):**
> - **Quay bộ Video thành phẩm `V01..VN` (Local / Release Suite):** `headless: false`, `slowMo: 300–500`, **`video: 'on'`** (giữ cả video PASS để nộp/bảo vệ), đổi tên gom thành phẩm vào `tests/evidence/videos/suite/` (`V01_<slug>.webm`).
> - **CI Sharding chạy hằng ngày:** `headless: true`, `slowMo: 0`, `retries: 1`, `trace: 'on-first-retry'`, **`video: 'retain-on-failure'`** (chỉ giữ video khi Fail tại `test-results/` để nhẹ CI), cache `node_modules` + trình duyệt Playwright (`~/.cache/ms-playwright`).

### 3.3 Bộ 4 Thực hành Playwright 2025–2026 (Chống Flaky Test)
- Cài đặt & sinh nhanh test: `npm init playwright@latest` (hoặc `pytest-playwright` nếu dự án dùng Python) | `npx playwright codegen http://localhost:<PORT>`.
- **1. Tái sử dụng phiên đăng nhập bằng `storageState` theo Role:** Đăng nhập 1 lần ở `auth.setup.ts` → lưu `playwright/.auth/{admin,staff,customer}.json` (thêm `playwright/.auth/`, `playwright-report/`, `test-results/` vào `.gitignore`).
- **2. API Seeding & Cleanup qua `request` fixture:** Tạo/dọn dữ liệu nền bằng API trước/sau test (nhanh gấp 10× thao tác UI) và dùng UUID/timestamp để test chạy độc lập.
- **3. Page Object Model (POM) mỏng + Custom Fixtures:** Gom thao tác lặp (login, form, modal) vào POM gọn, inject qua `base.extend`, giữ toàn bộ `expect(...)` ở file `.spec.ts`; chỉ dùng **Semantic Locators** (`getByRole`, `getByLabel`, `getByText`, `getByTestId`) — **cấm selector CSS mong manh** kiểu `.box > div:nth-child(3)`.
- **4. Chống Flaky & Bật Trace Viewer:** Cấm `waitForTimeout()` để chờ API — dùng **Web-First Assertions** (`await expect(locator).toBeVisible()`, `toHaveURL()`) hoặc `waitForResponse()`. Bật `trace: 'on-first-retry'`, `screenshot: 'only-on-failure'` (kèm `video: 'on'` khi chạy profile quay `V01..VN` hoặc `video: 'retain-on-failure'` trên CI hằng ngày); khi Fail mở Trace Viewer: `npx playwright show-trace test-results/<case>/trace.zip` hoặc `npx playwright show-report`.

```typescript
// tests/playwright/helpers/auth.setup.ts — Chạy 1 lần để lưu phiên đăng nhập theo từng vai trò
import { test as setup, expect } from '@playwright/test';

setup('đăng nhập vai trò nhân viên', async ({ page }) => {
  await page.goto('/login');
  await page.getByLabel('Email').fill(process.env.E2E_STAFF_EMAIL!);
  await page.getByLabel('Mật khẩu').fill(process.env.E2E_STAFF_PASS!);
  await page.getByRole('button', { name: 'Đăng nhập' }).click();
  await expect(page).toHaveURL(/\/(staff|dashboard)/);
  await page.context().storageState({ path: 'playwright/.auth/staff.json' });
});
```

```typescript
// tests/playwright/helpers/fixtures.ts — POM mỏng kết hợp Custom Fixture
import { test as base, expect, Page } from '@playwright/test';

class OrderPage {
  constructor(private readonly page: Page) {}
  async goto() { await this.page.goto('/orders'); }
  async cancelFirstOrder() {
    await this.page.getByRole('button', { name: 'Hủy đơn' }).first().click();
    await this.page.getByRole('button', { name: 'Xác nhận' }).click();
  }
}

export const test = base.extend<{ orderPage: OrderPage }>({
  orderPage: async ({ page }, use) => { await use(new OrderPage(page)); },
});
export { expect };
```

### 3.4 Tự động Chụp Màn hình Gắn Badge Số & Xuất Manifest (`capture_ucs.mjs`)
> **Mục đích:** Tự động hóa 100% ảnh minh chứng cho Báo cáo Chương 7 (Thiết kế Giao diện) mà không phải chụp tay rồi ngồi vẽ số bằng Paint/Word!

Nguyên lý triển khai `capture_ucs.mjs` (viewport chuẩn `1440×900`):
1. Điều hướng tới từng màn hình `SCR-xx` / `UCk.y` (đã login sẵn bằng đúng Role tương ứng).
2. Với danh sách locator đã chọn lọc (`specs`), đọc `boundingBox()` thực tế của từng thành phần đang hiển thị trên viewport.
3. **Inject DOM Badge số tròn đỏ (`1, 2, 3...`, `data-ooad-badge="1"`)** kèm thuật toán **né chồng lấn tọa độ** (kiểm tra khoảng cách Euclid `< 25px` với các badge đã đặt, tự dịch chuyển gọn trong khung `1440×900`).
4. Chụp ảnh PNG lưu vào `docs/screenshots_uc/UC<k>_<y>.png`, xóa badge sạch sau khi chụp.
5. Ghi file **`docs/screenshots_uc/manifest_ucs.json`** ánh xạ 1-1 giữa **tên file ảnh** và **danh sách thành phần (`stt, name, type, meaning, domain, defaultVal, note`)** → bàn giao thẳng cho Pipeline dựng & kiểm toán Chương 7 ở Pha 8 (`release-defense.md`).

### 3.5. Thích ứng Kiểm thử E2E khi Dự án KHÔNG phải Web
- **Mobile (Flutter / React Native / Native):** Dùng **`Maestro`** (kịch bản YAML ngắn gọn, hỗ trợ chụp screenshot tự động theo flow) hoặc `flutter test integration_test` / `Detox`.
- **CLI / Thuật toán / C++ / Rust / Python Engine:** Dùng **Golden File / Snapshot I/O Tests** — chạy binary với bộ `tests/fixtures/input_*.txt` → khẳng định khớp `stdout`, tệp xuất (`.csv`/`.json`/`.html`), mã thoát `exit code` và ngưỡng thời gian/bộ nhớ (kèm ASan/UBSan nếu là C/C++).

---

## 4. Bước 4 — Security Audit & Active Security Hunt (OWASP + `/security-hunt`)

### 4.1. OWASP API Top 10 / ASVS Quick Audit (8 điểm chốt chặn bắt buộc)
*(Luôn dùng `search_web` đối chiếu phiên bản OWASP & CVE mới nhất của stack đang chạy.)*

Rà soát đủ **8 điểm chốt chặn** trước khi đóng Sprint (đều phải có bằng chứng kiểm tra thực tế):

- [ ] **API1 — BOLA / IDOR (Ownership):** User A thay ID trong URL/payload để xem, sửa, hủy dữ liệu của User B → bắt buộc trả `403` hoặc `404`.
- [ ] **API2 — Broken Authentication & Locked User:** Token hết hạn/đã đăng xuất bị từ chối `401`; **User bị khóa cầm JWT cũ** gọi thao tác tạo giao dịch → BE check DB/cache và chặn ngay.
- [ ] **API3 — BOPLA / Mass Assignment:** Response GET không rò rỉ field nội bộ (`passwordHash`, `secret`, `internalNote`); request POST/PUT gửi kèm `"role": "ADMIN"` hoặc `"price": 0` bị bỏ qua hoặc từ chối `400`.
- [ ] **API5 — BFLA / RBAC:** Khách hàng gọi thẳng endpoint của Nhân viên/Admin (qua `curl` hoặc tự gõ URL) → bị chặn `403` ở **cả BE lẫn FE**.
- [ ] **API6 — Resource Consumption & Upload Safety:** API danh sách có giới hạn `pageSize` tối đa (chống `limit=999999`); endpoint nhạy cảm (login/OTP/reset) có rate limit; upload file kiểm tra **dung lượng + MIME + magic bytes** (không tin mỗi đuôi `.jpg`).
- [ ] **API8 — Injection & Misconfiguration:** 100% query dùng ORM/parameterized query (không nối chuỗi SQL); không render HTML chưa sanitize (chống XSS); lỗi trả về ở prod không lộ stack trace.
- [ ] **Secrets & Sensitive Logging:** Quét không có secret hardcode; log server không ghi mật khẩu rõ, token hay thông tin thẻ.
- [ ] **Dependency Vulnerability Audit (theo đúng stack):**
  - JS/TS: `npm audit --omit=dev` (hoặc `pnpm audit --prod`)
  - Python: `pip-audit`
  - Go: `govulncheck ./...`
  - Java: `mvn dependency-check:check` / `./gradlew dependencyCheckAnalyze`
  - C#/.NET: `dotnet list package --vulnerable`
  - PHP: `composer audit`
  - Rust: `cargo audit` | Ruby: `bundle-audit` | C/C++: `cppcheck` + bật `-fsanitize=address,undefined` trong test CI

### 4.2. Active Security Hunt Chuyên Sâu (Soft Hook `security-hunt` / Fallback Độc Lập)
Khi dự án có Auth đa vai trò, giao dịch tiền/kho, upload file, tích hợp LLM/RAG, hoặc chuẩn bị lên staging/production:
1. **Nếu môi trường có skill `security-hunt` → kích hoạt chế độ `Full Authorized Hunt`:**
   - Khóa cứng mục tiêu In-Scope (`http://localhost:<PORT>` hoặc URL staging thuộc sở hữu dự án) theo quy trình Scope Lock của `security-hunt` và nạp chọn lọc 1–3 bề mặt phù hợp (`IDOR`, `Business Logic`, `Race Condition`, `File Upload`, `JWT`, `LLM/AI` hoặc theo framework).
   - **Nếu chạy độc lập (không có `security-hunt`):** Tự chạy kiểm thử PoC có mục tiêu theo 8 điểm chốt chặn OWASP ở mục 4.1 bằng `curl`/Playwright với tối thiểu 2 tài khoản A/B + 1 tài khoản khóa + 1 role thấp.
2. **Lọc báo động giả bắt buộc:** Mọi phát hiện báo cáo phải có PoC tái hiện deterministic (nếu dùng `security-hunt`, qua **7-Question Validation Gate**), không ghi lỗi lý thuyết suông và làm sạch token/PII khỏi bằng chứng.
3. **Đổ kết quả vào UAT & Vá gốc:** Mọi lỗ hổng đã xác thực ghi thẳng vào `docs/UAT_BUG_LOG.md` (gắn mức `P0/P1`), vá tận gốc kèm regression test + video bằng chứng *(Soft Hook `/dev-core fast-fix` nếu có, hoặc tự debug 4 bước)* rồi verify lại sạch 0 lỗi Critical/High.

---

## 5. Bước 5 — UAT (User Acceptance Testing) & Bug Triage Matrix

1. Deploy bản ứng viên (Release Candidate) lên môi trường staging/preview để đồng đội, bạn bè hoặc GVHD bấm thử theo kịch bản thật (kèm dữ liệu seed chuẩn).
2. Ghi nhận toàn bộ lỗi vào bảng Triage (`docs/UAT_BUG_LOG.md`), phân loại rõ **Severity (Tác động kỹ thuật/bảo mật)** và **Priority (Độ khẩn cấp xử lý)**:

| ID | Mô tả & Bước tái hiện | Phân hệ | Mức độ (Priority / Severity) | Hạng mục OWASP/AC | Chủ xử lý | Trạng thái |
|---|---|---|---|---|---|---|
| BUG-01 | User A hủy được đơn User B qua `PATCH /orders/:id` | Orders | `P0 — Blocker` (Critical) | API1 BOLA | `<Tên>` | Open |
| BUG-02 | Nút xác nhận không disable khi đang gửi API | Checkout | `P1 — Major` (Medium) | AC-UC3.2 | `<Tên>` | Fixed |

- **Quy tắc phân mức hành động:**
  - **`P0 — Blocker` (Critical):** Vỡ luồng chính, lỗi `500`, sai tiền/tồn kho, lỗi bảo mật `API1/API2/API5` → **Sửa ngay lập tức**, chặn merge/release.
  - **`P1 — Major` (High/Medium):** Sai validation, lệch trạng thái phụ, vỡ layout trên màn hình chính → **Bắt buộc sửa trước Code Freeze**.
  - **`P2 — Cosmetic / Low`:** Lệch khoảng cách nhỏ, text phụ, cải tiến UX chưa gấp → Đưa vào backlog, chỉ xử lý nếu dư thời gian.
- **UAT Exit Gate (Điều kiện đóng Pha 7):** **0 lỗi `P0`** đang mở, **0 lỗi bảo mật Critical/High**, và **100% Golden Paths + State Machine Boundary tests đều Pass**.

---

## 6. Đầu ra & Báo cáo cuối lượt

- Chạy lệnh test thực tế trên terminal và báo cáo **Pass / Fail trung thực 100%** (tuyệt đối không skip/comment out test để báo xanh).
- Nếu có test Fail → phân tích Root Cause, vá gốc *(Soft Hook `/dev-core fast-fix` nếu có, hoặc tự debug 4 bước)*, rồi chạy lại toàn bộ suite liên quan đến khi xanh.
- Chốt tóm tắt gọn: tổng số test Pass/Fail theo từng tầng (E2E / Integration-Boundary / Security Audit), trạng thái UAT Exit Gate, và chốt 1–2 dòng cuối nêu rõ phần chưa kiểm thử / rủi ro còn lại.
