# PHA 4: CHỌN CÔNG NGHỆ ĐA NỀN TẢNG, KIẾN TRÚC REPO & API CONTRACT (`repo-architecture`)

> **Mục tiêu:** Làm **TRƯỚC KHI CHIA PLAN**. Chọn Tech Stack linh hoạt theo thế mạnh thực tế của nhóm (không đóng khung bất kỳ ngôn ngữ nào), ghi lại `docs/ADRs.md`, thiết kế kiến trúc thư mục `backend/` — `frontend/` — `docs/` — `tests/` **chống Git Conflict & ép ranh giới tự động**, khóa **Quy ước kỹ thuật chung + Concurrency/Locking + OpenAPI 3.1 Contract/MSW Mock**, và dựng **1 Module Mẫu chuẩn (Golden Reference)** + CI + môi trường 1-lệnh chạy được trong 5 phút.

## 0. Bước 0 (BẮT BUỘC) — `Web Search First` + Deep Architecture Interview (7 Trục Doanh Nghiệp) & Decision Lock

> **LUẬT CẤM TỰ ÁP ĐẶT:** Tuyệt đối **KHÔNG** viết `ADRs.md`, `API_CONTRACT.md`, `openapi.yaml` hay dựng khung `backend/`/`frontend/` khi chưa phỏng vấn xong người dùng và chưa có xác nhận ở **Decision Lock** *(chỉ bỏ qua khi người dùng gõ rõ `fast mode / tự quyết`)*.

1. **Nguyên tắc Linh hoạt Đa Ngôn Ngữ & Không Khuôn Mẫu Cứng (Stack-Agnostic First):**
   - Không mặc định bất kỳ ngôn ngữ, framework, DB, cloud hay **nhà cung cấp AI/LLM nào (CẤM tự mặc định OpenAI!)**.
   - **Bắt buộc chạy `search_web` trước khi đề xuất phương án:** Kiểm tra phiên bản **LTS ổn định mới nhất**, bảng giá, giới hạn free tier, trạng thái bảo trì và best practices hiện hành cho từng nhóm công nghệ ứng viên; ghi rõ **ngày tra cứu & nguồn** vào `docs/ADRs.md`.
2. **Phỏng vấn Đa Vòng bằng tool `ask_question` theo 7 Trục Discovery Doanh Nghiệp** *(không giới hạn 3–4 câu — hỏi lần lượt từng cụm chủ đề cho đến khi **0 còn giả định ngầm**, mỗi câu kèm `(Recommended)` có lý do ngắn)*:
   - **Trục 1 — Đội ngũ, Thời gian & Ngân sách:** Solo hay Team (bao nhiêu người, thế mạnh công nghệ thực tế), deadline, ngân sách vận hành (100% Free tier / có phí).
   - **Trục 2 — Core Tech Stack:** Backend (ngôn ngữ + framework), Frontend / Mobile / Desktop / CLI, Database & ORM/Migration, Validation & API Contract.
   - **Trục 3 — AI / LLM / OCR / External Intelligence *(bắt buộc hỏi nếu dự án có tính năng AI)*:**
     - **Hãng & Mô hình:** Gemini, Claude, OpenAI, DeepSeek, Groq, Local open-weight (Ollama/vLLM), hay Cloud managed (Vertex AI / Bedrock / Azure)? *(So sánh trực tiếp qua `search_web` tại thời điểm chạy).*
     - **Bảo mật dữ liệu & Chi phí:** Yêu cầu Zero Data Retention (ZDR), giới hạn ngân sách token, chiến lược Multi-Provider Fallback và Mock 0-key cho Dev/CI.
   - **Trục 4 — Identity, Auth & Security:** Cơ chế xác thực (JWT/Session/OAuth2/OIDC/SSO), mô hình phân quyền (RBAC/ABAC), giới hạn upload & chính sách bảo mật.
   - **Trục 5 — Tích hợp Bên thứ 3:** Object Storage, Email/SMS, Cổng thanh toán (tích hợp thật vs Sandbox vs Mock 0-key), Realtime/Queue/Background Jobs.
   - **Trục 6 — Kiến trúc Repo, Hạ tầng & CI/CD:** Modular Monolith vs Microservices vs Serverless, Docker local, đích deploy dự kiến (PaaS / VPS / Cloud / Static), CI pipeline.
   - **Trục 7 — Chiến lược Test, Video & Security (`test-code` + `security-hunt`):** Framework Unit/Integration, chọn **Playwright** và/hoặc **Chrome DevTools MCP** cho E2E & Video (`tests/evidence/`), mức độ Shift-Left Security ở Pha 5–8.
3. **Cổng Khóa Quyết Định (Decision Lock — BẮT BUỘC DỪNG):**
   - In bảng tổng hợp đủ 7 trục đã thống nhất kèm ngày tra cứu `search_web` → **DỪNG chờ người dùng xác nhận (`Accept`)** (hoặc chỉnh sửa bất kỳ dòng nào) rồi mới bắt đầu sinh `docs/ADRs.md` và dựng khung repo.
   - **Nguyên tắc vàng khi tư vấn:** Chọn công nghệ nhóm đã biết ít nhất **60–70%**, tài liệu rõ, dễ debug và phù hợp ngân sách thật.

---

## 1. Bước 1 — Bản Đồ Tham Khảo Tech Stack (Linh Hoạt — Không Đóng Khung)

> **Lưu ý:** Các bảng bên dưới chỉ là **bản đồ tham khảo khái niệm** để đối chiếu lớp chức năng cần có. Mọi thư viện, SDK và phiên bản thực tế **BẮT BUỘC xác minh lại qua `search_web`** tại thời điểm chạy để luôn dùng bản LTS/khuyến nghị hiện hành; tự do thay bằng công cụ khác nếu phù hợp hơn sau khi chốt ở Bước 0.

