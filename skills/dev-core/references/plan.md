# `/dev-core plan` — Lập Kế Hoạch Thực Thi Cho Repo Có Sẵn / Không Cần OOAD

> **Độc lập 100% với `ooad-sdlc`:** Không yêu cầu `ERD/RDM/UC/Seq`. Lập kế hoạch trực tiếp từ **code thật** cho 4 kịch bản: **Bug-Bash / Stabilization**, **Feature còn thiếu (brownfield)**, **Team nhiều người**, hoặc **Solo**.
> **Xuất mặc định:** Trả thẳng bản Plan ngay trong chat/artifact (giống `/plan`, **không tự ghi rác vào repo**). Chỉ lưu `docs/plans/PLAN_<slug>.md` khi user yêu cầu xuất file để gửi team.

---

## 0. Pre-Flight & Quét Code Thật (Bắt buộc trước khi viết Plan)

1. **Làm rõ (`deep-clarify` `targeted`):** Ưu tiên gọi `/deep-clarify` chế độ `targeted` để khóa:
   - Chế độ **Team** (`≥ 2` người + quỹ giờ + ai giữ file chung) hay **Solo** (giờ rảnh thực tế trừ 20% buffer).
   - Mục tiêu đợt: **Fix bug / Stabilization**, **Build feature thiếu**, hay **hỗn hợp**.
   - Phạm vi `In-Scope` / `Out-of-Scope`, môi trường test, và danh sách lỗi/yêu cầu ưu tiên.
   - *(Bỏ qua phỏng vấn chỉ khi user nói rõ `fast mode / tự quyết` — vẫn phải ghi rõ giả định ở đầu Plan.)*
2. **Định vị repo thật (Anti-Conflict):**
   - Dùng `graphify query`/`affected` (nếu có `graphify-out/`) hoặc `git grep -n` / `rg -n "<pattern>" .` (bắt cả chuỗi động HTML/CSS/route/config).
   - Xác định rõ **file dùng chung / điểm nóng dễ conflict** (`Migration`, route tổng, schema/DTO dùng chung, `config/.env`, store toàn cục).
   - Chỉ đọc lát cắt `≤ 150 dòng` quanh điểm tác động; không đoán tên file hay hàm khi chưa kiểm chứng.

---

## 1. Cấu Trúc Bản Plan (Team & Solo)

### 1.1 Phần Đầu Chung (Mọi Plan đều có)
- **Mục tiêu & Ranh giới đợt:** `In-Scope` | `Out-of-Scope` | Giả định (nếu có) | Nguồn đã quét (files/endpoints).
- **Cut-list `P0 / P1 / P2`:**
  - `P0 (Blocker)`: Chết luồng chính, sai tiền/kho/bảo mật, không demo được → giữ 100%.
  - `P1 (Major)`: Nghiệp vụ phụ, lỗi UI nặng, timeout/fallback thiếu → làm nếu kịp.
  - `P2 (Minor)`: Chỉnh nhỏ, text/spacing, nợ kỹ thuật không gấp → cắt trước khi hết giờ.

### 1.2 Team Mode (≥ 2 người)
- **Bảng phân công & Chống conflict Git:** `Người | Mảng/Module | File/Route sở hữu | Task | Phụ thuộc`.
- **Luật sở hữu cứng:**
  - Gom các task **đụng chung 1 file/module cho cùng 1 người** (tránh 2 người sửa chung file rồi conflict).
  - Chỉ định **1 người duy nhất giữ file nền** (`Migration`, route tổng, config chung, contract dùng chung).
- **Nhịp phối hợp:** Chốt contract/blocker trước → **Checkpoint 48h** (mở Draft PR build xanh để gỡ kẹt sớm) → Đóng băng tính năng mới ở ngày cuối → Regression E2E demo.
- **Câu giao việc:** 2 dòng/người (nhiệm vụ chính + nhánh git + điều kiện xong).

