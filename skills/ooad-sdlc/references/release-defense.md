# PHA 8: DEPLOY THẬT, HARDENING & BẢO VỆ ĐỒ ÁN (`release-defense`)

> Đưa hệ thống lên **Production Cloud ổn định**, Hardening + Zero-Downtime Migration + Rollback Runbook + **Dự phòng 3 tầng** + Báo cáo PDF/Chương 7 + Video + Cheat Sheet Vấn đáp (100% Polyglot).

## 0. `Web Search First` + Interview & Decision Lock
> **Pre-Flight (`deep-clarify` `targeted`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`targeted`** tập trung làm rõ: chính sách Free Tier/giá cloud, base image LTS hiện hành & hardening/CVE mới nhất của stack, nền tảng deploy (PaaS free/VPS/Cloud/Local Docker), mốc **Code Freeze** (`>= 48h` trước nộp/bảo vệ), quy cách nộp (PDF/Chương 7, tái dùng `V01..VN` + `V0`, Cheat Sheet từng thành viên). *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

1. Ghi ngày tra cứu `search_web` vào `docs/plans/Plan_Release.md` và khóa Decision Lock trước khi sinh tài liệu release.
2. **Template (Progressive Disclosure):** **CHỈ mở đọc `references/templates/defense-question-bank.md` khi viết `docs/RUNBOOK_ROLLBACK.md` (Mục 2) hoặc `docs/CHEATSHEET_VAN_DAP_<Ten>.md` (Mục 4)** *(KHÔNG đọc ở bước phỏng vấn)*.

## 1. Kế Hoạch Tuần Chốt (`docs/plans/Plan_Release.md`) & Topology Deploy
- **2 mốc cứng:** **Code Freeze** (sau mốc này CHỈ sửa `P0 — Blocker`, cấm feat/refactor/nâng lib) & Deadline nộp. **Trung thực 100%:** không nhận đã tích hợp thật nếu đang chạy sandbox/mock. **Cut-list giữ sống còn:** Link Cloud + 3 Role Golden Path + PDF + Video dự phòng + Local Docker.
- **Topology & Free Tier:** DB (SSL, migrate sạch + seed idempotent) | BE (`/health` ping DB, secrets trên dashboard) | FE (API URL HTTPS + SPA fallback `/* → /index.html`) | Storage (**bắt buộc dùng Object Storage** — PaaS free xóa local disk khi redeploy) | Cache/Queue (fallback an toàn). **Chống Cold Start:** cron ping `GET /health` mỗi 10p trong 24h trước bảo vệ + warm-up trước 10–15p.
- **`Dockerfile` Hardening:** Multi-stage (`builder` → `alpine`/`slim`/`distroless`) | `USER appuser` (non-root) | `.dockerignore` (chặn `.git`, `.env*`, `node_modules`, `tests`, `docs`) | `HEALTHCHECK` + `SIGTERM` graceful shutdown | **Pin đúng version LTS tra từ `search_web`** (cấm `:latest` hay version cũ cứng).

## 2. Zero-Downtime Migration & Rollback (`docs/RUNBOOK_ROLLBACK.md`)
- **Expand–Contract (không chạy DDL phá hủy ngay):** (1) *Expand* thêm cột nullable/index `CONCURRENTLY` + `lock_timeout`/`statement_timeout` → (2) *Backfill & Dual-Write* theo lô idempotent → (3) *Cutover & Soak* → (4) *Contract* xóa cũ ở đợt sau.
- **Rollback Runbook (hồi phục `< 5 phút`):** Trigger khi `/health` lỗi `> 60s`, `5xx > 1%`, vỡ Golden Path, hoặc migration treo lock. Bước: backup DB + ghi `HEAD` trước deploy → Instant Rollback BE/FE/image tag → khôi phục env → DB (pha Expand giữ cột mới; hỏng dữ liệu mới restore snapshot đã test ở staging) → chạy Smoke Test 5 phút.

## 3. Production Hardening (10 Mục), Smoke Test 5 Phút & Dự Phòng 3 Tầng
- **10 mục Hardening:** (1) HTTPS toàn tuyến, 0 Mixed Content; (2) CORS đúng origin thật (cấm `*` + credentials); (3) Error JSON sạch `{code, message, traceId}`, 0 stacktrace/SQL; (4) Headers (`nosniff`, `X-Frame-Options`/CSP, HSTS, Cookie `HttpOnly; Secure; SameSite`); (5) Rate limit endpoint nhạy cảm; (6) 0 secret trong Git history, `.env.example` đủ; (7) Webhook/OAuth trỏ domain thật; (8) `/health` ping DB + JSON log `traceId` 0 PII; (9) Backup DB sau seed; (10) Bảng tài khoản Demo tách mật khẩu cá nhân.
- **Smoke Test 5 phút:** `curl -sf https://<api>/health` (`200`) | route lạ (`404` JSON sạch, 0 stacktrace) | route cần Auth (`401`); mở FE trên **Incognito** → 0 lỗi Console/CORS/500 → chạy 1 Golden Path + **F5 bền vững** + kiểm 1 tích hợp ngoài.
- **Dự phòng 3 tầng:** **A** Cloud live (warm-up trước 15p) → **B** Local Docker Compose đã build/seed/tổng duyệt tối hôm trước (chuyển trong 30s) → **C** Video Demo 1080p chia theo phân hệ.

## 4. Đóng Gói Hồ Sơ Bảo Vệ
- **Khung Báo cáo PDF 12 mục:** (1) Tổng quan & MVP (`DAC_TA_NGHIEP_VU.md`); (2) Khảo sát, vòng đời, ngoại lệ, NFR; (3) BFD + Use Case (`.puml` + đặc tả); (4) ERD/RDM + Data Dictionary/Index; (5) State Machine, Class, Sequence BCE 100%; (6) Kiến trúc & `ADRs.md`; (7) Giao diện Chương 7 (Pipeline 4 script dưới); (8) Implementation Highlights (Guard/Concurrency/Idempotency/RBAC — 0 paste code rác); (9) Test (`TEST_PLAN`, CI Shards HTML, OWASP, `UAT_BUG_LOG`); (10) Deploy/Hardening/Rollback; (11) Đóng góp thành viên (PR/commit); (12) Kết luận, hạn chế trung thực & hướng mở rộng.
- **Pipeline Tự động Chương 7 (4 script + 6 Tiêu chí cứng `audit_chuong7.py`):**
  1. `capture_ucs.mjs` → ảnh badge `1..N` + `manifest_ucs.json` → `phan_he_01..N.py` + `normalize_components.py` → `rebuild_chuong7.py` (JPEG `max_w=1280`, `q=75–78`, `prune_orphan_media()`) → `audit_chuong7.py`.
  2. **6 tiêu chí 100% PASS:** (1) Đủ `N` mục `7.2.1..7.2.N` & `1 + 2N` bảng; (2) 0 thiếu ảnh, 100% dòng Bảng a khớp số badge `manifest_ucs.json`; (3) Kiểu UI đúng tập chuẩn theo nền tảng; (4) 0 ô Ghi chú trống; (5) Tên sạch nghiệp vụ (0 `(9)`, `(UCx.y)`, `VD:...`, `\uFE0F`); (6) **0% rò rỉ code (`CODE_LEAK_RE`):** chặn `onClick`, `onSubmit`, `@click`, `v-model`, `ngModel`, `useEffect`, `setState`, `localStorage`, `handleXxx`, `.tsx/.vue/.dart/.py/.go/.rs/.java/.cs/.php`, `/api/...`.
- **Video Demo:** Tái dùng `V01..VN` (`VIDEO_INDEX.md`) + clip trình diễn `V0` (tổng quan 1–2p), `V1–V4` (luồng lõi + 1 ca lỗi/chặn quyền), `V5` (chạy test & mở HTML report).
- **Cheat Sheet (`docs/CHEATSHEET_VAN_DAP_<Ten>.md`):** (1) Map file+commit tự viết; (2) Luồng UI→API→DB; (3) Trả lời 20 câu hỏi xoáy 5 nhóm (*DB/Snapshot/Index/Soft-Delete* | *ADR/Monolith/Stack/Contract* | *Race/Lock/No-HTTP-in-Tx/Idempotency/409* | *IDOR/Locked-JWT/Mass-Assignment/Free-Tier* | *3 file tâm đắc/Bug khó/Mở rộng/Hạn chế*) theo khung **30–45s**: *Kết luận 1 câu → Cơ chế code/DB 2 câu → Mở file/test minh họa*; (4) Số liệu từ `ADRs.md`.
- **Kịch bản bảo vệ 15p:** 0–3p Tổng quan | 3–11p Live Demo 3 Role + 1 ca chặn lỗi | 11–13p Test & Hạn chế | 13–15p+ Vấn đáp.

## 5. Pre-Launch Perimeter Check (`security-hunt`) & Cổng Duyệt Cuối
- Chạy `/security-hunt` (`Pre-Launch Perimeter & PII Hygiene`, hoặc tự kiểm): HTTPS, Headers, CORS, tắt debug/Swagger nhạy cảm, 0 lộ `.env`/`.git`/source map; chạy lại Dependency Audit + quét secret; **0% PII/mật khẩu/token thật** trong ảnh Chương 7, Video `V01..VN`, PDF.
- **Chỉ xác nhận "Sẵn sàng bảo vệ" khi 100% xanh:** Cloud live + Smoke 5p + 10 Hardening + Perimeter Check + Rollback/Local Docker/Video + PDF & Cheat Sheet.
