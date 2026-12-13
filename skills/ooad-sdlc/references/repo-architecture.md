# PHA 4: CÔNG NGHỆ, KIẾN TRÚC REPO & API CONTRACT (`repo-architecture`)

> Làm **TRƯỚC Pha 5**. Chọn Tech Stack theo thế mạnh nhóm (100% Polyglot), lập `docs/ADRs.md`, `docs/API_CONTRACT.md` (+ `docs/openapi.yaml`), `SETUP.md`, `AGENTS.md`, cấu trúc chống Git conflict + ép ranh giới tự động + **1 Golden Reference** + CI.

## 0. `Web Search First` + Interview 7 Trục & Decision Lock
> **Pre-Flight (`deep-clarify` `full`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`full`** tập trung làm rõ 7 trục kiến trúc bên dưới (cấm tự áp đặt ngôn ngữ, DB, cloud hay AI provider). *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

1. **`search_web` bắt buộc:** Xác minh bản **LTS ổn định mới nhất**, free tier, bảo trì của các ứng viên (ghi ngày + nguồn vào `docs/ADRs.md`).
2. **7 trục phỏng vấn:** (1) Solo/Team, thế mạnh thực tế (ưu tiên stack biết ≥ 60–70%), deadline, ngân sách; (2) Core Stack (BE/FE/Mobile/CLI, DB/ORM, Validation/OpenAPI); (3) AI/LLM/OCR (hãng/model/ZDR/budget/fallback/mock 0-key nếu có); (4) AuthN/AuthZ (JWT/Session/OAuth, RBAC/ABAC, upload); (5) Tích hợp thứ 3 (Storage, Mail, Payment Sandbox/Mock, Queue); (6) Kiến trúc Repo, Docker, đích Deploy, CI; (7) Test/Video (Playwright/Chrome DevTools MCP) & mức `security-hunt`.
3. **Decision Lock & Template (Progressive Disclosure):** In bảng 7 trục + ngày `search_web` → **DỪNG chờ `Accept`**. **Ngay sau khi user `Accept` Decision Lock, BẮT BUỘC mở đọc `references/templates/repo-architecture-templates.md`** để dùng nguyên mẫu bảng Polyglot, quy đổi kiểu ERD, `ADRs.md`, `API_CONTRACT.md`, `ci.yml`, `SETUP.md` & `AGENTS.md` *(KHÔNG đọc file template này ở bước phỏng vấn)*.

## 1. Kiến Trúc Stack & `docs/ADRs.md` (5–8 MADR Gọn)
- **Các lớp cần chốt cho BE/FE đã chọn** *(dùng bản LTS xác minh qua `search_web`)*: Auth/Hash (`argon2`/`bcrypt`), ORM/Migration (1 Migration Owner), Validation, OpenAPI 3.1, Structured Logging (`traceId`), Security (CORS/RateLimit/Magic bytes), Background Jobs, **Boundary Enforcement**, Lint/Format, Unit/Int Test; FE: Router/Guards, Server/Client State, Form+Schema, HTTP Interceptor, OpenAPI Codegen, UI Kit, Date(`UTC+7`)/Money helper, **MSW Mock**; DB ưu tiên SQL có ACID (`PostgreSQL` cho `FOR UPDATE`, Partial Unique Index, `JSONB`), Storage cloud (tránh local disk trên PaaS free), E2E `Playwright`.
- **`docs/ADRs.md`:** Bảng tổng hợp + 6 bản ghi lõi: `ADR-01` Stack & phương án loại | `ADR-02` DB & **1 Migration Owner** | `ADR-03` Modular Monolith + Vertical Slices & **Bảng map 1-1 `PH1..PHn` → `modules/` & `features/`** | `ADR-04` Storage, Sandbox, `UTC`/`UTC+7`, Money (`Decimal`, cấm `float`) | `ADR-05` Security (RBAC/IDOR), Locking/Idempotency, Observability (`traceId`, `/health`) | `ADR-06` OpenAPI 3.1 Contract-First, Codegen & MSW. *(Đổi quyết định phải tạo `Supersedes ADR-XX`.)*

## 2. Cấu Trúc Repo Chống Conflict & Ép Ranh Giới Tự Động
- **Root:** `docs/{DAC_TA_NGHIEP_VU,ADRs,API_CONTRACT}.md`, `docs/openapi.yaml`, `docs/diagrams/`, `docs/plans/`, `backend/`, `frontend/`, `tests/playwright/`, `.github/workflows/ci.yml`, `docker-compose.yml`, `.env.example`, `SETUP.md`, `AGENTS.md`, `README.md`.
- **`backend/` (Modular Monolith + Vertical Slices):** Entry siêu mỏng + `shared/{common,exceptions,security,database,integrations,observability}` + `modules/<ph>/{contracts,domain,features/<uc>,module.<ext>}`. Mỗi module tự đăng ký DI/Router và **chỉ giao tiếp liên module qua `contracts/`**; không tự `UPDATE`/`DELETE` bảng của module khác.
- **`frontend/src/` (Feature-Based Colocation):** `app/`, `components/{ui,layouts,feedback}`, `config/`, `lib/`, `stores/`, `testing/` (MSW), `types/` (`api.generated.ts`), `features/<ph>/{api,components,schemas,types,pages,index}`. **1 chiều:** `shared → features/* (cấm import chéo nhau) → app/`.
- **Ép ranh giới tự động ở CI:** TS (`eslint-plugin-boundaries`/`dependency-cruiser`), .NET (`internal` + `NetArchTest`), Java (`Spring Modulith`/`ArchUnit`), Python (`import-linter`), Go (`internal/` + `depguard`), Rust (`pub(crate)`/crates), PHP (`Deptrac`), C/C++ (`include/` vs `src/`).
- **Hybrid Đa Ngôn Ngữ & Outbound Resilience:** Dịch vụ đặt `services/<ten>/`, giao tiếp qua OpenAPI/gRPC/Queue + truyền `X-Request-Id` (`traceparent`); **cấm 2 service cùng ghi 1 bảng DB**; mọi HTTP/gRPC client bắt buộc `connect_timeout` + `read_timeout` (3–10s), chỉ retry `GET` hoặc ghi có `Idempotency-Key`.

## 3. Quy Ước Chung, Concurrency & `docs/API_CONTRACT.md`
- **Kiểu dữ liệu chuẩn:** ID `BIGINT`/`UUIDv7` (JSON string nếu `> 2^53-1`) | Tiền `NUMERIC(18,2)`/`Decimal`/minor `bigint` (**CẤM `float/double`**) | Giờ `TIMESTAMPTZ` **UTC (`Z`)**, đổi `UTC+7` ở FE | Enum lưu **chuỗi** + `CHECK` | Snapshot `JSONB`.
- **Error Envelope & HTTP:** `{ "code", "message", "details"?, "traceId" }` | `400` validation, `401` auth, `403` RBAC/IDOR/locked, `404`, `409` state/OCC/unique, `429`, `500` (0 stacktrace/SQL prod), `503`.
- **Pagination:** Offset `?page=1&pageSize=20` (max `100`, trả `{items, totalCount, page, pageSize}`, `ORDER BY ..., id` làm tie-breaker) | Cursor (`> 50k` bản ghi) `{items, nextCursor, hasMore}`.
- **Ma trận Khóa Đồng thời (cấm chỉ dùng mutex RAM):**
  1. *Unique / Partial Unique Index* (chống trùng, `Idempotency-Key`, map mã trùng DB → `409`/replay).
  2. *Conditional Atomic `UPDATE ... WHERE qty >= @n AND status = 'OPEN'`* (kiểm `rowsAffected == 1`).
  3. *Pessimistic Lock (`SELECT ... FOR UPDATE` / `UPDLOCK`)* — khóa ID **tăng dần (`ORDER BY id ASC`)**, `lock_timeout` 3–5s, **0 gọi HTTP trong lock**.
  4. *Optimistic Lock (`version`)* — `WHERE id=? AND version=?` → xung đột trả `409`.
- **Idempotency & Outbox:** Header `Idempotency-Key: <UUIDv4>`, bảng `UNIQUE(key, actor_id)` + `request_hash` (khác hash trả `409`). **Không giữ DB Tx khi gọi ngoài:** Tx1 lưu `PENDING` + `requestId`/Outbox → `COMMIT` → gọi mạng → Tx2 cập nhật idempotent (timeout ≠ thất bại, tái dùng `requestId` cũ để đối soát).
- **`docs/API_CONTRACT.md` + `docs/openapi.yaml` (OpenAPI 3.1):** Base `/api/v1`, Headers (`X-Request-Id`, `Idempotency-Key`), bảng Endpoint theo `PH1..PHn` (`Method | Endpoint | Role | Req | Res | Errors`; cấm `PUT /status` chung), lệnh codegen FE + cờ MSW mock Day 1–2.

## 4. Base Code, Golden Reference, CI, `SETUP.md` & `AGENTS.md`
Dựng trước Sprint 1:
- **Golden Reference (1 Vertical Slice xuyên DB → BE → FE):** `GET /health` (ping DB, lỗi trả `503`), Validator → Auth/RBAC Guard → Service (Tx + Error Envelope + JSON log `traceId`) → DTO (0 lộ Entity) + Unit/Int Test; FE 1 màn đủ 4 trạng thái (`Loading/Empty/Error/Success`) + MSW mock hoạt động khi tắt BE.
- **CI (`.github/workflows/ci.yml`) & Pre-commit:** Chạy Lint + **Boundary Check** + OpenAPI lint + Build + Unit/Int Test (dựng DB container) trên mọi PR; pre-commit chặn secret & lint lỗi. *(Mẫu `ci.yml` trong `references/templates/repo-architecture-templates.md` có sẵn 3 tầng Playwright E2E Sharding cho dự án ≥ 6 phân hệ).*
- **`SETUP.md` (chạy ≤ 5 phút):** 6 mục gọn (Prerequisites → Clone & `.env` → `docker compose up -d` → Migrate & Idempotent Seed → Run BE/FE & `/health` → Troubleshooting).
- **`AGENTS.md` (Hiến pháp repo ~30 dòng):** Stack, lệnh Build/Lint/Test/Migrate thật, bảng `PH1..PHn`, 7 luật sắt bất biến (khớp RDM/OpenAPI, `Decimal`/`UTC`, 1 Migration Owner, chỉ qua `contracts/`, Lock+Idempotency+0 HTTP trong Tx, Auth 3 lớp, Spec-First).

## 5. Quality Gate (Checklist Nghiệm Thu Trước Sprint 1)
- [ ] Người khác Tech Lead chạy theo `SETUP.md` xanh ≤ 10 phút; `docker compose` + `.env.example` sạch 0 secret; bật Branch Protection `main`.
- [ ] Khóa 1 Migration Owner; migrate từ DB trống + seed idempotent xanh; Golden Reference BE+FE+MSW+`/health`+Boundary Check+CI xanh 100%.
- [ ] Đủ `docs/ADRs.md`, `docs/API_CONTRACT.md`, `docs/openapi.yaml`, `SETUP.md`, `AGENTS.md`.
- **DỪNG chờ `Accept`** → chuyển sang `/ooad-sdlc sprint-plan`.
