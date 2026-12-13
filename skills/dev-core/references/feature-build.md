# TRIỂN KHAI TÍNH NĂNG (`feature-build`)

> Xây 1 lát cắt dọc hoàn chỉnh (Polyglot) kiến trúc sạch, ít code thừa, tự kiểm thực tế + Video UI.

## 1. Nạp Ngữ Cảnh Chọn Lọc
> **Pre-Flight (`deep-clarify` `light`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`light`** tập trung làm rõ: điểm mở biên, thư viện/SDK mới, hành vi ngoại lệ hoặc ranh giới caller khi chưa có spec khóa. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock inline và DỪNG chờ `Accept` nếu đụng ≥ 2 module; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

- **Tự nhận diện Spec:** `docs/plans/*.md` → đọc đúng task + tra `[Refs: ...]` bằng `rg` (`<= 150 dòng`); `docs/MINI_SPEC.md` / `docs/PIPELINE_SPEC.md` → đọc Phạm vi, Invariants, Non-Goals, I/O Contract; không có spec → bám thẳng yêu cầu người dùng kết hợp Pre-Flight trên.
- **Định vị ít token:** `rg -n` / `Select-String` (`<= 150 dòng`) hoặc `graphify query --budget 1500` (nếu có `graphify-out/`). Đọc 1 Golden Reference của repo để kế thừa quy ước thư mục & error shape.

## 1.5. Mini Code Blueprint (BẮT BUỘC Trước Code Mới)
*(Task ≥ 2 file / đổi schema / logic phức tạp → lập theo khung 10 dòng dưới, dừng chờ duyệt nếu ≥ 2 module hoặc chưa có spec. Script `≤ 150–200 dòng` ít logic giữ 1–2 file có hàm pure lên đầu).*

```markdown
### Mini Code Blueprint — <Tên tính năng>
- **OOAD Lite (Domain & Invariants):**
  - Entities / Value Objects: `<VD: ScheduleSlot, CourseGroup>`
  - State Transitions hợp lệ: `<VD: DRAFT -> CONFIRMED -> CANCELLED (cấm nhảy ngược)>`
  - Invariants bất biến: `<VD: total >= 0, endMin > startMin, Read-Only GUARD-01>`
- **Cấu trúc Vertical Slice (trần ≤ 250–300 dòng/file, cấm God-file & utils rác):**
  - `contracts/` (hoặc đầu file): `<DTO / Types / Interface công khai>`
  - `core/`: `<Pure logic 0 I/O — tính toán, state transition, validation domain>`
  - `shell/` hoặc `adapters/` + `ui/`: `<DB/HTTP/Storage/UI mỏng chỉ gọi core>`
- **Tác động & Bảo mật:** `<Caller bị ảnh hưởng | Tag [Sec: IDOR/RBAC/Mass Assignment]>`
- **Kế hoạch Kiểm chứng (`test-code`):** `<Pure Core Unit + API/Int + Video UI nếu có UI>`
```

## 2. Triển Khai Code Sạch
- **Pure Core vs Imperative Shell:** Lõi tính toán/state/parser nhận `(input, config, nowUtc)` → output xác định (0 DB/HTTP/DOM/global). Shell chỉ: *Parse biên → gọi Core → side-effect*.
- **OOAD Lite & Comment:** *Make Illegal States Unrepresentable* (enum/union thay chuỗi cờ `isLoading/isError` mâu thuẫn); *Parse, Don't Validate*; public exports lên đầu file; comment tiếng Việt giải thích *tại sao* cho logic phức tạp/tiền/lock/`shortcut:`.
- **Checklist BE / Core Engine** *(CLI/AI bỏ qua Auth nếu N/A)*:
  - [ ] Chỉ giao tiếp liên module qua `contracts/`, không chọc bảng/file nội bộ module khác.
  - [ ] Validate + **allowlist field** ở biên (chống Mass Assignment: `role`, `status`, `price`, `ownerId`).
  - [ ] Identity từ token/session; kiểm đủ **RBAC + IDOR (quyền sở hữu)** + trạng thái khóa tài khoản.
  - [ ] State sai trả `409`; concurrency tiền/kho/lịch dùng transaction + khóa (`FOR UPDATE`/atomic conditional `UPDATE`/optimistic `version`); **0 gọi API ngoài trong DB tx**; hỗ trợ `Idempotency-Key`.
  - [ ] Chống N+1 (`JOIN`/`WHERE IN`), giới hạn `pageSize`, `connect/read timeout` outbound, 0 lộ stacktrace/SQL.
- **Checklist FE / UI** *(khi có giao diện)*:
  - [ ] Tách theo slice (`features/<ten>/`), CSS tách `tokens`/`base`/`<slice>` (`≤ 250 dòng/file`); logic ở `core/`, cấm `innerHTML` nối dữ liệu người dùng.
  - [ ] Đủ 4 trạng thái: `Loading` (skeleton + disable chống double-submit), `Empty` (chưa có dữ liệu vs không khớp lọc), `Error` (rõ cách sửa + thử lại, 0 stacktrace), `Success`.
  - [ ] A11y (`label`/`aria-label`, `Esc` đóng modal) + Desktop (`1440px`) & Mobile (`375px`). *(UI mới: Soft Hook `quick-ship` (`ui-studio`) hoặc `frontend-design` nếu có; nếu chạy độc lập, tự áp dụng tách CSS tokens/component ≤ 250 dòng, dữ liệu thật 0 Lorem Ipsum, 4 trạng thái UI & Video Evidence.)*
- **Self-Review Diff Pass (`git diff --stat`):** (1) Không file > 300 dòng, 0 I/O trong `core/`; (2) Caller khớp; (3) Đủ edge-case/invariant; (4) 0 secret/debug log/abstraction thừa.

## 3. Kiểm Chứng (`references/test-code.md`) & Báo Cáo
- **Build/Lint nhanh theo stack:** JS/TS (`npm run lint; npm run build` / `tsc --noEmit`) | .NET (`dotnet build --no-restore`) | Python (`ruff check .; pytest -q`) | Go (`go vet ./...; go test ./...`) | Rust (`cargo check; cargo clippy`) | PowerShell (`Invoke-ScriptAnalyzer` / test Pester).
- Chạy Build/Type-check/Lint xanh + Test 3 tầng (Pure Core Unit + Integration/Security Smoke + Video UI theo ngưỡng tại `tests/evidence/videos/feature/`).
- Chỉ chạy `graphify update .` khi thêm/xóa file hoặc đổi chữ ký công khai; chỉ cập nhật `API_CONTRACT.md`/`README.md` khi đổi contract.
- **Báo cáo cuối:** Tóm tắt + diff ngắn + link file/test/evidence; chốt **1–2 dòng** phần bỏ qua/chưa kiểm & rủi ro.
