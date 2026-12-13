# PHA 7: TỔNG HỢP TEST, VIDEO PLAN, PLAYWRIGHT E2E, `security-hunt` & UAT (`test-verify`)

> Kiểm kê test Pha 6 (`TEST_INVENTORY.md`) → Lập `Video_Test_Plan.md` (`V01..VN`) → Bù E2E/Boundary/Concurrency → Chạy `security-hunt` → Chốt UAT Exit Gate (100% Polyglot).

## 0. Tổng Hợp Pha 6 & Phỏng Vấn Kế Hoạch Video
1. **Test Inventory Rollup (`docs/TEST_INVENTORY.md`):** Quét toàn repo (`backend/`, `frontend/`, `tests/`, `tests/evidence/`), đối chiếu 1-1 `docs/diagrams/usecases/DAC_TA_USE_CASES.md`, `docs/diagrams/erd/STATE_MACHINES.md`, `docs/diagrams/ui-spec/UI_SPEC.md` theo bảng: `PHk | UC/SCR | Unit/Int đã có | E2E đã có | Video Pha 6 | Lỗ hổng cần bù`.
2. **Pre-Flight (`deep-clarify` `targeted`) → Decision Lock:**
   > **Pre-Flight (`deep-clarify` `targeted`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`targeted`** tập trung làm rõ: bản mới nhất Playwright/framework test & OWASP/CVE đúng stack, quy mô gói video (*8–10 Golden Paths* / *10–20 phủ đủ `PH1..PHn` + RBAC/ngoại lệ* / *tùy chỉnh*), công cụ quay (Playwright / Chrome DevTools MCP + `capture_ucs.mjs` Chương 7), mức `security-hunt`, môi trường & tài khoản seed. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

   Ghi ngày tra cứu vào `docs/TEST_PLAN.md` và trình bảng **`docs/plans/Video_Test_Plan.md`** (`V01..VN`: Actor, Kịch bản, Spec nguồn, Tái dùng hay viết mới) → **DỪNG chờ `Accept`**.
3. **Mục lục Video (`docs/evidence/VIDEO_INDEX.md`):** Gom thành phẩm vào `tests/evidence/videos/suite/V01_<slug>.<webm|mp4>` kèm bảng truy vết `Mã | PH | UC/SCR | Kịch bản | Spec | Đường dẫn | Pass/Fail`.

## 1. Seed Data Idempotent & Kế Hoạch Kiểm Thử (`docs/TEST_PLAN.md`)
- **Seed Idempotent:** Chạy 10 lần liên tiếp kết quả y hệt (`UPSERT`/`ON CONFLICT DO NOTHING`), đúng thứ tự FK, đủ mọi Role (**Admin, Staff, User A & User B test IDOR, User bị khóa**) + giao dịch đủ trạng thái.
- **3 Lớp Test Bắt Buộc:**
  1. *Playwright E2E (4–6 Golden Paths):* Auth/RBAC + chặn route, tìm/lọc, giao dịch lõi + F5 bền vững, thanh toán/webhook sandbox, CRUD quản trị + hậu kỳ.
  2. *State Machine Boundary (BE Int):* Bắn chuyển trạng thái **CẤM** theo `StateMachines.mmd` → bắt buộc `409 Conflict` & DB không đổi.
  3. *Concurrency, Idempotency & Edge Cases:* Bắn đồng thời ≥ 2–5 request món/slot cuối → đúng 1 `200/201`, còn lại `409`, tồn kho ≥ 0; gửi lặp webhook/tạo đơn cùng `Idempotency-Key` không nhân đôi; đổi giá không sửa đơn cũ (Snapshot); test hết hạn bằng **Fake Clock** (cấm `sleep`).
- **DB Thật & Contract Drift:** Dùng Docker/**`Testcontainers`** trên đúng engine DB prod (SQLite in-memory không bắt được `FOR UPDATE`/Partial Unique/Deadlock); kiểm drift `docs/openapi.yaml` ↔ BE bằng `schemathesis`.

## 2. Playwright Dual-Project, CI Sharding & Auto-Screenshot
- **Cấu trúc `tests/playwright/`:** `playwright.config.ts` (2 projects `backend` & `frontend` + `webServer`), `helpers/{globalSetup,auth.setup,apiClient}.ts`, `backend/{rbac_comprehensive.spec.ts,phan_he_XX/*.spec.ts}`, `frontend/phan_he_XX/{phan_he_XX.spec.ts,phan_he_XX_deep.spec.ts}`, `run_all_playwright.mjs`, `capture_ucs.mjs`.
- **GitHub Actions CI Sharding (nhanh 4–5×):** Job `e2e-api` (`--project=backend --reporter=list,blob`) + Job `e2e-frontend` (Matrix 5 shards `--shard=${{matrix.shard}}/5`, mỗi runner DB riêng + seed sạch) + Job `e2e-merge-report` (`if: always()`, `npx playwright merge-reports --reporter=html`).
- **2 Profile Video:**
  - *Quay bộ thành phẩm `V01..VN` (Local/Release):* `headless: false`, `slowMo: 300–500`, **`video: 'on'`**, gom vào `tests/evidence/videos/suite/`.
  - *CI hằng ngày:* `headless: true`, `retries: 1`, `trace: 'on-first-retry'`, **`video: 'retain-on-failure'`**, cache `node_modules` & `~/.cache/ms-playwright`.
- **4 Thực hành chống Flaky:** (1) `storageState` theo Role (`playwright/.auth/*.json` trong `.gitignore`); (2) API Seeding/Cleanup bằng `request` fixture + UUID; (3) POM mỏng + Custom Fixtures + **Semantic Locators** (`getByRole/Label/Text/TestId`, cấm `.box > div:nth-child(3)`); (4) Web-First Assertions (`toBeVisible`, `toHaveURL`, `waitForResponse`, **cấm `waitForTimeout`**) + Trace Viewer.
- **`capture_ucs.mjs` (Chương 7):** Mở từng `SCR-xx`/`UCk.y` (`1440×900`), đọc `boundingBox()`, inject badge tròn đỏ `1..N` (né chồng lấn `< 25px`), chụp `docs/screenshots_uc/UC<k>_<y>.png` và ghi `manifest_ucs.json`.
- **Phi-Web:** Mobile dùng `Maestro`/`flutter test integration_test`; CLI/Engine dùng Golden File I/O + exit code (+ ASan/UBSan với C/C++).

## 3. OWASP 8 Điểm Chốt & Active `security-hunt`
- **8 điểm OWASP bắt buộc có bằng chứng:** (1) `API1` IDOR/BOLA User A vs B → `403/404`; (2) `API2` Token hết hạn `401` & **User bị khóa cầm JWT cũ** bị chặn; (3) `API3` 0 lộ field nội bộ & chặn Mass Assignment (`role`/`price`); (4) `API5` BFLA role thấp gọi Admin → `403` cả BE/FE; (5) `API6` trần `pageSize`, rate limit, upload check size+MIME+magic bytes; (6) `API8` ORM/parameterized query, chống XSS, 0 stacktrace prod; (7) 0 secret hardcode / 0 PII trong log; (8) **Dependency Audit** (`npm audit --omit=dev` / `pip-audit` / `govulncheck` / `dotnet list package --vulnerable` / `composer audit` / `cargo audit` / `dependency-check`).
- **Active Hunt (Soft Hook `/security-hunt` `Full Authorized Hunt`):** Khóa In-Scope (`localhost`/staging), nạp chọn lọc 1–3 bề mặt khớp (IDOR, Business Logic, Race, Upload, JWT, LLM), qua **7-Question Validation Gate** (PoC deterministic, 0 false positive), lọc sạch PII/token, đổ lỗi `P0/P1` vào `docs/UAT_BUG_LOG.md` và vá bằng `/dev-core fast-fix` *(hoặc tự debug 4 bước nếu chạy độc lập)*. *(Fallback độc lập nếu môi trường không có `/security-hunt`: tự chạy PoC 8 điểm OWASP ở trên với 2 user A/B cùng role + user bị khóa + role thấp.)*

## 4. UAT, Bug Triage & Exit Gate
- Deploy Release Candidate lên staging/preview; ghi lỗi vào `docs/UAT_BUG_LOG.md` (`ID | Mô tả & Tái hiện | PH | Priority/Severity | OWASP/AC | Chủ | TT`):
  - `P0 — Blocker` (vỡ luồng chính, `500`, sai tiền/kho, `API1/2/5`): sửa ngay, chặn release.
  - `P1 — Major` (validation, trạng thái phụ, vỡ layout chính): sửa trước Code Freeze.
  - `P2 — Low`: backlog.
- **UAT Exit Gate:** `0` lỗi `P0`, `0` lỗ hổng bảo mật Critical/High, `100%` Golden Paths & State Machine Boundary Pass (chạy lệnh thật, báo cáo trung thực, cấm skip test). Chốt 1–2 dòng phần chưa kiểm & rủi ro.
- **DỪNG chờ `Accept`** → chuyển sang `/ooad-sdlc release-defense`.
