# KIỂM THỬ MÃ NGUỒN, TRÌNH DUYỆT & VIDEO BẰNG CHỨNG (`test-code`)

> Kiểm chứng thực tế 3 tầng (**Pure Core Unit → Integration/Security Smoke → Browser E2E + Video UI**). **Bắt buộc chạy ở bước cuối của `feature-build`, `fast-fix` và `refactor`** *(trừ sửa copy/CSS tĩnh nhỏ chỉ cần Build + 0 lỗi Console)*. **Cấm:** `test.skip`, nới lỏng assert, `waitForTimeout(3000)` đoán mò, hay báo "xong" không chạy thật.

## 1. Ma Trận Loại Thay Đổi & Công Cụ

| Loại | Tầng test bắt buộc | Browser & Video | Bằng chứng (`tests/evidence/`) |
|---|---|---|---|
| **UI / Fullstack Web** | Pure Core Unit + API/Int + **Browser E2E + Video** *(bắt buộc cho màn mới/tương tác/bug hành vi; miễn sửa copy/CSS tĩnh nhỏ)* | Ưu tiên **Playwright** (`recordVideo` + `trace`, semantic locators); dùng **Chrome DevTools MCP** (`screencast_start`/`stop`) khi debug live hoặc không có Playwright | `videos/<feature\|fix\|refactor>/<YYYYMMDD>_<slug>.<webm\|mp4>` |
| **Thuần BE API** | Pure Core Unit + Int/API (happy + `400/401/403/404/409` + concurrency/idempotency) | N/A | `reports/<YYYYMMDD>_<slug>.<log\|html\|json>` |
| **CLI / AI Pipeline** | Pure Core Unit + Golden/Record-Replay + Guardrails/Look-Ahead | N/A | `reports/<YYYYMMDD>_<slug>.json` |
| **Mobile (Flutter/RN)** | Unit/Widget + Integration (`Maestro`/`flutter test`) | `Maestro`/screenrecord khi cần | `tests/evidence/` |

*(Đưa `tests/evidence/videos/` vào `.gitignore`; đặt Unit test ngay trong slice/`tests/<module>/`, Playwright tại `tests/playwright/<slice>/<slug>.spec.ts` — tôn trọng cấu trúc sẵn có của repo như `tests/playwright/frontend/phan_he_XX/` nếu đã tồn tại.)*

## 2. Ca Kiểm Tra 3 Tầng

1. **Pure Core Unit (0 mock I/O):** Khóa Invariants, State Transitions (hợp lệ & cấm), tiền (`Decimal`), `UTC`, parser, biên (rỗng/null/âm/vượt trần).
2. **Integration, API & Security Smoke Check:**
   - Happy + Error (`400/404/409`) + `Idempotency-Key` gửi lặp không nhân đôi.
   - *Security Smoke* (khi chạm Auth/User/Tiền/Upload/Webhook/LLM): **IDOR** (User A gọi data User B → `403/404`), **BFLA** (role thấp gọi Admin → `403`), **Mass Assignment** (chặn `role/status/price/ownerId`), chống SQLi/XSS (`innerHTML`), chặn file giả đuôi, chặn tài khoản khóa. *(Bề mặt phức tạp OAuth/SSRF/GraphQL/Race/LLM → gọi thêm `security-hunt`).*
3. **Browser E2E & Video (Phân Ngưỡng UI):**
   - **Bắt buộc Video:** Màn mới, luồng tương tác mới, bug hành vi UI, refactor đụng state/DOM tương tác. **Miễn Video:** Sửa copy/CSS tĩnh nhỏ (Build + 0 lỗi Console + screenshot nếu cần).
   - Kiểm đủ 4 trạng thái (`Loading`/chống double-click, `Empty`, `Error` 0 stacktrace, `Success`), F5 bền vững, Desktop `1440×900` + Mobile `375px`, **0 lỗi Console đỏ / Network 5xx**.
   - **Playwright:** `npx playwright test <spec> --trace=on` (`recordVideo` `1440×900`, `slowMo: 250` local), dùng **4 Semantic Locators chuẩn** (`getByRole`, `getByLabel`, `getByText`, `getByTestId`; cấm CSS selector mong manh như `.box > div:nth-child(3)`) → lưu về `tests/evidence/videos/<loai>/`.
   - **Chrome DevTools MCP:** `1440×900` → `screencast_start` → Happy + Error + F5 → `list_console_messages` & `list_network_requests` → `screencast_stop` (xác nhận > 0 byte).

## 3. Báo Cáo Gọn (4 Dòng)
- **Phạm vi:** `<Task/Fix/Refactor + Loại>` | **File test:** `<links>`
- **Kết quả thật:** `<Core: X/X | Int: Y/Y | E2E: Z/Z | Build/Lint: Pass>`
- **Security Smoke:** `<IDOR/RBAC/Mass Assignment hoặc N/A>` | **Bằng chứng:** `<link tests/evidence/...>`
- **Chưa kiểm tra / Rủi ro:** `<1–2 dòng trung thực>`
