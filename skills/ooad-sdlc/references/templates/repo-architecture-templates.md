# TEMPLATES — PHA 4: REPO ARCHITECTURE & API CONTRACT (`repo-architecture-templates`)

> **Chỉ nạp sau khi đã khóa Decision Lock ở `references/repo-architecture.md`.** Trích nguyên văn 100% bảng Polyglot, quy đổi kiểu ERD, `ADRs.md`, `API_CONTRACT.md`, `ci.yml` (3 tầng E2E Sharding), `SETUP.md` & `AGENTS.md`.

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

---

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
