# KIỂM THỬ MÃ NGUỒN, TRÌNH DUYỆT & VIDEO BẰNG CHỨNG (`test-code`)

> **Mục tiêu:** Quy trình viết test, chạy kiểm chứng thực tế (**100% Polyglot**), kiểm tra bảo mật cục bộ (**Shift-Left Security**), và tạo **Video Bằng Chứng (Smart Video Evidence)** dùng **Playwright** hoặc **Chrome DevTools MCP** — chạy độc lập bằng `/dev-core test-code` hoặc được gọi tự động từ `feature-build`, `fast-fix`, `refactor`.

---

## 0. Khi nào chạy & Nguyên tắc Không Gian Lận

- **Bắt buộc gọi ở cuối:**
  - `feature-build`: Viết & chạy test khóa tính năng mới + Smart Video Evidence + Security Smoke Check.
  - `fast-fix`: Viết/chạy regression test chứng minh Đỏ → Xanh + **Smart Video Evidence** chứng minh lỗi đã biến mất.
  - `refactor`: Chạy toàn bộ Characterization & Regression Tests + **Smart Video Evidence** chứng minh **0% vỡ hành vi**.
- **Chống gian lận test (Cấm tuyệt đối):**
  - Không dùng `test.skip`, không xóa/nới lỏng assertion để làm test xanh giả, không dùng `waitForTimeout(3000)` đoán mò thời gian chờ API.
  - Luôn báo cáo trung thực số ca `Pass / Fail / Blocked` kèm đường dẫn thật của file test và file video/report vừa sinh.

---

## 1. Bước 1 — Phân loại Đối tượng & Chọn Công cụ Đúng Vai

Kiểm tra nhanh task vừa thực hiện thuộc loại nào để chọn đúng tầng test & công cụ (không thừa, không thiếu):

| Loại task / Thay đổi | Tầng test bắt buộc | Công cụ Browser & Video | Bằng chứng đầu ra chuẩn |
|---|---|---|---|
| **UI / Fullstack Web** | Unit/Component + API Integration + **Browser E2E** | **Ưu tiên Playwright** (`@playwright/test` + `recordVideo` + `trace`); dùng **Chrome DevTools MCP** (`screencast_start`/`stop`) khi debug live hoặc repo chưa/không cài Playwright | File test `.spec.ts` trong thư mục test chuẩn + **Video thật `.webm`/`.mp4`** tại `tests/evidence/videos/<loai>/` |
| **Thuần Backend API** | Unit (domain/money/state) + Integration/API (happy + 400/401/403/404/409 + race/idempotency) | Không bắt buộc mở trình duyệt *(chỉ mở Chrome quay Swagger/UI nếu người dùng yêu cầu)* | File test tự động theo phân hệ + **Log/HTML Test Report** tại `tests/evidence/reports/` |
| **CLI / Thuật toán / AI Pipeline** | Unit + Golden Input/Output Fixtures + Guardrails/Look-Ahead Test (`ai-eval-lab`) | Không dùng trình duyệt | File test + JSON/Log diff report tại `tests/evidence/reports/` |
| **Mobile (Flutter / RN)** | Unit/Widget + Integration (`Maestro` / `flutter test`) | `Maestro` record / emulator screenrecord nếu có yêu cầu | File test + video/screenshot flow tại `tests/evidence/` |

> **Quy tắc phân vai Playwright vs Chrome DevTools MCP (Tránh chồng chéo):**
> - **Playwright (`@playwright/test`):** Dùng làm công cụ chính để **viết file test E2E tái chạy được trên CI**, ghi `recordVideo` và `trace.zip` bằng Semantic Locators (`getByRole`, `getByLabel`, `getByText`, `getByTestId`).
> - **Chrome DevTools MCP (`chrome-devtools`):** Dùng khi cần **soi live Console errors, Network payloads, CSS/Layout, Performance** hoặc **quay video nhanh qua `screencast_start` → thao tác kiểm chứng → `screencast_stop`** khi dự án không dùng Playwright.

---

## 2. Bước 2 — Quy Chuẩn Lưu File Test & Video (Để Pha 7 Gom Tự Động)

Để Pha 7 (`/ooad-sdlc test-verify`) tự động kiểm kê (`docs/TEST_INVENTORY.md`) và tổng hợp bộ video 10–20 kịch bản mà không phải tìm rác khắp repo, lưu đúng quy ước sau (thích ứng theo cấu trúc repo hiện tại):

1. **File test tự động:**
   - **Unit / Integration BE:** Đặt ngay trong module hoặc `backend/tests/<phan_he>/` (VD: `*.test.ts`, `test_*.py`, `*_test.go`, `*Tests.cs`).
   - **Unit / Component FE:** Đặt trong `frontend/src/features/<phan_he>/__tests__/` hoặc cạnh component.
   - **E2E Playwright:** Đặt theo đúng phân hệ `tests/playwright/frontend/phan_he_XX_<ten>/<slug>.spec.ts` (hoặc `tests/playwright/backend/phan_he_XX_<ten>/`).
2. **Thư mục Bằng chứng (`tests/evidence/` — mặc định thêm `tests/evidence/videos/` vào `.gitignore` trừ file chỉ mục):**
   ```text
   tests/evidence/
   ├── videos/
   │   ├── feature/   # YYYYMMDD_<task-id>_<slug>.webm (hoặc .mp4)
   │   ├── fix/       # YYYYMMDD_fix_<slug>.webm (hoặc .mp4)
   │   └── refactor/  # YYYYMMDD_refactor_<slug>.webm (hoặc .mp4)
   └── reports/       # HTML / JSON / Trace log cho task thuần BE/CLI
   ```

---

