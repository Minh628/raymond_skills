# KIỂM THỬ MÃ NGUỒN, TRÌNH DUYỆT & VIDEO BẰNG CHỨNG (`test-code`)

> **Mục tiêu:** Kiểm chứng thực tế theo 3 tầng (**Pure Core Unit → Integration/Security Smoke → Browser E2E + Video Evidence bắt buộc cho UI**), 100% Polyglot, chạy độc lập bằng `/dev-core test-code` hoặc nối tiếp từ `feature-build`, `fast-fix`, `refactor`.

---

## 0. Nguyên Tắc Không Gian Lận

- **Bắt buộc chạy ở cuối** `feature-build`, `fast-fix`, `refactor` — tuyệt đối không báo "xong" dựa trên suy đoán.
- **Cấm gian lận test:** Không dùng `test.skip`, không nới lỏng assertion để ép xanh, không dùng `waitForTimeout(3000)` đoán mò thời gian API.
- Luôn báo cáo trung thực `Pass / Fail / Blocked` kèm đường dẫn thật của file test và video/report vừa sinh.

---

## 1. Phân Loại Đối Tượng & Chọn Đúng Công Cụ

| Loại thay đổi | Tầng test bắt buộc | Công cụ Browser & Video | Bằng chứng chuẩn |
|---|---|---|---|
| **UI / Fullstack Web** | **Pure Core Unit** + API/Int + **Browser E2E + Video** *(bắt buộc cho màn mới/luồng tương tác/bug hành vi; miễn sửa copy/CSS tĩnh nhỏ)* | **Ưu tiên Playwright** (`recordVideo` + `trace`); dùng **Chrome DevTools MCP** (`screencast_start`/`stop`) khi debug live hoặc repo không cài Playwright | File test + **Video thật `.webm`/`.mp4`** tại `tests/evidence/videos/<feature\|fix\|refactor>/` |
| **Thuần Backend API** | **Pure Core Unit** + Integration/API (happy + `400/401/403/404/409` + concurrency/idempotency) | Không bắt buộc trình duyệt | File test + **Log/HTML Report** tại `tests/evidence/reports/` |
| **CLI / Thuật toán / AI Pipeline** | **Pure Core Unit** + Golden Fixtures / Record-Replay + Guardrails/Look-Ahead Test | Không dùng trình duyệt | File test + JSON/Log diff report tại `tests/evidence/reports/` |
| **Mobile (Flutter / RN)** | Unit/Widget + Integration (`Maestro` / `flutter test`) | `Maestro` / screenrecord khi có yêu cầu | File test + video/screenshot tại `tests/evidence/` |

> **Phân vai Playwright vs Chrome DevTools MCP:** Playwright dùng cho file E2E tái chạy trên CI (Semantic Locators: `getByRole`, `getByLabel`, `getByText`, `getByTestId`); Chrome DevTools MCP dùng soi live Console/Network/Layout hoặc quay nhanh khi repo không cài Playwright.

---

## 2. Quy Chuẩn Lưu File Test & Bằng Chứng

- **Unit / Integration:** Đặt ngay trong slice/module hoặc `tests/<module>/` (VD `*.test.ts`, `test_*.py`, `*_test.go`, `*Tests.cs`).
- **E2E Playwright:** Đặt theo phân hệ tại `tests/playwright/<slice>/<slug>.spec.ts` (hoặc giữ đúng cấu trúc sẵn có của repo như `tests/playwright/frontend/phan_he_XX_<ten>/`).
- **Thư mục bằng chứng (`tests/evidence/` — đưa `tests/evidence/videos/` vào `.gitignore` trừ file chỉ mục):**
  ```text
  tests/evidence/
  ├── videos/{feature,fix,refactor}/<YYYYMMDD>_<slug>.<webm|mp4>
  └── reports/<YYYYMMDD>_<slug>.<log|html|json>
  ```

---

## 3. Ma Trận Ca Kiểm Tra Bắt Buộc

1. **Tầng 1 — Pure Core Unit Tests (Chạy trước tiên, 0 mock I/O):**
   - Khóa toàn bộ **Invariants**, **State Transitions** (hợp lệ & cấm), công thức tiền (`Decimal`), múi giờ (`UTC`), parser và edge cases biên (rỗng, null, vượt trần, âm).
2. **Tầng 2 — Integration, API & Shift-Left Security Smoke Check:**
   - **Happy Path & Error Path:** `200/201`, `400` (input sai), `404`, `409` (chuyển trạng thái cấm), `Idempotency-Key` gửi lặp không nhân đôi.
   - **Security Smoke Check** *(khi chạm Auth/RBAC, dữ liệu theo User, Tiền/Kho, Upload, Webhook, LLM)*:
     - *IDOR/BOLA:* User A gọi tài nguyên User B → `403`/`404`.
     - *BFLA:* Role thấp gọi endpoint Admin/Staff → `403`.
     - *Mass Assignment:* Gửi field cấm (`role`, `status`, `price`, `ownerId`) → bị chặn/bỏ qua.
     - *Injection / Upload / Account Locked:* Không nối chuỗi SQL/XSS (`innerHTML`), chặn file giả đuôi, chặn tài khoản khóa.
     - *(Soft Hook: bề mặt bảo mật nâng cao như OAuth/SSRF/GraphQL/Race/LLM → gọi thêm skill `security-hunt` nếu có.)*
3. **Tầng 3 — Browser E2E & Video Bằng Chứng (Phân Ngưỡng UI):**
   - **Bắt buộc Video:** Màn hình mới, luồng tương tác mới, bug hành vi UI, hoặc refactor đụng state/DOM tương tác. **Miễn Video:** Sửa copywriting/chính tả hoặc CSS tĩnh nhỏ không đổi hành vi (chỉ cần Build + 0 lỗi Console + screenshot nếu cần).
   - Xác minh đủ 4 trạng thái UI (`Loading` + chống double-click, `Empty`, `Error` 0 stacktrace, `Success`), F5 bền vững (nếu có persistence), Responsive Desktop (`1440×900`) & Mobile (`375px`), **0 lỗi Console đỏ / Network 5xx**.
   - **Quay bằng Playwright:** Chạy `npx playwright test <spec> --trace=on` với `recordVideo` (`1440×900`, `slowMo: 250` khi local), copy video vào `tests/evidence/videos/<loai>/<YYYYMMDD>_<slug>.webm`.
   - **Hoặc quay bằng Chrome DevTools MCP:** Mở trang `1440×900` → `screencast_start` → thực hiện Happy Path + Error Path + F5 → kiểm `list_console_messages` & `list_network_requests` → `screencast_stop` và xác nhận file > 0 byte.

---

## 4. Báo Cáo Kết Thúc `test-code` (Gọn 6 Dòng)

```markdown
- **Phạm vi kiểm thử:** <Task/Fix/Refactor + Loại: UI-Fullstack / BE-API / CLI>
- **File test đã thêm/chạy:** <danh sách link file test>
- **Kết quả chạy thật:** <Core Unit: X/X | Int/API: Y/Y | E2E/Browser: Z/Z | Build/Lint: Pass>
- **Shift-Left Security Check:** <IDOR/RBAC/Mass Assignment... hoặc N/A>
- **Bằng chứng Video / Report:** <link file trong tests/evidence/...>
- **Chưa kiểm tra / Rủi ro:** <1–2 dòng trung thực>
```
