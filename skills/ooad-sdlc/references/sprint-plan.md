# PHA 5: LẬP KẾ HOẠCH SPRINT & PHÂN CÔNG CHI TIẾT (`sprint-plan`)

> Xuất **`docs/plans/Plan_WeekN.md`** (Team Mode, 8 Khối; tùy chọn xuất thêm **`docs/plans/PhanCong_WeekN.md`**) hoặc **`docs/plans/Solo_Plan_SprintN.md`** (Solo Mode) — khóa 1-1 `docs/diagrams/rdm/RDM.mmd`/`docs/API_CONTRACT.md`, 100% đúng stack Pha 4, cắt **Vertical Slice** song song BE+FE.

## 0. Đầu Vào, Phỏng Vấn (`Team` vs `Solo`) & Decision Lock
1. **Pre-Flight (`deep-clarify` `targeted`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`targeted`** tập trung làm rõ: chế độ **Team** (≥ 2 người) vs **Solo** (`/ooad-sdlc sprint-plan solo`), danh sách thành viên + thế mạnh + quỹ giờ + **1 Migration Owner**, phạm vi `PHk`/UC ưu tiên, xác nhận stack test + Video Evidence trong từng task. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*
2. **Đọc đủ nguồn chân lý:** `docs/DAC_TA_NGHIEP_VU.md`, `docs/diagrams/usecases/DAC_TA_USE_CASES.md`, `docs/diagrams/erd/ERD.mmd`, `docs/diagrams/rdm/RDM.mmd`, `docs/diagrams/erd/GIAI_THICH_ENTITIES.md`, `docs/diagrams/erd/StateMachines.mmd`, `docs/API_CONTRACT.md`/`docs/openapi.yaml`, `docs/diagrams/ui-spec/UI_SPEC.md`, `prototype/PROTOTYPE_NOTES.md`, `docs/ADRs.md`, `docs/plans/Plan_Week<N-1>.md`.
3. **Template Task (Progressive Disclosure):** **BẮT BUỘC mở đọc `references/templates/sprint-plan-task-skeleton.md` ngay sau Decision Lock khi viết chi tiết Task** (dùng cho cả Khối 4 Team Mode và bảng Polyglot Solo Mode; *KHÔNG đọc file template này ở bước phỏng vấn*).
4. **2 Thẻ Bắt Buộc trên MỌI Task (`W#-Tn` / `S#-xx`):**
   - `[Refs: UCx.y | SCR-xx | RDM: bang_a, bang_b | Seq: seq_PHk_UCx.y.puml]`
   - `[Sec: IDOR, RBAC, Mass-Assignment, Race, Upload...]` (cho task chạm Auth/User/Tiền/Kho/Upload/Webhook/LLM).
5. **Vertical Slice (SPIDR) & Viết Cuốn Chiếu:** Task đi xuyên DB→Service→API→UI→Test (cấm cắt ngang tuần DB/tuần API/tuần UI). UC `> 2.5` ngày tách theo SPIDR (happy path trước, ngoại lệ/biến thể sau; subtask `< 1` ngày). Tuần `≥ 6` task → **viết 2–3 lượt nối tiếp**, cấm rút gọn task cuối!

## 1. TEAM MODE — 8 Khối Bắt Buộc (`docs/plans/Plan_WeekN.md`)

- **Khối 1 — Header & Ranh Giới Tuần:** Nguồn chân lý (khóa 1-1 RDM, cấm tự thêm cột); thành viên thật (phân biệt với role hệ thống) + stack; bảng `PHk | BE | FE | Đầu ra`; **Giới hạn tuần** (phần dời tuần sau, phần không làm lại, chỉ **1 Migration Owner** tạo migration).
- **Khối 2 — Phân Công & Quyền Ghi:** Core/Lock/Migration → người cứng; CRUD/UI theo Golden Reference/Seed/Test → người yếu; 1 Module/Feature = 1 chủ (FE dùng MSW Day 1–2, nối BE Day 3–4). Bảng `Người | Mảng | Module BE | Feature FE | Route | Task | Ngày` + phân định ranh giới quyền ghi tiền/kho.
- **Khối 3 — Quy Ước Kỹ Thuật Tuần:**
  - Chuyển kiểu ERD → Stack BE/DB + bảng JSON Snapshot + FK Tiers (Cấp `0→N`) + bảng **Quan hệ ERD dễ nhầm** (FK `NOT NULL`, unique ghép, cột tính động không có trong DB).
  - **14+1 Quy Ước Bắt Buộc (xuất dạng Markdown Table):** (1) `ActorContext` từ server token/DB; (2) `BIGINT`/`UUID`, `Decimal` (cấm `float`), `UTC`/`UTC+7`; (3) Chuẩn `Result`/Exception; (4) Phân trang max 100 + tie-breaker `id`; (5) Magic bytes upload; (6) `201`/`200` DTO sạch (0 raw ORM Entity); (7) Error Envelope `{code, message, details?, traceId}`; (8) 1 UC ghi đa bảng = 1 Tx, helper dùng chung Tx không commit sớm; (9) Lưu `requestId`/Outbox → `COMMIT` → gọi mạng ngoài (timeout ≠ thất bại); (10) Lock DB (`FOR UPDATE`/atomic `UPDATE`/`version`/unique), khóa ID tăng dần; (11) Khóa đủ phạm vi kho/tiền; (12) `Idempotency-Key` không sinh mới sau timeout; (13) Chứng từ đã chốt bất biến — **mọi tính toán/hiển thị đơn cũ phải đọc giá & chính sách từ Snapshot gắn với đơn**, không lấy bảng giá hiện hành; (14) Check quyền & trạng thái khóa ở DB kể cả khi JWT còn hạn; **(15 FE)** Query lib + Schema validate + 4 trạng thái UI + `invalidateQueries` + cấm chỉ guard ở UI.
- **Khối 4 — Chi Tiết Từng Task `W#-Tn` (Đủ 8 Tiểu Mục `X.0 → X.G`):**
  - `X.0` **Phạm vi & Nghiệp vụ:** `[Refs]` + `[Sec]`, phụ thuộc, Golden Reference, method/hook, ERD rút gọn (nếu có bảng mới), checklist nghiệp vụ (`- [ ]`), bảng Endpoint & `SCR-xx`.
  - `X.A` **File Checklist:** Đường dẫn chính xác file tạo/sửa theo stack.
  - `X.B` **Hợp đồng DTO/Schema:** `DTO | Trường | Validation & Nguồn` (ghi rõ trường client CẤM gửi).
  - `X.C` **Hợp đồng Method/Hook:** `Method & Input | Output | Đọc/Ghi/Tx/Quyền`.
  - `X.D` **Trình Tự CÁCH CODE (6–10 bước tuần tự):** Chốt contract Day 1 → Pseudocode Service (Auth3 lớp → Idempotency → Lock tăng dần → State Guard → Tính tiền → Atomic `UPDATE` + Audit/Outbox → Commit → Post-commit) → Nối Route/FE 4 states → **Pitfalls** đặc thù → Tự test cục bộ.
  - `X.E` **JSON Request/Response mẫu** (1–2 block, ghi chú trường fixture vs server tính).
  - `X.F` **Bảng Mã Lỗi:** `Code | HTTP | Điều kiện & details`.
  - `X.G` **Ca Kiểm Tra (`W#-Tn-A01..A0n`), Test Deliverables & Đóng Task:** Bảng ca test (Happy, Boundary, Concurrency/Idempotency, `[Sec]`, Rollback); **đường dẫn file test bắt buộc** (`backend/.../*.test.*`, `tests/playwright/.../*.spec.ts`); chạy Soft Hook `/dev-core test-code` *(fallback độc lập: tự chạy Pure Core Unit + Integration/Security Smoke + Playwright/Chrome DevTools Video)* + lưu Video `tests/evidence/videos/feature/` (UI) hoặc `reports/` (BE/CLI); nhánh `feature/w#-t#-<slug>` & commit mẫu; **Đóng Task chỉ khi đủ code + test xanh + link evidence**.
- **Khối 5 — Ví Dụ Số Chuẩn (2–4 ca dễ nhầm):** `Kịch bản | Input | Công thức/Mốc biên | Kết quả bắt buộc (BE=FE)`.
- **Khối 6 — Hợp Đồng Phối Hợp & Phá Vòng Phụ Thuộc:** Bảng bàn giao Day 1–3; phụ thuộc 1 chiều; phá vòng bằng tách Interface/MSW Mock cuối Day 1–2; cảnh báo tải nặng.
- **Khối 7 — Lịch 5 Ngày, Checkpoint 48h & Cut-list:** Lịch `Day 1→5` (**Day 5 CHỈ tích hợp/concurrency/fix, CẤM feature mới**); **Day 1** chốt contract+migration; **Day 2 (Checkpoint 48h)** bắt buộc mọi người mở **Draft PR** build xanh (chưa có → gỡ kẹt/tái phân công ngay); **Day 3** FE tắt MSW nối BE thật; **Day 4** Feature Freeze; **Day 5** `W#-T_Last` & Live Demo. Cut-list Day 3: `P0` giữ 100% | `P1` nếu kịp | `P2` cắt trước.
- **Khối 8 — Task Tích Hợp `W#-T_Last` + Câu Giao Việc + Roadmap:** `W#-T_Last` đủ `X.0→X.G` (luồng Demo E2E 1→9 + Checklist nghiệm thu 15–26 tình huống + hồ sơ bàn giao); câu giao việc 2 dòng/người; roadmap tuần tiếp.

## 2. SOLO MODE (`docs/plans/Solo_Plan_SprintN.md`)
Bỏ toàn bộ ceremony nhóm (phân công, hợp đồng A–B, checkpoint 48h), giữ 100% độ chặt kỹ thuật:
1. **Header, Timebox & Parking Lot:** Khóa nguồn chân lý + stack; tính đúng giờ rảnh thực tế **trừ 20% buffer**; ghi rõ Scope vs Ngoài Scope; mọi ý tưởng nảy sinh giữa chừng ghi vào **`Parking Lot`**, cấm rẽ ngang khi Slice đang mở chưa xanh test.
2. **Hàng đợi Vertical Slice (`S#-01..S#-0k`):** Xếp theo `FK Cấp 0→N × Demo sớm`, mỗi Slice **0.5–1.5 ngày (~3–8h)** đi trọn `Migration → Service → API → FE 4 states → Test + Video → Self-Review → Atomic Commit`.
3. **6 mục gọn/Slice:** (1) Định danh + Timebox + `[Refs]` + `[Sec]`; (2) ERD & API JSON/Error gọn; (3) Danh sách file BE/FE/Test; (4) Playbook BE 5 bước + FE 4 states + 2–3 Pitfalls; (5) Ca test (`Happy/409/[Sec]/Race`) + Video/Report; (6) Branch & Commit.
4. **Nhịp & Đồng đội Ảo:** `Code → test-code + Video → Self-Review Diff → Commit [x]`; đẩy PR kích hoạt CI Sharding; Cut-list cá nhân `P0/P1/P2`.

## 3. Quality Gate & Cổng Duyệt
- [ ] Đúng 100% stack Pha 4, khớp 1-1 `RDM.mmd`/`StateMachines.mmd`/`API_CONTRACT.md`/`PH1..PHn`; đủ `[Refs]` & `[Sec]`.
- [ ] Không task nào bị cắt cụt `X.0→X.G` (kể cả task cuối & `W#-T_Last`); đủ Khối 5–7 (Team) hoặc Timebox/Parking Lot (Solo).
- **DỪNG chờ `Accept`** → triển khai từng task qua Soft Hook `/dev-core feature-build` *(fallback độc lập: tự lập Mini Code Blueprint + Vertical Slice Pure Core/Shell ≤ 300 dòng/file + Unit/Integration/Video UI)*.