## 3. Bước 3 — Viết & Chạy Test Theo Bộ Tiêu Chuẩn Tối Thiểu

### 3.1. Ma trận Ca kiểm tra Bắt buộc
Mỗi task/thay đổi tối thiểu phải phủ các ca tương ứng:
- [ ] **Happy Path:** Luồng chính chạy trơn tru từ đầu đến cuối, khớp 100% Spec/AC (`F5` xác nhận bền vững nếu có UI).
- [ ] **Validation & Error Path:** Input sai định dạng/thiếu trường (`400`), không tồn tại (`404`), lỗi nghiệp vụ/chuyển trạng thái cấm (`409`).
- [ ] **UI 4 States (nếu có UI):** `Loading` (nút submit disable chống double-click), `Empty`, `Error` (0 stacktrace, có nút thử lại), `Success` + **0 lỗi Console / Network 5xx**.
- [ ] **Concurrency / Idempotency / Money / Timezone** *(nếu đụng tiền, kho, lịch, webhook)*: `Decimal` không sai số, `UTC`/`UTC+7`, gửi lặp `Idempotency-Key` không cộng trừ đúp, đua đồng thời không âm kho.

### 3.2. Shift-Left Security Smoke Check (Liên kết `security-hunt`)
Nếu task vừa code/sửa chạm vào **Auth/RBAC, dữ liệu riêng theo User, Tiền/Kho, Upload file, Webhook, hoặc LLM/Prompt**:
- [ ] **IDOR / BOLA:** User A dùng token thật gọi xem/sửa/xóa tài nguyên của User B → bắt buộc `403`/`404`.
- [ ] **BFLA / Role Bypass:** Role thấp gọi thẳng endpoint của Staff/Admin → bắt buộc `403` ở Backend.
- [ ] **Mass Assignment:** Gửi thêm field cấm (`role`, `status`, `price`, `userId`) trong body → bị từ chối hoặc bỏ qua.
- [ ] **Locked Account / Upload / Injection:** Tài khoản khóa bị chặn; file giả đuôi bị chặn; 0 nối chuỗi SQL / XSS.
- *(Gặp bề mặt bảo mật phức tạp hơn như OAuth, SSRF, GraphQL, JWT, Race Condition nâng cao → đọc chọn lọc đúng 1–2 file `hunt-*` qua skill **`security-hunt`** tại `~/.agents/vendor/Claude-BugHunter/skills/`.)*

---

## 4. Bước 4 — Tạo Video Bằng Chứng (Smart Video Evidence)

### Cách A — Bằng Playwright (Ưu tiên cho dự án đã có Playwright)
1. Bật quay video cho lần chạy kiểm chứng (không sửa hỏng config CI mặc định — ưu tiên chạy qua config/env `PW_VIDEO=on` hoặc `use: { video: 'on', viewport: { width: 1440, height: 900 } }` + `slowMo: 250` khi chạy local để mắt nhìn rõ từng bước).
2. Chạy đúng file spec của task:
   ```bash
   npx playwright test <path-to-spec> --project=frontend --trace=on
   ```
3. Copy/đổi tên file video sinh ra trong `test-results/` về đúng đường dẫn chuẩn:
   `tests/evidence/videos/<feature|fix|refactor>/<YYYYMMDD>_<slug>.webm` *(có thể chuyển sang `.mp4` nếu máy có `ffmpeg`)*.

### Cách B — Bằng Chrome DevTools MCP (Khi debug live hoặc repo không cài Playwright)
1. Đảm bảo server local đang chạy; mở trang mục tiêu bằng `chrome-devtools` (`new_page` / `navigate_page`, resize `1440×900`).
2. Gọi `screencast_start` với đường dẫn đích `tests/evidence/videos/<feature|fix|refactor>/<YYYYMMDD>_<slug>.mp4` (hoặc `.webm`).
3. Thực hiện đầy đủ thao tác Happy Path + Error Path + F5 kiểm chứng; đồng thời kiểm tra `list_console_messages` (0 lỗi đỏ) và `list_network_requests` (0 lỗi 5xx).
4. Gọi `screencast_stop` để lưu video hoàn chỉnh và xác nhận file tồn tại > 0 byte.

### Cách C — Task Thuần Backend / CLI / Pipeline (Không có UI)
1. Chạy toàn bộ bộ test tự động liên quan (Unit + Integration + Security Smoke Check) kèm reporter xuất file (JUnit/JSON/HTML/text log) vào `tests/evidence/reports/<YYYYMMDD>_<slug>.log` (hoặc `.html`).
2. Kiểm tra lệnh build + typecheck + lint trả exit code `0`.

---

## 5. Tra cứu Web có Mục tiêu (`search_web`)
Chỉ gọi `search_web` khi gặp: lỗi flaky Playwright/Chrome mới, thay đổi API framework test ở phiên bản mới, hoặc cần tra kỹ thuật test chuyên biệt cho stack đang chạy.

---

## 6. Báo Cáo Kết Thúc `test-code` (Gọn 6 Dòng)

```markdown
- **Phạm vi kiểm thử:** <Task/Fix/Refactor + Loại: UI-Fullstack / BE-API / CLI>
- **File test đã thêm/chạy:** <danh sách link file test>
- **Kết quả chạy thật:** <Unit/Int: X/X Pass | E2E/Browser: Y/Y Pass | Lint/Build: Pass>
- **Shift-Left Security Check:** <Đã kiểm tra IDOR/RBAC/Mass Assignment... hoặc N/A>
- **Bằng chứng Video / Report:** <link file trong tests/evidence/videos/... hoặc tests/evidence/reports/...>
- **Chưa kiểm tra / Rủi ro:** <1–2 dòng trung thực theo ponytail.md>
```