### 1.3 Solo Mode
- Bỏ ceremony nhóm (phân công, checkpoint 48h).
- Có **Timebox** (giờ rảnh − 20% buffer), xếp hàng đợi theo **`P0 → P1 → P2 × mở khóa demo sớm`**.
- Có **`Parking Lot`**: ý tưởng nảy sinh giữa chừng ghi vào đây, cấm rẽ ngang khi task đang mở chưa xanh test.

---

## 2. Khung Thích Ứng Theo Loại Task (Chi tiết đúng cỡ)

### A. Task Bug / Stabilization / Fix nhỏ (Gọn 5–7 dòng)
```markdown
- **[BUG-01] [P0] <Tên lỗi ngắn>** — Owner: `<tên>` | Branch: `fix/bug-01-<slug>`
  - **Tái hiện:** <bước ngắn / endpoint / input gây lỗi>
  - **Root cause dự kiến & File sửa:** `<file:line>` (+ caller bị ảnh hưởng: `<...>`)
  - **Ràng buộc / `[Sec]`:** <không đổi contract / kiểm tra RBAC, race, tiền...>
  - **Verify:** <unit test / curl / E2E / Video UI ngắn>
  - **Lệnh bàn giao:** `/dev-core fast-fix` → `/dev-core test-code`
```

### B. Task Feature Còn Thiếu / Core / Refactor Rủi Ro (Chi tiết ngang `ooad-sdlc sprint-plan`)
1. **Định danh & Phạm vi:** `TASK-xx`, mức ưu tiên (`P0/P1/P2`), Owner, Branch (`feature/task-xx-<slug>`), phụ thuộc, `[Sec: IDOR/RBAC/Mass-Assignment/Race/Upload/Webhook/LLM...]` nếu chạm vùng nhạy cảm.
2. **File Checklist:** Danh sách chính xác file **sửa/tạo** + caller/test/config bị tác động (giữ `≤ 250–300 dòng/file`).
3. **Contract / DTO / API (nếu đổi biên):** Bảng `Trường | Validation & Nguồn` (ghi rõ trường client **CẤM** gửi) + JSON request/response & mã lỗi HTTP chính.
4. **Contract Method / Hook & Giao dịch:** `Input | Output | Đọc/Ghi/Tx/Lock/Quyền` (nhắc dùng `Decimal`/minor-units cho tiền, không giữ DB transaction mở khi gọi mạng ngoài, có `timeout`).
5. **Trình tự code (5–8 bước) & Pitfalls:** Core thuần túy → Adapter/API → UI 4 trạng thái (`loading/empty/error/success`) → các bẫy dễ sai đặc thù repo.
6. **Ca kiểm tra & Đóng Task:** Happy, Boundary, Error/409, Concurrency/Idempotency, `[Sec]`, Rollback + đường dẫn file test / evidence Video UI (nếu chạm UI tương tác).
7. **Lệnh bàn giao:** `/dev-core feature-build` (hoặc `/dev-core refactor`) → `/dev-core test-code`.

---

## 3. Quality Gate & Cổng Duyệt
- [ ] Mọi đường dẫn file, symbol, endpoint đều lấy từ code thật đã quét (0 bịa).
- [ ] Team mode đã gom task theo chủ file, có 1 người giữ file nền/migration, không để 2 người đụng chung file nóng.
- [ ] Có đủ Cut-list `P0/P1/P2`, thẻ `[Sec]` cho vùng nhạy cảm và **lệnh bàn giao** rõ trên từng task.
- [ ] Mặc định trả Plan trực tiếp (không tự tạo file rác trong repo trừ khi user yêu cầu).
- **DỪNG chờ `Accept`** trước khi bắt đầu sửa code qua `/dev-core fast-fix`, `/dev-core feature-build`, hoặc `/dev-core refactor` (kết thúc bằng `/dev-core test-code`).