### A. Backend Blueprint (Chọn 1 hệ phù hợp nhất với nhóm)
| Lớp chức năng | Node.js (NestJS / Express TS) | ASP.NET Core (C#) | Spring Boot / Ktor (Java/Kotlin) | Python (FastAPI / Django) | Go (Gin / Fiber) | Rust (Axum / Actix) | PHP (Laravel) | C / C++ (CLI / Engine) |
|---|---|---|---|---|---|---|---|---|
| **Auth & Hash** | JWT + `bcrypt`/`argon2` | JWT Bearer + `BCrypt.Net-Next` | Spring Security + `BCrypt` | `PyJWT`/`Authlib` + `argon2`/`bcrypt` | `golang-jwt` + `bcrypt`/`argon2` | `jsonwebtoken` + `argon2` | Sanctum/JWT + `Hash::make` | CLI / IPC / Token qua Gateway |
| **ORM & Migration** | `Prisma` / `TypeORM` / `Drizzle` | `EF Core` Migrations | `Spring Data JPA` + `Flyway` | `SQLAlchemy 2` + `Alembic` (hoặc Django ORM) | `GORM`/`sqlc` + `golang-migrate` | `SQLx` / `SeaORM` + `sqlx migrate` | Eloquent + Laravel Migrations | SQLite / File / JSON / CSV |
| **Validation** | `zod` / `class-validator` | `FluentValidation` / DataAnnotations | `jakarta.validation` | `Pydantic v2` | `go-playground/validator` | `validator` / `garde` (`serde`) | FormRequest Validation | Schema / Bounds Guard |
| **API Docs (OpenAPI 3.1)** | `@nestjs/swagger` / `zod-to-openapi` | `Microsoft.AspNetCore.OpenApi` + `Scalar` | `springdoc-openapi` | FastAPI built-in OpenAPI 3.1 / `drf-spectacular` | `oapi-codegen` / `huma` / `swaggo` | `utoipa` + Swagger/Scalar | `Scramble` / `L5-Swagger` | `CLI_UX_SPEC.md` (`--help`) |
| **Logging (TraceId)** | `Pino` + `pino-http` | `Serilog` (Structured JSON) | `SLF4J` + `Logback` (MDC) | `structlog` / `loguru` | `log/slog` / `zap` | `tracing` + `tracing-subscriber` | Monolog JSON + Context | `spdlog` / `stderr` chuẩn |
| **Security cơ bản** | `helmet`, `cors`, `rate-limit`, `file-type` | CORS, `RateLimiter`, Magic Bytes | Security Filter, CORS, Bucket4j | CORS, `slowapi`, `python-magic` | CORS, RateLimiter, `DetectContentType` | `tower-http` (CORS/Limit), Magic check | Throttle, CORS, MIME/Magic check | Bounds check + ASan/UBSan |
| **Background Jobs** | `BullMQ` / `node-cron` | `IHostedService` / `Hangfire` | `@Scheduled` / Quartz | `Celery` / `APScheduler` | `robfig/cron` / `asynq` | `tokio` tasks / `apalis` | Laravel Queue & Scheduler | Worker Thread / Process pool |
| **Boundary Enforcement** | `eslint-plugin-boundaries` | `internal` + `NetArchTest` | `Spring Modulith` / `ArchUnit` | `import-linter` | `internal/` + `depguard` | Cargo workspace crates / `pub(crate)` | `Deptrac` | Header/Include tách `include/` |
| **Lint & Format** | `ESLint` + `Prettier` / `Biome` | `dotnet format` + `.editorconfig` | `Checkstyle` / `Spotless` / `detekt` | `ruff` + `mypy`/`pyright` | `golangci-lint` + `gofmt` | `cargo clippy` + `cargo fmt` | `Laravel Pint` + `PHPStan` | `clang-tidy` + `cppcheck` |
| **Unit/Int Test** | `Vitest` / `Jest` + `Supertest` | `xUnit` + `WebApplicationFactory` | `JUnit 5` + `MockMvc` / Testcontainers | `pytest` + `httpx` | `testing` + `testify` | `cargo test` / `cargo nextest` | `Pest` / `PHPUnit` | `GoogleTest` / `Catch2` / `CTest` |

### B. Frontend / Mobile Blueprint (Chọn 1 hệ phù hợp nhất với nhóm)
| Lớp chức năng | React (Vite TS / Next.js) | Vue 3 (Vite / Nuxt) | Angular | SvelteKit | Mobile (Flutter / React Native) |
|---|---|---|---|---|---|
| **Routing & Guard** | `react-router-dom` / Next App Router | `vue-router` / Nuxt Router | Angular Router + Functional Guards | SvelteKit File Routing + Hooks | `go_router` / `expo-router` |
| **Server State** | `@tanstack/react-query` | `@tanstack/vue-query` | `@tanstack/angular-query` / RxJS | `@tanstack/svelte-query` | `Riverpod` / `TanStack Query` |
| **Client State** | `zustand` / Redux Toolkit | `pinia` | Signals / NgRx | Svelte Stores / Runes | `Riverpod`/`Bloc` / `zustand` |
| **Form & Validate** | `react-hook-form` + `zod` | `vee-validate` + `zod` | Reactive Forms + Validators | `superforms` + `zod` | `reactive_forms` / `react-hook-form` + `zod` |
| **HTTP Client** | `axios` / `openapi-fetch` (JWT interceptor) | `axios` / `$fetch` | `HttpClient` + Interceptors | `fetch` wrapper / `axios` | `dio` (interceptors) / `axios` |
| **OpenAPI Codegen** | `openapi-typescript` / `orval` | `openapi-typescript` / `orval` | `openapi-generator` / `orval` | `openapi-typescript` | `openapi-generator` (Dart) / `orval` (RN) |
| **UI Kit & Icons** | Tailwind + `shadcn/ui` (hoặc AntD/MUI) + `lucide` | Tailwind + `shadcn-vue` / PrimeVue / Element Plus | Angular Material / PrimeNG / Tailwind | Tailwind + `shadcn-svelte` | Material 3 / NativeWind + Tamagui |
| **Date & Money** | `dayjs` (UTC+7) + helper tiền | `dayjs` | `date-fns` / `Intl` | `dayjs` | `intl` / `dayjs` |
| **Mock API & Boundary** | `msw` + `eslint-plugin-boundaries` | `msw` + `eslint-plugin-boundaries` | `msw` / Mock Interceptor + ESLint | `msw` + ESLint | Mock Interceptor / `msw` + lint rules |

### C. Database, Infra & Dịch vụ thứ 3
- **Database:** `PostgreSQL` (ưu tiên vì miễn phí tốt trên Render/Supabase/Neon, hỗ trợ mạnh `SELECT ... FOR UPDATE`, Partial Unique Index, JSONB và đồng nhất local–prod) hoặc `SQL Server` / `MySQL` / `MongoDB` (chỉ chọn NoSQL khi dữ liệu phi cấu trúc, không chọn cho hệ thống nhiều giao dịch tài chính/quan hệ phức tạp) + `docker-compose.yml`.
- **Upload ảnh/file:** `Cloudinary` / `Supabase Storage` / `S3-compatible` (tránh lưu local disk bị mất khi redeploy Cloud free).
- **Email:** `Resend` / `SendGrid` / SMTP.
- **Thanh toán Sandbox (nếu có):** `VNPay` / `PayOS` / `MoMo` / `Stripe`.
- **E2E Testing:** `Playwright` (`@playwright/test` — dùng được cho mọi web app bất kể BE/FE viết bằng ngôn ngữ gì).

---

## 2. Bước 2 — Ghi lại Quyết định Kiến trúc (`docs/ADRs.md`)

Lập **5–8 bản ghi ngắn** theo chuẩn MADR gọn (cực ăn điểm khi vấn đáp/review kiến trúc):
- `ADR-01`: Lý do chọn Tech Stack BE & FE (và các phương án đã loại).
- `ADR-02`: Lý do chọn CSDL & chiến lược Migration (**1 người chủ Migration**).
- `ADR-03`: Kiến trúc Modular Monolith + Vertical Slices (BE) & Feature-Based Colocation (FE) + **Bảng ánh xạ 1-1 `PH1..PHn` → `modules/` & `features/`** + quy tắc ép ranh giới tự động.
- `ADR-04`: Chiến lược lưu file, thanh toán sandbox, múi giờ (`UTC` lưu trữ / `UTC+7` hiển thị) & xử lý tiền tệ (kiểu thập phân chính xác, cấm `float/double`).
- `ADR-05`: Bảo mật (Auth/RBAC/IDOR), Transaction/Locking/Idempotency & Observability (`traceId`, `/health`).
- `ADR-06` *(khuyến nghị)*: OpenAPI 3.1 Contract-First, Codegen Type/Client & MSW Mock song song BE–FE.

### Template mẫu sẵn dùng cho `docs/ADRs.md`
```markdown
# ARCHITECTURE DECISION RECORDS (ADRs) — <TÊN DỰ ÁN>

> **Phiên bản:** v1.0 | **Ngày khóa:** YYYY-MM-DD | **Chủ trì:** <Tech Lead>
> **Nguyên tắc:** Mọi thay đổi phá vỡ quyết định bên dưới phải tạo ADR mới đánh dấu `Supersedes ADR-XX`, không sửa âm thầm trong code.

## Bảng Tổng hợp Quyết định
| Mã | Quyết định | Trạng thái | Ngày | Ảnh hưởng chính |
|---|---|---|---|---|
| ADR-01 | Chọn Tech Stack BE/FE | Accepted | YYYY-MM-DD | Toàn repo |
| ADR-02 | Chọn CSDL & Quy trình 1 Migration Owner | Accepted | YYYY-MM-DD | `backend/database/` |
| ADR-03 | Modular Monolith + Vertical Slices & Feature-Based FE | Accepted | YYYY-MM-DD | Khóa 1-1 `PH1..PHn` |
| ADR-04 | Tiền tệ, Múi giờ, Upload & Thanh toán Sandbox | Accepted | YYYY-MM-DD | `shared/common`, `integrations` |
| ADR-05 | Auth/RBAC/IDOR, Concurrency/Locking & Observability | Accepted | YYYY-MM-DD | Toàn bộ Write Path |
| ADR-06 | OpenAPI 3.1 Contract-First + Type Codegen + MSW Mock | Accepted | YYYY-MM-DD | BE–FE Parallel Dev |

---

## ADR-01: Chọn Tech Stack Backend & Frontend
- **Trạng thái:** Accepted | **Ngày:** YYYY-MM-DD
- **Ngữ cảnh:** Nhóm gồm `<N>` thành viên, trình độ mạnh ở `<Ngôn ngữ A>`, thời gian triển khai `<M>` tuần, cần deploy ổn định chi phí thấp.
- **Quyết định:**
  - Backend: `<Framework + Runtime + ORM + Validator>`
  - Frontend: `<Framework + Server State + Form/Schema + UI Kit>`
- **Phương án đã loại & Lý do:**
  - `<Phương án B>`: Đường cong học tập cao, nhóm chưa có kinh nghiệm debug production.
  - `<Phương án C>`: Hệ sinh thái migration/validation rời rạc, tốn thời gian dựng boilerplate.
- **Hệ quả & Ràng buộc:** Toàn bộ thư viện tuân thủ Blueprint đã chốt; cấm cài thêm thư viện trùng chức năng nếu chưa qua PR review của Tech Lead.

## ADR-03: Ánh xạ 1-1 Phân hệ Nghiệp vụ (`PH1..PHn`) → Cấu trúc Code
| Mã PH | Tên Phân hệ (từ `DAC_TA_NGHIEP_VU.md`) | Backend Module | Frontend Feature | Bảng/Schema Sở hữu Chính | Chủ sở hữu |
|---|---|---|---|---|---|
| PH1 | `<VD: Định danh & Phân quyền>` | `modules/auth/` | `features/auth/` | `users`, `roles`, `refresh_tokens` | `<Thành viên A>` |
| PH2 | `<VD: Danh mục & Kho>` | `modules/catalog/` | `features/catalog/` | `products`, `inventory_items` | `<Thành viên B>` |
| PH3 | `<VD: Đơn hàng & Giao dịch>` | `modules/orders/` | `features/orders/` | `orders`, `order_items` | `<Thành viên C>` |

- **Luật Ranh giới Bắt buộc:**
  1. Module A **CẤM** import trực tiếp `domain/`, `features/` hoặc repository nội bộ của Module B — chỉ được gọi qua `modules/<B>/contracts/` (Public Interface + DTO).
  2. Frontend `features/<A>/` **CẤM** import chéo `features/<B>/` — chỉ chia sẻ qua `components/`, `lib/`, `stores/` hoặc ghép tại `app/`.
  3. Vi phạm ranh giới bị chặn tự động ngay trong CI (`<tên tool linter/arch-test của stack>`).

*(Lặp lại cùng khung 4 mục: Ngữ cảnh → Quyết định → Phương án đã loại → Hệ quả cho ADR-02, ADR-04, ADR-05, ADR-06.)*
```

---

## 3. Bước 3 — Kiến trúc Thư mục Chuẩn Chống Git Conflict (Thích ứng Mọi Ngôn Ngữ)

### A. Cấu trúc Root Repo (Chung cho mọi ngôn ngữ)
```text
<project-root>/
├── docs/                           # Nguồn chân lý (Single Source of Truth)
│   ├── DAC_TA_NGHIEP_VU.md         # Pha 0-1 (Khóa cứng PH1..PHn)
│   ├── ADRs.md                     # Pha 4
│   ├── API_CONTRACT.md             # Pha 4
│   ├── openapi.yaml                # OpenAPI 3.1 Spec (nguồn sinh Type/Client/MSW)
│   ├── diagrams/                   # Pha 2-3 theo từng nhóm thư mục riêng
│   │   ├── bfd/                    # Pha 2a: BFD_Overview.mmd, BFD_Detail_*.mmd
│   │   ├── usecases/               # Pha 2b: DAC_TA_USE_CASES.md + puml/{UseCase_Overview.puml,UC_PH*.puml}
│   │   ├── erd/                    # Pha 3a: ERD.mmd, GIAI_THICH_ENTITIES.md, StateMachines.mmd, STATE_MACHINES.md
│   │   ├── rdm/                    # Pha 3a: RDM.mmd (+ tùy chọn RDM.dbml)
│   │   ├── class/                  # Pha 3a: ClassDiagram_*.puml, CLASS_SPEC.md
│   │   ├── sequences/              # Pha 3b: SEQUENCE_INDEX.md + PH*/seq_*.puml (100% 1-1 mọi UC chính)
│   │   └── ui-spec/                # Pha 3c: UI_SPEC.md, Wireflow.mmd
│   └── plans/                      # Plan_WeekN.md, PhanCong_WeekN.md, Plan_Release.md
├── backend/                        # Modular Monolith + Vertical Feature Folders (tự đổi đuôi file theo stack)
├── frontend/                       # Feature-Based Colocation (tự đổi cấu trúc/đuôi file theo stack)
├── tests/
│   ├── playwright/                 # Playwright E2E + Backend API Specs (khớp 1-1 PH1..PHn, độc lập ngôn ngữ)
│   └── integration/                # (Nếu là CLI/Library/Engine thuần: Golden I/O fixtures & unit tests)
├── .github/workflows/ci.yml        # CI chạy lint + boundary + build + test trên mọi PR
├── docker-compose.yml              # Dựng DB (và Redis nếu có) local bằng 1 lệnh
├── .env.example                    # Danh sách đủ biến môi trường (giá trị rỗng, KHÔNG chứa secret)
├── SETUP.md                        # 5 bước chạy được toàn bộ dự án trong 5 phút
└── README.md
```

### B. Nguyên lý Kiến trúc `backend/` — Modular Monolith + Vertical Slices
> **Luật Khóa 1-1 với `PH1..PHn`:** Mỗi phân hệ `PHk` ánh xạ sang 1 thư mục module riêng (nếu gộp 2 phân hệ nhỏ phải ghi bảng mapping trong `docs/ADRs.md`).
> **Điểm vượt trội so với chia ngang (`Controllers/` + `Services/` đổ đống):** Mỗi người sở hữu trọn thư mục module của mình và **tự đăng ký DI/Router trong file riêng của module** → không ai phải sửa chung file khởi động (`Program.cs`, `app.ts`, `main.py`, `main.go`).

```text
backend/src/ (hoặc internal/ với Go, app/ với Python/Laravel)
├── main / Program / app            # Entry point siêu mỏng: chỉ gọi mount/register từng Module
├── shared/                         # Hạ tầng dùng chung (CHỈ Tech Lead sửa chính)
│   ├── common/                     # Result/Response chuẩn, Pagination, Clock/TimeProvider, MoneyHelper
│   ├── exceptions/                 # AppBusinessException + Global Error Middleware (kèm traceId)
│   ├── security/                   # JWT/Session, ActorContext, RBAC Guard, File Magic Bytes Validator
│   ├── database/                   # DB Connection, Migrations/ (CHỈ 1 NGƯỜI TẠO), Seeders/, Outbox
│   ├── integrations/               # PaymentAdapter, EmailAdapter, StorageAdapter, AIAdapter
│   └── observability/              # GET /health (ping DB), Structured JSON Logger
└── modules/                        # 1 folder = 1 phân hệ PHk (1 thành viên ôm 1-2 folder)
    ├── <module-name>/              # VD: auth/, catalog/, orders/, payments/
    │   ├── contracts/              # Public Interface + DTO cho module khác gọi (ranh giới DUY NHẤT)
    │   ├── domain/                 # Entities/Models, Enums, StateMachine Guard của module này
    │   ├── features/               # Vertical Slices: mỗi UC 1 folder (Route/Controller + Service/Handler + Validator + DTO)
    │   │   ├── <use-case-1>/
    │   │   └── <use-case-2>/
    │   └── module.<ext>            # Tự đăng ký DI + Router cho riêng module này
    └── ...
```

*Thích ứng tự nhiên theo các hệ Backend:*
- **Node.js (NestJS / Express TS):** `src/modules/<name>/features/<uc>/` (`controller.ts`, `service.ts`, `dto.ts`, `schema.ts`), `<name>.module.ts` / `<name>.router.ts`, `prisma/migrations/`.
- **ASP.NET Core (C#):** `Modules/<Name>/Features/<UC>/` (`Endpoint.cs`, `Handler.cs`, `Validator.cs`, `Dtos.cs`), `<Name>ModuleExtensions.cs`, EF Core `Migrations/` tập trung.
- **Spring Boot / Ktor (Java/Kotlin):** `com.<app>.modules.<name>.features.<uc>` + `package-info.java` / `contracts`, Flyway `resources/db/migration/`.
- **Python (FastAPI / Django):** `app/modules/<name>/features/<uc>/` (`router.py`, `service.py`, `schemas.py`), `alembic/versions/` (hoặc Django app migrations).
- **Go (Gin / Fiber):** `internal/modules/<name>/` (`handler.go`, `service.go`, `repo.go`, `dto.go`, `routes.go`) + `contracts/`, `migrations/`.
- **Rust (Axum / Actix):** `src/modules/<name>/` (`mod.rs`, `handlers.rs`, `service.rs`, `dto.rs`, `contracts.rs`) hoặc Cargo workspace crates, `migrations/` (`sqlx`).
- **PHP (Laravel):** `app/Modules/<Name>/` (`Controllers`, `Actions`, `Requests`, `DTOs`, `Contracts`, `routes.php`), `database/migrations/`.
- **C / C++ (CLI / Solver / Engine):** `include/<module>/` (public headers/contracts) + `src/<module>/` + `tests/` (`CMakeLists.txt`).

### C. Nguyên lý Kiến trúc `frontend/src/` — Feature-Based Colocation (Bulletproof Style)
> **Luật Khóa 1-1 với `PH1..PHn`:** Mỗi phân hệ `PHk` (và các màn hình `SCR-xx` tương ứng) nằm trọn trong 1 folder `features/<ten-phan-he>/`.
> **Luật phụ thuộc 1 chiều (ép bằng linter):** `components/lib/config/types` → `features/*` (**các feature CẤM import chéo nhau trực tiếp**) → `app/`.

```text
frontend/src/ (hoặc lib/ với Flutter)
├── app/                            # Entry point, global providers, router + Role Route Guards
├── components/
│   ├── ui/                         # Primitive UI kit dùng chung (Button, Input, Modal, Table, Badge)
│   ├── layouts/                    # PublicLayout, AuthLayout, DashboardLayout
│   └── feedback/                   # LoadingSkeleton, EmptyState, ErrorFallback, ConfirmDialog
├── config/                         # env validator, constants, permissions map
├── lib/                            # HTTP client + Auth interceptor, Query client, Date/Money formatters
├── stores/                         # Global client state (auth session, theme/sidebar)
├── testing/                        # Mock handlers (MSW) sinh từ OpenAPI Contract + test helpers
├── types/                          # Common types + generated OpenAPI types (`api.generated.ts`)
└── features/                       # LÕI KIẾN TRÚC — mỗi thành viên sở hữu trọn folder của mình
    └── <feature-name>/             # VD: auth/, catalog/, orders/
        ├── api/                    # API calls + query/mutation hooks (colocated)
        ├── components/             # UI components riêng của feature
        ├── schemas/                # Validation schemas (Zod / Vee / Form validators)
        ├── types/                  # Types/Interfaces riêng của feature
        ├── pages/                  # Màn hình tương ứng SCR-xx (xử lý đủ 4 state: Loading/Empty/Error/Success)
        └── index.<ext>             # Barrel file — CHỈ export public API của feature
```
*(Nếu dùng Next.js App Router / Nuxt / SvelteKit: các file route trong `app/` hoặc `routes/` chỉ là vỏ bọc mỏng 5–10 dòng import page component từ `src/features/<name>/`).*

### D. Ép Ranh Giới Tự Động (Automated Boundary Enforcement)
> Ranh giới bằng "lời hứa" sẽ vỡ sau 2 tuần. Bắt buộc ép bằng **trình biên dịch / linter / architecture test** ngay từ ngày đầu:

| Stack | Cơ chế ép ranh giới khuyến nghị | Quy tắc tối thiểu phải chặn ở CI |
|---|---|---|
| **TypeScript (Node / React / Vue / Svelte / RN)** | `eslint-plugin-boundaries` hoặc `no-restricted-imports` + `dependency-cruiser` | Cấm `modules/A` import sâu `modules/B/(domain\|features)` (chỉ cho `modules/B/contracts`). Cấm `features/A` import `features/B`. |
| **ASP.NET Core (C#)** | Access modifier `internal` + `NetArchTest.Rules` (trong project test) | Test `Types.InNamespace("Modules.A").ShouldNot().HaveDependencyOn("Modules.B.Domain")` fail build ngay khi vi phạm. |
| **Spring Boot (Java)** | `Spring Modulith` (`ApplicationModules.verify()`) hoặc `ArchUnit` | Chỉ package `..contracts..` được truy cập từ module khác; chặn circular dependency giữa các module. |
| **Python (FastAPI / Django)** | `import-linter` (khai báo contract trong `pyproject.toml`) | Khai báo `type = independence` giữa `app.modules.*` ngoại trừ `contracts`. |
| **Go** | Package `internal/` + `golangci-lint` (`depguard`) | Chặn import trực tiếp `internal/modules/<other>/repo` hoặc `domain`, chỉ cho phép `contracts`. |
| **Rust** | Cargo Workspace Crates hoặc `pub(crate)` + module visibility | `modules/<A>` không thể truy cập hàm/struct private của `modules/<B>`; chỉ public `contracts` mod. |
| **PHP (Laravel)** | `Deptrac` (`deptrac.yaml`) | Định nghĩa layer cho từng Module, chỉ cho phép phụ thuộc `Shared` và `OtherModule\Contracts`. |
| **C / C++** | Tách `include/<module>/` (public) vs `src/<module>/` (private) | Target trong CMake chỉ link public interface headers, không `#include` file nội bộ module khác. |
| **Database Layer** | Sở hữu bảng theo Module (hoặc PostgreSQL Schema riêng) | Module A **không tự `UPDATE`/`DELETE`** bảng thuộc quyền sở hữu của Module B; phải gọi qua `contracts/` của B. |

### E. Kiến trúc Hybrid Đa Ngôn Ngữ (Polyglot Multi-Service) & Outbound Resilience
1. **Khi dự án dùng ≥ 2 ngôn ngữ cho Backend / Engine** (VD: Web API bằng Go/Node/Java/.NET + **AI/OCR/Solver Engine bằng Python hoặc C++/Rust**):
   - Đặt cạnh nhau rõ ràng trong repo: `services/api-gateway/` + `services/ai-engine/` (hoặc `engine/`), dựng chung bằng 1 `docker-compose.yml`.
   - **Giao tiếp qua Contract tường minh:** OpenAPI REST, gRPC Protobuf, hoặc Queue (Redis/RabbitMQ) theo chuẩn payload thống nhất. **Tuyệt đối cấm 2 ngôn ngữ cùng ghi trực tiếp vào chung 1 bảng DB** bỏ qua service sở hữu bảng đó!
   - **Trace Correlation xuyên ngôn ngữ:** Mọi request từ FE → Service A → Service B bắt buộc truyền tiếp header **`X-Request-Id`** (hoặc W3C `traceparent`) để tra log nối đuôi được toàn tuyến.
2. **Luật Outbound Resilience (Bắt buộc cho MỌI ngôn ngữ khi gọi HTTP/gRPC ngoài):**
   - Mọi client gọi ra cổng thanh toán, Email, AI, hoặc service phụ **BẮT BUỘC đặt tường minh `connect_timeout` + `read_timeout`** (VD: 3–10 giây) — **cấm gọi HTTP mặc định không timeout** làm treo cạn connection pool!
   - Chỉ retry (tối đa 2–3 lần có exponential backoff + jitter) với thao tác đọc (`GET`) hoặc thao tác ghi đã có **`Idempotency-Key`**.

---

## 4. Bước 4 — Khóa Quy ước Kỹ thuật Chung, Concurrency & API Contract (`docs/API_CONTRACT.md`)

### 4.1 Bảng Quy đổi Kiểu ERD → Ngôn ngữ BE & DB (Đa Ngôn Ngữ)
*(Khi khởi tạo dự án, chỉ giữ lại cột đúng stack của nhóm trong `docs/API_CONTRACT.md`)*

| Kiểu logic ERD | SQL (PostgreSQL / SQL Server / MySQL) | TypeScript (Node) | C# (.NET) | Java/Kotlin | Python | Go | Rust | PHP | C/C++ | Quy tắc bắt buộc |
|---|---|---|---|---|---|---|---|---|---|---|
| **ID (`bigint`)** | `BIGINT` | `bigint` / `string` | `long` | `Long` | `int` | `int64` | `i64` | `int` (64-bit) | `int64_t` | Tránh `int32`; JSON serialize ID lớn thành `string` nếu vượt `2^53 - 1`. |
| **ID (`uuid`)** | `UUID` / `UNIQUEIDENTIFIER` | `string` (UUIDv7) | `Guid` | `UUID` | `uuid.UUID` | `uuid.UUID` | `uuid::Uuid` | `string` | `std::string` | Ưu tiên UUIDv7 (tăng dần theo thời gian, tốt cho index). |
| **Tiền tệ** | `NUMERIC(18,2)` / `DECIMAL(18,2)` | `Decimal.js` / minor `bigint` | `decimal` | `BigDecimal` | `Decimal` | `shopspring/decimal` | `rust_decimal::Decimal` | `bcmath`/`brick/money` | `int64_t` (đồng/cents) | **CẤM tuyệt đối `float`/`double`**. Làm tròn bằng 1 helper duy nhất. |
| **Thời gian** | `TIMESTAMPTZ` / `DATETIME2` | `Date` (ISO UTC `Z`) | `DateTimeOffset` | `Instant` / `OffsetDateTime` | `datetime` (tz UTC) | `time.Time` (UTC) | `chrono::DateTime<Utc>` | `CarbonImmutable` (UTC) | `int64_t` epoch / ISO UTC | **Lưu & truyền UTC (`Z`)**, chỉ đổi `UTC+7` khi hiển thị ở FE. |
| **Enum** | `VARCHAR(50)` + `CHECK` | `union string` | `string` (`HasConversion`) | `@Enumerated(STRING)` | `StrEnum` | `type Status string` | `enum` (`serde` string) | `BackedEnum : string` | `enum class` + map string | **Lưu chuỗi (string)**, KHÔNG lưu số `0,1,2` dễ lệch khi thêm enum. |
| **JSON Snapshot** | `JSONB` / `NVARCHAR(MAX)` / `JSON` | `Record<string, unknown>` | `string` / `JsonDocument` | `Map` / `JsonNode` | `dict` + Pydantic | `json.RawMessage` | `serde_json::Value` | `array` cast | `nlohmann::json` | Dùng lưu bất biến giá/chính sách tại thời điểm chốt đơn. |

### 4.2 Cấu trúc Lỗi JSON & HTTP Status Thống Nhất
Mọi lỗi từ Validation, Business Rule, Middleware hay Exception chưa bắt đều trả đúng 1 khung chuẩn (khuyến nghị tương thích RFC 9457 mở rộng nhẹ):
```json
{
  "code": "INSUFFICIENT_STOCK",
  "message": "Sản phẩm không đủ số lượng khả dụng.",
  "details": {
    "productId": "1042",
    "requested": 5,
    "available": 2
  },
  "traceId": "req-01JABC9XYZ..."
}
```
- `400 Bad Request`: Lỗi cú pháp / schema validation đầu vào (`VALIDATION_ERROR`, kèm mảng field lỗi trong `details`).
- `401 Unauthorized`: Thiếu token, token hết hạn hoặc không hợp lệ.
- `403 Forbidden`: Đã đăng nhập nhưng sai quyền RBAC, vi phạm IDOR (chạm dữ liệu người khác), hoặc tài khoản bị khóa.
- `404 Not Found`: Không tồn tại bản ghi (hoặc ID con không thuộc ID cha).
- `409 Conflict`: Xung đột trạng thái State Machine, trùng mã Unique, trùng lịch, xung đột đồng thời (`version` lệch / hết tồn).
- `422 Unprocessable Entity` *(tùy chọn)*: Dữ liệu đúng kiểu nhưng vi phạm quy tắc nghiệp vụ phức tạp (nếu không dùng `400`/`409`).
- `429 Too Many Requests`: Vượt Rate Limit.
- `500 Internal Server Error`: Lỗi hệ thống chưa lường trước (**tuyệt đối ẩn stack trace & câu SQL ở môi trường production**).
- `503 Service Unavailable`: Dịch vụ ngoài (thanh toán/email/AI) hoặc DB tạm không sẵn sàng.

### 4.3 Quy ước Phân trang & Sắp xếp Chuẩn
- **Offset Pagination (mặc định cho trang quản trị / danh sách vừa):**
  - Query: `?page=1&pageSize=20&sortBy=createdAt&sortDir=desc`
  - Ràng buộc server: `page >= 1`, `pageSize` mặc định `20`, giới hạn tối đa `100` (vượt chặn về `100` hoặc báo `400`).
  - Response: `{ "items": [...], "totalCount": 125, "page": 1, "pageSize": 20 }`.
  - **Bắt buộc khóa sort ổn định (Tie-breaker):** Luôn thêm `, id DESC/ASC` làm khóa phụ trong `ORDER BY` để tránh nhảy/trùng dòng giữa các trang.
- **Cursor Pagination (dùng cho feed dài / log / danh sách > 50k bản ghi thay đổi liên tục):**
  - Query: `?cursor=<opaque_base64>&limit=20` → Response `{ "items": [...], "nextCursor": "...", "hasMore": true }`.

### 4.4 Bảng So sánh & Chọn Cơ chế Khóa Đồng thời (Concurrency Control Matrix)
> **Luật sắt:** KHÔNG BAO GIỜ chỉ dùng `lock`/`mutex` trong RAM (sẽ vỡ khi chạy >= 2 instance hoặc restart) và KHÔNG BAO GIỜ đọc ngoài transaction rồi ghi không kiểm tra lại.

| Cơ chế | Cơ chế SQL / DB tiêu biểu | Khi nào BẮT BUỘC dùng | Rủi ro & Cách phòng ngừa | Ví dụ điển hình |
|---|---|---|---|---|
| **1. Unique / Partial Unique Index** | `CREATE UNIQUE INDEX ... WHERE status = 'ACTIVE'` | Ngăn bản ghi trùng lặp (email, mã chứng từ, 1 user chỉ có 1 đơn nháp, chống webhook/request trùng). | Bắt mã lỗi trùng khóa của DB (VD: PG `23505`, SQL Server `2601/2627`, MySQL `1062`) và map sang HTTP `409` hoặc trả kết quả idempotent cũ. | `Idempotency-Key`, mã đơn, 1 phòng 1 lịch active. |
| **2. Conditional Atomic `UPDATE`** | `UPDATE items SET qty = qty - @n WHERE id = @id AND qty >= @n AND status = 'OPEN'` | Trừ số lượng, đổi trạng thái 1 dòng đơn lẻ nhanh gọn, throughput cao, không giữ lock lâu. | Kiểm tra `rowsAffected == 1`; nếu `0` → đọc lại để phân biệt `404` vs `409`. Không dùng thay thế khi cần tính toán phức tạp trên nhiều bảng cùng lúc. | Trừ tồn kho đơn lẻ, chuyển trạng thái `PENDING → CONFIRMED`, trừ lượt voucher. |
| **3. Pessimistic Lock (Khóa bi quan)** | `SELECT ... FOR UPDATE` (PG/MySQL) hoặc `WITH (UPDLOCK, ROWLOCK)` (SQL Server) | Xung đột cao (nhiều người tranh cùng 1 tài nguyên) hoặc cần đọc-tính-ghi nhiều bảng liên quan trong cùng transaction. | **Deadlock & nghẽn pool!** Phòng ngừa: (a) Khóa nhiều ID theo **thứ tự tăng dần (`ORDER BY id ASC`)**; (b) Đặt `lock_timeout` (3–5s); (c) **CẤM gọi HTTP ngoài** khi đang giữ lock. | Đặt ghế/lịch trùng khung giờ, đối soát cọc/ví tiền, chốt đơn nhiều mặt hàng cùng lúc. |
| **4. Optimistic Lock (Khóa lạc quan)** | Cột `version INT` (hoặc `rowversion`/ETag): `UPDATE ... SET ..., version = version + 1 WHERE id = @id AND version = @v` | Đọc nhiều – ghi ít, form chỉnh sửa của nhân viên (tránh "last write wins" ghi đè nhau âm thầm). | Khi xung đột tăng cao phải trả `409 Conflict` kèm thông báo tải lại dữ liệu (hoặc retry tối đa 2–3 lần có jitter ở tác vụ nội bộ). | Sửa hồ sơ sản phẩm, cập nhật thông tin đơn nháp, chỉnh cấu hình. |

### 4.5 Quy chuẩn Idempotency Key & Transactional Outbox (Gọi Dịch vụ Ngoài An Toàn)
1. **Idempotency Key cho các thao tác tạo đơn / thanh toán / hoàn tiền:**
   - Client gửi header `Idempotency-Key: <UUIDv4>` cho mỗi thao tác ghi nhạy cảm (tạo đơn, thu tiền, hoàn tiền).
   - Server lưu bảng `idempotency_keys(key, actor_id, request_hash, response_status, response_body, created_at)` với `UNIQUE(key, actor_id)`.
   - Nếu trùng `key` + cùng `request_hash` → trả lại đúng `response_body` đã lưu (không chạy lại side-effect); nếu trùng `key` nhưng khác `request_hash` → trả `409 IDEMPOTENCY_KEY_REUSED`.
2. **Không bao giờ giữ DB Transaction mở khi gọi dịch vụ ngoài (Gateway / Email / Storage / AI):**
   - **Bước 1 (Tx 1):** Lưu bản ghi nghiệp vụ ở trạng thái trung gian (VD: `PAYMENT_PENDING`) + ghi mã tương quan `requestId` (hoặc dòng vào bảng `outbox_messages`) → **COMMIT**.
   - **Bước 2 (Ngoài Tx):** Gọi HTTP tới dịch vụ ngoài (hoặc để Background Worker đọc bảng `outbox_messages` và gửi).
   - **Bước 3 (Tx 2):** Nhận phản hồi/webhook (đã xác minh chữ ký HMAC/hash ở server) → mở transaction mới, khóa bản ghi → cập nhật trạng thái cuối idempotent.
   - **Luật Timeout:** Timeout gọi cổng thanh toán **KHÔNG đồng nghĩa thất bại** → giữ trạng thái chờ đối soát và dùng lại đúng `requestId` cũ để query trạng thái, tuyệt đối không tự sinh `requestId` mới gây thu trùng.

### 4.6 Template mẫu sẵn dùng cho `docs/API_CONTRACT.md` (OpenAPI 3.1 Contract-First)
> **Quy trình Contract-First + MSW:** Chốt `docs/API_CONTRACT.md` + `docs/openapi.yaml` (OpenAPI 3.1) → Sinh type & HTTP client tự động cho FE (`openapi-typescript`/`orval`/`openapi-generator`) → Sinh handler **MSW** trong `frontend/src/testing/` để FE code song song từ Day 1 → Kiểm tra **Contract Drift** trong CI để đảm bảo BE thực tế luôn khớp spec.

```markdown
# API CONTRACT — <TÊN DỰ ÁN>

> **Base URL:** `/api/v1` | **OpenAPI Spec:** `docs/openapi.yaml` (OpenAPI 3.1.0)
> **Versioning:** URI Versioning (`/api/v1/...`). Mọi breaking change (xóa field, đổi kiểu, đổi mã lỗi) phải thông báo trước và nâng version hoặc giữ tương thích ngược.
> **Auth:** `Authorization: Bearer <access_token>` (hoặc HttpOnly SameSite Cookie nếu chọn Session).
> **Content-Type:** `application/json; charset=utf-8` (Upload dùng `multipart/form-data`).
> **Headers chuẩn:** `X-Request-Id` (trace), `Idempotency-Key` (bắt buộc cho các POST thanh toán/tạo đơn nhạy cảm).

## 1. Quy ước Chung (Error, Pagination, Time, Money)
- **Error Envelope:** `{ "code": string, "message": string, "details"?: object, "traceId": string }`
- **Paged Envelope:** `{ "items": T[], "totalCount": number, "page": number, "pageSize": number }`
- **DateTime:** ISO-8601 UTC (`"2026-04-12T08:30:00Z"`).
- **Money:** `<string decimal "150000.00" hoặc integer VND 150000 — khóa cố định 1 kiểu duy nhất cho toàn dự án>`.

## 2. Danh mục Endpoint theo Phân hệ (`PH1..PHn`)

### PH1 — `<Tên Phân hệ 1>` (`modules/auth`)
| Method | Endpoint | Role / Auth | Request DTO | Response DTO (Success) | Error Codes |
|---|---|---|---|---|---|
| POST | `/api/v1/auth/login` | Public | `LoginRequest` | `200 AuthResponse` | `400`, `401 INVALID_CREDENTIALS`, `403 ACCOUNT_LOCKED` |
| GET | `/api/v1/auth/me` | Authenticated | — | `200 UserProfileDto` | `401`, `403 ACCOUNT_LOCKED` |

### PH2 — `<Tên Phân hệ 2>` (`modules/<name>`)
| Method | Endpoint | Role / Auth | Request DTO | Response DTO (Success) | Error Codes |
|---|---|---|---|---|---|
| GET | `/api/v1/<resources>` | `STAFF, ADMIN` | Query `page, pageSize, keyword, status` | `200 PagedResult<ResourceSummaryDto>` | `400`, `401`, `403` |
| POST | `/api/v1/<resources>` | `CUSTOMER` | Header `Idempotency-Key` + `CreateResourceRequest` | `201 ResourceDetailDto` | `400`, `401`, `403`, `409` |
| POST | `/api/v1/<resources>/{id}/confirm` | `STAFF` | `ConfirmResourceRequest` | `200 ResourceDetailDto` | `400`, `403`, `404`, `409 INVALID_STATE` |

*(Lặp lại cho toàn bộ `PH1..PHn`. Cấm dùng endpoint `PUT /status` chung cho phép nhảy trạng thái tự do.)*

## 3. Chiến lược Mock & Codegen FE
- Sinh types từ OpenAPI: `<VD: npm run gen:api — gọi openapi-typescript ../docs/openapi.yaml -o src/types/api.generated.ts>`
- Mock song song Day 1–2: bật `VITE_ENABLE_MOCK=true` (MSW intercept các route trong `src/testing/handlers/`). Tắt cờ này từ Day 3 để nối BE thật.
```

---

## 5. Bước 5 — Dựng Base Code, Golden Reference, CI Đa Ngôn Ngữ & `SETUP.md`

Tech Lead dựng sẵn và đẩy lên `main` **TRƯỚC KHI chia Sprint 1**:
1. **1 Module Mẫu chuẩn (Golden Reference)** chạy thông suốt DB → BE (1 Vertical Slice hoàn chỉnh có Validator + State Guard + Error Middleware + Structured Logger kèm `traceId` + Unit/Integration Test) → FE (1 màn hình hoàn chỉnh có Query/Mutation hook + Form Schema + xử lý đủ 4 trạng thái `Loading / Empty / Error / Success` + MSW mock).
2. **`GET /health`** trả `200` khi ứng dụng + DB ping thông (trả `503` khi mất kết nối DB).
3. **`.env.example`**, **`docker-compose.yml`**, **Linter/Formatter + Boundary rules**, **Pre-commit hooks** (`husky` + `lint-staged` cho JS/TS hoặc `pre-commit` framework cho Python/Go/đa ngôn ngữ để chặn commit secret & code lỗi lint ngay từ máy dev).
4. Khuyến khích **deploy sớm bản khung rỗng** lên Cloud (Render/Railway/Fly.io/Vercel) ở Tuần 0–1 để dẹp trước lỗi CORS/env/DB.

### 5.1 Mẫu `.github/workflows/ci.yml` Đa Ngôn Ngữ (Sẵn sàng thay thế theo Stack)
```yaml
name: CI — Build, Lint, Boundary & Test

on:
  pull_request:
    branches: [main, develop]
  push:
    branches: [main]

concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true

jobs:
  backend-ci:
    name: Backend Lint, Boundary & Test
    runs-on: ubuntu-latest
    services:
      # Bật service DB thật cho Integration Test (đổi sang mysql/mssql nếu dự án dùng DB khác)
      postgres:
        image: postgres:16-alpine
        env:
          POSTGRES_USER: app
          POSTGRES_PASSWORD: app
          POSTGRES_DB: app_test
        ports: ["5432:5432"]
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
    defaults:
      run:
        working-directory: backend
    steps:
      - uses: actions/checkout@v4

      # --- CHỌN 1 BLOCK ĐÚNG STACK BACKEND CỦA DỰ ÁN ---
      # [Node/TS]: actions/setup-node@v4 (node-version: 22, cache: npm)
      #   run: npm ci && npm run lint && npm run typecheck && npx prisma migrate deploy && npm test
      # [.NET]: actions/setup-dotnet@v4 (dotnet-version: '8.0.x' or '9.0.x')
      #   run: dotnet restore && dotnet format --verify-no-changes && dotnet build --no-restore && dotnet test --no-build
      # [Java/Spring]: actions/setup-java@v4 (distribution: temurin, java-version: '21')
      #   run: ./mvnw verify   # (hoặc ./gradlew check — gồm Checkstyle + ArchUnit/Modulith + JUnit)
      # [Python/FastAPI]: actions/setup-python@v5 (python-version: '3.12')
      #   run: pip install -r requirements-dev.txt && ruff check . && lint-imports && pytest
      # [Go]: actions/setup-go@v5 (go-version: '1.23')
      #   run: golangci-lint run && go test -race ./...
      # [PHP/Laravel]: shivammathur/setup-php@v2 (php-version: '8.3')
      #   run: composer install --no-interaction && ./vendor/bin/pint --test && ./vendor/bin/deptrac && php artisan test

      - name: Run Backend Checks
        env:
          DATABASE_URL: postgres://app:app@localhost:5432/app_test
        run: echo "Thay bằng lệnh đúng stack ở trên"

  frontend-ci:
    name: Frontend Lint, Typecheck & Build
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: frontend
    steps:
      - uses: actions/checkout@v4
      # [Web React/Vue/Angular/SvelteKit]: actions/setup-node@v4 (node-version: 22)
      #   run: npm ci && npm run lint && npm run typecheck && npm test -- --run && npm run build
      # [Flutter]: subosito/flutter-action@v2
      #   run: flutter pub get && flutter analyze && flutter test
      - name: Run Frontend Checks
        run: echo "Thay bằng lệnh đúng stack FE ở trên"

  openapi-contract-check:
    name: OpenAPI 3.1 Spec Lint
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Validate docs/openapi.yaml
        run: npx --yes @redocly/cli lint docs/openapi.yaml

  # Tầng E2E Sharding (khi có >= 6 phân hệ): tách Backend API + 5 Shards Frontend chạy song song + 1 job merge HTML Report
  e2e-api:
    needs: [backend-ci]
    if: github.event_name == 'push' || contains(github.event.pull_request.labels.*.name, 'run-e2e')
    runs-on: ubuntu-latest
    services:
      db:
        image: postgres:16
        env: { POSTGRES_USER: app, POSTGRES_PASSWORD: app, POSTGRES_DB: app_e2e }
        ports: ["5432:5432"]
        options: >-
          --health-cmd pg_isready --health-interval 5s --health-timeout 5s --health-retries 10
    steps:
      - uses: actions/checkout@v4
      - name: Setup Node & Playwright
        run: cd tests/playwright && npm ci && npx playwright install --with-deps chromium
      - name: Run Backend API Playwright Specs
        env: { CI: "true", PLAYWRIGHT_BLOB_OUTPUT_DIR: "blob-report/api" }
        run: cd tests/playwright && npx playwright test --project=backend --reporter=list,blob
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: blob-report-api
          path: tests/playwright/blob-report/api/*.zip

  e2e-frontend:
    needs: [backend-ci, frontend-ci]
    if: github.event_name == 'push' || contains(github.event.pull_request.labels.*.name, 'run-e2e')
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false
      matrix:
        shard: [1, 2, 3, 4, 5]     # Chia 10 phân hệ → 5 shard song song (mỗi shard ~2 phân hệ + DB riêng)
    services:
      db:
        image: postgres:16
        env: { POSTGRES_USER: app, POSTGRES_PASSWORD: app, POSTGRES_DB: app_e2e }
        ports: ["5432:5432"]
        options: >-
          --health-cmd pg_isready --health-interval 5s --health-timeout 5s --health-retries 10
    steps:
      - uses: actions/checkout@v4
      - name: Setup Node & Playwright
        run: cd tests/playwright && npm ci && npx playwright install --with-deps chromium
      - name: Run Frontend E2E Shard ${{ matrix.shard }}/5
        env: { CI: "true", PLAYWRIGHT_BLOB_OUTPUT_DIR: "blob-report/shard-${{ matrix.shard }}" }
        run: cd tests/playwright && npx playwright test --project=frontend --shard=${{ matrix.shard }}/5 --reporter=list,blob
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: blob-report-shard-${{ matrix.shard }}
          path: tests/playwright/blob-report/shard-${{ matrix.shard }}/*.zip

  e2e-merge-report:
    needs: [e2e-api, e2e-frontend]
    if: always() && (needs.e2e-api.result != 'skipped' || needs.e2e-frontend.result != 'skipped')
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/download-artifact@v4
        with:
          pattern: blob-report-*
          path: all-blob-reports
          merge-multiple: true
      - name: Merge toàn bộ Blob Reports thành 1 HTML Report duy nhất
        run: |
          cd tests/playwright && npm ci
          npx playwright merge-reports --reporter=html ../../all-blob-reports
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: playwright-merged-html-report
          path: tests/playwright/playwright-report/
```

### 5.2 Mẫu Cấu trúc `SETUP.md` (5 Bước Chạy Được Trong 5 Phút)
````markdown
# HƯỚNG DẪN CÀI ĐẶT & CHẠY DỰ ÁN TRONG 5 PHÚT

## 1. Yêu cầu môi trường (Prerequisites)
- Docker Desktop (hoặc Docker Engine + Compose v2)
- Runtime BE: `<VD: Node 22 / .NET 9 SDK / JDK 21 / Python 3.12 / Go 1.23 / PHP 8.3>`
- Runtime FE: `<VD: Node 22 + pnpm/npm / Flutter 3.x>`

## 2. Clone & Cấu hình Biến môi trường
```bash
git clone <repo-url>
cd <project-root>
cp .env.example .env
cp backend/.env.example backend/.env      # (nếu tách env)
cp frontend/.env.example frontend/.env    # (nếu tách env)
```
*(Không commit file `.env`. Liên hệ Tech Lead để nhận Sandbox key nếu chạy thanh toán/upload thật.)*

## 3. Khởi động Hạ tầng Local (DB / Redis)
```bash
docker compose up -d
```

## 4. Chạy Migration & Seed Dữ liệu Mẫu
```bash
cd backend
<Lệnh cài dependencies của stack>
<Lệnh chạy migration trên DB sạch>
<Lệnh seed tài khoản mẫu: Admin / Staff / Customer>
```
**Tài khoản mẫu (chỉ dùng cho Local/Dev):**
- Admin: `admin@example.local` / `<Mật khẩu dev seed>`
- Staff: `staff@example.local` / `<Mật khẩu dev seed>`
- Customer: `customer@example.local` / `<Mật khẩu dev seed>`

## 5. Chạy Backend, Frontend & Kiểm tra Sống
- **Backend:** `<lệnh start dev>` → kiểm tra `GET http://localhost:<BE_PORT>/health` trả `200 OK` và Swagger/OpenAPI tại `/docs` (hoặc `/swagger`).
- **Frontend:** `cd frontend && <lệnh start dev>` → mở `http://localhost:<FE_PORT>`.
- **Chạy Test:** `<lệnh test BE>` | `<lệnh test FE>` | `npx playwright test` (E2E).

## 6. Xử lý Lỗi Hay Gặp (Troubleshooting)
- **Trùng port DB (`5432`/`3306`/`1433`):** Đổi port host trong `docker-compose.yml` và cập nhật `DATABASE_URL` trong `.env`.
- **Lỗi CORS ở FE:** Kiểm tra biến `CORS_ORIGINS` trong `backend/.env` đã khớp origin `http://localhost:<FE_PORT>` chưa.
- **Lỗi lệch Migration sau khi `git pull`:** Chạy lệnh reset DB local + migrate + seed lại từ đầu.
````

### 5.2b Mẫu File Hiến Pháp Dự Án `AGENTS.md` (Project Constitution — Đặt ở gốc Repo)
> Học theo **GitHub Spec-Kit** & **Kiro Steering**: Tạo 1 file `AGENTS.md` (hoặc `GEMINI.md`) ~35 dòng ngay tại thư mục gốc để mọi thành viên và mọi AI agent đọc là tuân thủ 100% stack, lệnh chạy thật và các luật bất biến của dự án.

````markdown
# AGENTS.md — Hiến pháp Kỹ thuật Dự án <TÊN DỰ ÁN>

- **Stack thực tế:** BE: `<VD: Go Gin + PostgreSQL + sqlc>` | FE: `<VD: Vue 3 + Pinia + Tailwind>` | Test: `Playwright`
- **Lệnh xác minh bắt buộc (chạy trước khi mở PR):**
  - Build/Type-check: `<lệnh thật>` | Lint/Boundary: `<lệnh thật>` | Test: `<lệnh thật>` | Migrate: `<lệnh thật>`
- **Bản đồ Phân hệ 1-1 (`PH1..PHn`):** `PH1 → modules/auth + features/auth` | `PH2 → ...`
- **7 Luật Sắt Bất Biến:**
  1. Khớp 1-1 `docs/diagrams/rdm/RDM.mmd` (`docs/diagrams/erd/ERD.mmd` & `GIAI_THICH_ENTITIES.md`) & `docs/openapi.yaml` (cấm tự thêm cột/endpoint ngoài spec).
  2. Tiền dùng `<Decimal/BigDecimal/minor_unit>` (cấm `float`); thời gian lưu/truyền **UTC**, hiển thị `UTC+7`.
  3. Chỉ `<Tên Migration Owner>` tạo DB Migration mới; cấm sửa file migration cũ đã merge.
  4. Giao tiếp liên module **chỉ qua `contracts/`**; FE `features/*` cấm import chéo nhau.
  5. Mọi thao tác nhạy cảm (tồn kho/lịch/tiền) phải dùng Lock DB + `Idempotency-Key` + State Machine Guard (`409`); **cấm giữ DB transaction mở khi gọi HTTP ngoài** (mọi HTTP client phải có `timeout`).
  6. Bảo mật 3 lớp ở BE (AuthN + RBAC/IDOR + kiểm tra tài khoản chưa bị khóa); không commit `.env`/secret.
  7. Mọi thay đổi yêu cầu phải cập nhật `docs/` trước khi sửa code; ghi bài học/bẫy mới của stack tại đây.
````

### 5.3 Checklist Nghiệm thu Base Code + Golden Reference (Trước khi chia Sprint 1)
> **Cổng cứng:** Chỉ được bắt đầu chia task Sprint 1 khi **100% mục dưới đây đã xanh**:

- **Hạ tầng & Repo:**
  - [ ] Một thành viên **khác Tech Lead** làm theo đúng `SETUP.md` trên máy sạch và chạy được toàn bộ dự án trong ≤ 10 phút.
  - [ ] `docker compose up -d` dựng DB sạch có healthcheck; `.env.example` đủ 100% biến cần thiết và **0 secret thật** bị commit.
  - [ ] Nhánh `main` đã bật Branch Protection (yêu cầu PR + CI xanh mới được merge).
- **Database & Migration:**
  - [ ] Đã chỉ định rõ **1 Migration Owner** trong `docs/ADRs.md`.
  - [ ] Migration khởi tạo chạy mượt từ DB trống 100%, có script Seed tài khoản/dữ liệu mẫu chạy lặp lại được (idempotent seed).
- **Backend Golden Reference:**
  - [ ] `GET /health` kiểm tra kết nối DB thật (rút DB → trả `503`).
  - [ ] 1 Vertical Slice mẫu hoàn chỉnh có: Validator đầu vào → Auth/RBAC Guard → Service (Transaction + Business Exception) → DTO Output sạch (không lộ ORM Entity) → Global Error Middleware trả đúng `{ code, message, details, traceId }` + Structured JSON Log có `traceId`.
  - [ ] Module tự đăng ký DI/Router trong file riêng; có ít nhất 1 Unit Test + 1 Integration Test chạy xanh.
- **Frontend Golden Reference:**
  - [ ] 1 màn hình mẫu trong `features/<golden>/` có: HTTP Client + Auth Interceptor + Query/Mutation hook + Form Schema khớp BE + xử lý đủ **4 trạng thái (`Loading / Empty / Error / Success`)** + invalidate cache sau mutation.
  - [ ] Chế độ Mock (`MSW`) chạy được độc lập khi tắt BE.
- **Contract, Boundary & CI:**
  - [ ] `docs/ADRs.md`, `docs/API_CONTRACT.md`, `docs/openapi.yaml` đã được commit; Redocly/OpenAPI lint xanh.
  - [ ] Linter + Boundary Enforcement chặn thành công khi thử cố tình import chéo nội bộ giữa 2 module/feature.
  - [ ] `.github/workflows/ci.yml` chạy xanh 100% trên 1 PR thử nghiệm.

---

## 6. Đầu ra & Cổng duyệt (Gate)
- **Tài liệu bắt buộc:** `docs/ADRs.md`, `docs/API_CONTRACT.md` (+ `docs/openapi.yaml`), `SETUP.md`.
- **Mã nguồn khung (khi được yêu cầu khởi tạo repo):** `docker-compose.yml`, `.env.example`, `.github/workflows/ci.yml`, khung `backend/` + `frontend/` kèm **Golden Reference** đạt Checklist 5.3.
- Dừng chờ người dùng duyệt (`Accept`), sau đó chuyển sang **`/ooad-sdlc sprint-plan`**.
