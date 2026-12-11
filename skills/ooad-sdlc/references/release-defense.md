# PHA 8: DEPLOY THẬT, HARDENING & BẢO VỆ ĐỒ ÁN (`release-defense`)

> **Mục tiêu:** Đưa hệ thống từ máy local lên **Production Cloud chạy thật ổn định**, áp dụng **Production Hardening + Zero-Downtime DB Migration + Rollback Runbook**, khóa **Code Freeze**, chuẩn bị **Dự phòng 3 tầng (Cloud → Local Docker → Video)** chống sập giữa giờ bảo vệ, và hoàn thiện trọn bộ **Báo cáo PDF + Video Demo + Cheat Sheet Vấn đáp** (**100% đa ngôn ngữ/stack**).

---

## 0. Bước 0 (BẮT BUỘC) — `Web Search First` + Deep Interview Chốt Kế Hoạch Release & Bảo Vệ

Trước khi lập `docs/plans/Plan_Release.md` hay viết cấu hình Docker/Cloud:
1. **Tra cứu web (`search_web`):** Kiểm tra chính sách Free Tier/giá mới nhất của nền tảng cloud ứng viên, phiên bản **base image LTS hiện hành** cho stack của dự án, và khuyến nghị hardening/CVE mới nhất; ghi rõ ngày tra cứu vào `Plan_Release.md`.
2. **Bắt buộc gọi `ask_question` đa vòng** (không tự áp đặt nền tảng deploy hay hình thức nộp bài) để chốt:
   - Nền tảng deploy thực tế mong muốn (Cloud PaaS free tier, VPS Docker, Cloud enterprise AWS/GCP/Azure, hay chỉ chạy Local Docker bảo vệ).
   - Mốc ngày **Code Freeze**, ngày nộp báo cáo và lịch bảo vệ/ra mắt.
   - Quy cách nộp bài (Báo cáo Word/PDF Chương 7, tận dụng bộ video `V01..VN` từ `docs/evidence/VIDEO_INDEX.md` Pha 7 hay ghép thêm clip tổng quan `V0`, có cần Cheat Sheet từng thành viên không).
3. **Decision Lock:** Chốt bảng tóm tắt Topology Deploy + Lịch mốc + Danh mục bàn giao rồi mới triển khai *(trừ khi user gõ `fast mode`)*.

---

## 1. Bước 1 — Lập Kế hoạch Tuần Chốt (`docs/plans/Plan_Release.md`)

1. **Chốt 2 mốc cứng sống còn:**
   - **Code Freeze:** Tối thiểu **48 giờ trước ngày nộp / bảo vệ**. Sau mốc này **CHỈ được sửa bug `P0 — Blocker`**, cấm tuyệt đối thêm tính năng mới, nâng cấp thư viện hay refactor lớn.
   - **Deadline nộp Báo cáo PDF, Video Demo & Lịch Live Demo**.
2. **Ràng buộc trung thực 100%:** Không bao giờ tuyên bố đã tích hợp thật (VNPay/PayOS/Stripe/Email/AI/Cloud Storage) nếu thực tế đang dùng sandbox hoặc mock — nếu phải dùng fallback/sandbox, ghi chú minh bạch trong báo cáo và kịch bản demo.
3. **Cut-list phòng trường hợp overload:** Chốt sẵn thứ tự ưu tiên cắt bỏ nếu trễ tiến độ giữa tuần chốt (ưu tiên sống còn giữ bằng mọi giá: *Link Cloud chạy thật + 3 Role Golden Path không lỗi + Báo cáo PDF đủ sơ đồ/bằng chứng + Video dự phòng + Local Docker backup*).

---

## 2. Bước 2 — Topology Triển khai & Xử lý Rủi ro Cloud Free Tier

Lập bảng **Topology Deploy** trong `Plan_Release.md` theo đúng Tech Stack của dự án:

| Thành phần | Dịch vụ phổ biến (chọn theo stack) | Ghi chú vận hành & Rủi ro Free Tier |
|---|---|---|
| **Database** | Render Postgres / Supabase / Neon / Atlas / PlanetScale | Lấy `DATABASE_URL` có SSL, chạy migration sạch từ đầu, chạy seed data idempotent |
| **Backend API** | Render Web Service / Railway / Fly.io / VPS Docker | Bắt buộc có endpoint `/health` (kiểm tra cả DB connection); cấu hình secrets trên dashboard, không đẩy `.env` |
| **Frontend** | Vercel / Netlify / Cloudflare Pages / Render Static | Set biến API URL theo framework (`VITE_API_URL`, `NEXT_PUBLIC_API_URL`, `NUXT_PUBLIC_API_BASE`...) trỏ về HTTPS domain API thật; cấu hình SPA fallback rewrite (`/* → /index.html`) nếu là SPA |
| **File Storage** | Cloudinary / Supabase Storage / Cloudflare R2 / S3 | **Bắt buộc thay local disk** trên PaaS free (filesystem ephemeral bị xóa trắng sau mỗi lần redeploy/restart); giữ ảnh seed tĩnh trong repo hoặc object storage |
| **Cache / Queue** *(nếu có)* | Upstash Redis / Render Key Value | Thiết lập fallback an toàn hoặc reconnect khi mất kết nối ngắn hạn |

**Phương án xử lý Cold Start (Free Tier tự ngủ sau 15 phút không có traffic):**
- Tạo cron ping `GET /health` mỗi **10 phút** trong 24 giờ trước giờ bảo vệ (UptimeRobot / Cron-job.org / GitHub Actions scheduled workflow).
- Chủ động mở trình duyệt, đăng nhập sẵn 1 lượt để "làm ấm" (warm-up) Backend + DB **trước giờ bước vào phòng bảo vệ 10–15 phút**.

### 2.1. Chuẩn Đóng gói `Dockerfile` Đa Ngôn Ngữ Bảo mật (Multi-Stage & Container Hardening)
Áp dụng cho mọi ngôn ngữ khi deploy container (Go, Rust, Java, .NET, Node, Python, PHP, C++):
1. **Multi-stage build:** Tách stage `builder` (compiler/SDK nặng) khỏi stage `runtime` (`alpine`/`slim`/`distroless`) — giảm 70–90% dung lượng và bề mặt tấn công.
2. **Chạy với user không phải root:** Thêm `USER appuser` trong `Dockerfile` (cấm chạy tiến trình web bằng `root`).
3. **Bắt buộc có `.dockerignore`:** Chặn `.git`, `.env*`, `node_modules`, `target`, `bin/obj`, `tests`, `docs` lọt vào image.
4. **`HEALTHCHECK` + `SIGTERM` Graceful Shutdown:** Khai báo `HEALTHCHECK` gọi `/health` và bắt tín hiệu `SIGTERM` để đóng kết nối DB/HTTP êm ái trước khi tắt container.
5. **Pin version base image LTS hiện hành (KHÔNG dùng version cứng cũ hoặc `:latest`):** Bắt buộc dùng `search_web` tra đúng phiên bản LTS ổn định mới nhất của runtime đang dùng (VD: Node LTS `-alpine`, Go stable `-alpine`, Rust stable `-slim`, Python stable `-slim`, Java LTS `-jre-alpine`, .NET LTS `-alpine`) và pin chính xác số phiên bản đó trong `Dockerfile`.

---

## 3. Bước 3 — Zero-Downtime DB Migration & Rollback Runbook

### 3.1. Nguyên tắc Expand–Contract (Khi nâng cấp schema trên Production đã có dữ liệu)
Tuyệt đối không chạy DDL phá hủy (`DROP COLUMN`, `RENAME COLUMN`, đổi kiểu cột khóa bảng lâu) trong cùng 1 lần deploy:
1. **Expand (Mở rộng tương thích ngược):** Chỉ thêm cột nullable / bảng mới / index không khóa (`CREATE INDEX CONCURRENTLY` trên Postgres); luôn đặt giới hạn `lock_timeout` & `statement_timeout`.
2. **Backfill & Dual-Write:** Đổ dữ liệu cũ theo lô nhỏ (batch idempotent) và để code mới đọc/ghi tương thích cả cấu trúc cũ lẫn mới.
3. **Cutover & Soak:** Chuyển luồng đọc sang cấu trúc mới, theo dõi log/metrics ổn định.
4. **Contract (Thu gọn ở đợt phát hành sau):** Sau khi chắc chắn không cần rollback mới xóa cột/code cũ.

### 3.2. Template Rollback Runbook (`docs/RUNBOOK_ROLLBACK.md`)
```markdown
## Ngưỡng kích hoạt Rollback ngay lập tức (Rollback Triggers)
- `GET /health` lỗi liên tục > 60 giây sau deploy.
- Tỷ lệ lỗi `HTTP 5xx` > 1% hoặc 1 luồng Golden Path bị gãy không sửa nóng được trong 5 phút.
- Migration DB bị treo lock hoặc sai lệch dữ liệu nghiêm trọng.

## Các bước Rollback (Mục tiêu hồi phục < 5 phút)
1. **Trước mỗi lần deploy lớn:** Tạo snapshot/backup nhanh DB (`pg_dump` / dashboard snapshot) và ghi lại mã commit ổn định gần nhất (`git rev-parse --short HEAD`).
2. **Rollback Backend & Frontend:** Dùng nút **Redeploy / Instant Rollback** về deployment xanh gần nhất trên Render/Vercel/Railway (hoặc `docker compose` về image tag cũ).
3. **Rollback biến môi trường:** Khôi phục giá trị env cũ nếu vừa thay đổi config/key.
4. **Rollback DB (Chỉ khi thật cần):**
   - Nếu mới ở pha *Expand*: giữ nguyên cột mới (code cũ tự bỏ qua — an toàn nhất).
   - Nếu đã hỏng dữ liệu: khôi phục từ snapshot ngay trước deploy (đã test khôi phục thử ở staging).
5. **Xác nhận sau Rollback:** Chạy lại bộ Smoke Test 5 phút ở Bước 5.
```

---

## 4. Bước 4 — Production Readiness & Security Hardening Checklist (10 Mục)

Bắt buộc kiểm tra xanh 100% trước khi công bố link live:
- [ ] **1. HTTPS / SSL toàn tuyến:** Cả FE và BE đều chạy HTTPS, không còn lỗi Mixed Content hay chứng chỉ tự ký.
- [ ] **2. CORS khóa chặt:** Chỉ whitelist đúng domain Production FE (cấm tuyệt đối `*` đi kèm `credentials: true`).
- [ ] **3. Ẩn hoàn toàn chi tiết lỗi nội bộ:** Môi trường Production trả JSON lỗi sạch `{ code, message, traceId }`, không lộ Stack Trace, SQL query, đường dẫn file server hay phiên bản framework.
- [ ] **4. Security Headers cơ bản:** Bật `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY` (hoặc CSP `frame-ancestors`), HSTS (qua reverse proxy/PaaS) và cookie cờ `HttpOnly; Secure; SameSite`.
- [ ] **5. Rate Limiting & Abuse Protection:** Áp giới hạn tần suất cho các endpoint công khai nhạy cảm (đăng nhập, đăng ký, quên mật khẩu, tìm kiếm nặng).
- [ ] **6. Secrets sạch 100%:** Rà soát lịch sử commit không lộ key/secret; `.env.example` cập nhật đủ mọi biến với giá trị rỗng.
- [ ] **7. Webhook / Callback / OAuth URL thật:** Toàn bộ Return URL, IPN URL, OAuth Redirect URI đã trỏ về domain thật (không còn `localhost`).
- [ ] **8. Healthcheck & Structured Logging:** `/health` kiểm tra thực tế kết nối DB; log production có `traceId`, mức `INFO/WARN/ERROR`, không in mật khẩu/token rõ.
- [ ] **9. DB Backup / Snapshot:** Đã chụp 1 bản backup sạch sau khi seed dữ liệu chuẩn để sẵn sàng khôi phục nếu demo làm bẩn dữ liệu.
- [ ] **10. Bảng Tài khoản Demo chuẩn bị sẵn:** Có sẵn danh sách tài khoản theo từng Role (ghi trong phụ lục demo cho giám khảo, mật khẩu không dùng chung mật khẩu cá nhân).

---

## 5. Bước 5 — Smoke Test Live 5 Phút & Kế hoạch Dự phòng 3 Tầng

### 5.1. Script Smoke Test nhanh ngay sau mỗi lần Deploy
Chạy kiểm tra trực tiếp lên domain thật (dùng `curl` trên Bash hoặc `Invoke-RestMethod` trên PowerShell):
```bash
# 1. Kiểm tra sống + kết nối DB thật (kỳ vọng HTTP 200)
curl -sf https://<api-domain>/health

# 2. Kiểm tra CORS không mở toang và API ẩn stack trace khi gọi route không tồn tại (kỳ vọng 404 JSON sạch)
curl -i https://<api-domain>/api/non-existent-endpoint-check

# 3. Kiểm tra endpoint cần Auth chặn người chưa đăng nhập (kỳ vọng 401)
curl -i https://<api-domain>/api/<protected-resource>
```
**Checklist Smoke Test trên trình duyệt Ẩn danh (Incognito):**
- [ ] Mở link Production FE trên tab Incognito → DevTools Console **0 lỗi đỏ**, Network **0 lỗi CORS / 500**.
- [ ] Chạy trọn 1 vòng **Golden Path:** Đăng nhập → Tạo/Cập nhật 1 bản ghi lõi → **F5 tải lại trang** xác nhận dữ liệu bền vững từ DB thật → Đăng xuất.
- [ ] Xác minh 1 tích hợp ngoài (upload ảnh lên Cloud Storage, gửi mail, hoặc sandbox thanh toán).

### 5.2. Kế hoạch Dự phòng 3 Tầng (Zero-Panic Backup khi bảo vệ)
- **Phương án A (Chính):** Demo trực tiếp trên link Cloud Production (đã warm-up trước 15 phút).
- **Phương án B (Wi-Fi phòng bảo vệ yếu / Cloud Free Tier sập):** Chuyển trong 30 giây sang bản **Local Docker Compose** trên laptop đã build sẵn + seed sẵn dữ liệu đẹp (bắt buộc chạy tổng duyệt tối hôm trước, không để sát giờ mới kéo Docker image).
- **Phương án C (Hỏng mạng + sập dịch vụ thứ 3):** Bật ngay **Video Demo dự phòng** đã quay nét 1080p chia theo từng phân hệ.

---

## 6. Bước 6 — Đóng gói Hồ sơ Bảo vệ Đồ án (Deliverables)

### 6.1. Khung Báo cáo PDF chuẩn 12 Mục (Kế thừa trực tiếp từ Pha 0–8)
1. **Lời mở đầu & Tổng quan đề tài:** Bối cảnh thực tế, bài toán cần giải quyết, đối tượng sử dụng, phạm vi MVP (`docs/DAC_TA_NGHIEP_VU.md`).
2. **Khảo sát hiện trạng & Phân tích nghiệp vụ:** Khảo sát ứng dụng thực tế tương đương, vòng đời nghiệp vụ khép kín, các ngoại lệ ngầm và yêu cầu phi chức năng (NFR).
3. **Phân tích Chức năng (BFD & Use Case):** Sơ đồ phân rã chức năng (`docs/diagrams/bfd/BFD_*.mmd` — Mermaid `flowchart`), Biểu đồ Use Case tổng quát & từng phân hệ (`docs/diagrams/usecases/puml/{UseCase_Overview.puml,UC_PH*.puml}` — xuất nét từ PlantUML) và đặc tả chi tiết toàn bộ Use Case kèm AC (`docs/diagrams/usecases/DAC_TA_USE_CASES.md`).
4. **Thiết kế Cơ sở dữ liệu:** Biểu đồ ERD mức logic (`docs/diagrams/erd/ERD.mmd`) & RDM mức vật lý (`docs/diagrams/rdm/RDM.mmd` / tùy chọn `RDM.dbml` xuất nét), Data Dictionary giải thích từng bảng/cột trọng yếu, chiến lược Index/Unique/Snapshot (`docs/diagrams/erd/GIAI_THICH_ENTITIES.md`).
5. **Thiết kế Trạng thái, Tương tác & Cấu trúc Lớp:** Biểu đồ State Machine cho thực thể lõi (`docs/diagrams/erd/StateMachines.mmd`), Class Diagram (`docs/diagrams/class/ClassDiagram_*.puml`) và Sequence Diagram BCE (`docs/diagrams/sequences/PH*/seq_*.puml` — đủ 100% UC chính) xuất nét từ PlantUML / `archify`.
6. **Kiến trúc Hệ thống & Quyết định Kỹ thuật:** Sơ đồ kiến trúc tổng thể, Tech Stack Blueprint, cấu trúc thư mục BE/FE theo module/feature, và **bảng tóm tắt các quyết định kiến trúc trong `docs/ADRs.md`** (tại sao chọn công nghệ/mô hình này thay vì lựa chọn khác).
7. **Thiết kế Giao diện & Trải nghiệm (UI/UX):** Luồng màn hình chính theo từng vai trò (`docs/diagrams/ui-spec/UI_SPEC.md` & `Wireflow.mmd`) kèm ảnh chụp màn hình gắn badge số `1..N`, bảng mô tả thành phần (Bảng a) và bảng xử lý sự kiện (Bảng b) — xem **Pipeline Chương 7 (`6.1b`)** bên dưới.
8. **Triển khai Hiện thực (Implementation Highlights):** Trình bày ngắn gọn các bài toán kỹ thuật khó đã giải quyết (State Machine Guard, chống Race Condition, Idempotency, phân quyền RBAC/IDOR — chỉ trích dẫn sơ đồ/đoạn logic cốt lõi, không paste hàng chục trang code rác).
9. **Kiểm thử & Đảm bảo Chất lượng:** Kế hoạch kiểm thử (`docs/TEST_PLAN.md`), bảng tổng hợp kết quả **Playwright E2E (CI 5 Shards merged HTML report), Boundary/Race Tests, OWASP Security Audit**, và nhật ký **UAT Bug Triage** (`docs/UAT_BUG_LOG.md`).
10. **Triển khai Thực tế (Deployment & Operations):** Sơ đồ Topology Cloud, cấu hình CI/CD, Hardening Checklist, Smoke Test và cơ chế Backup/Rollback.
11. **Phân công & Đóng góp Thành viên:** Bảng minh bạch nhiệm vụ theo tuần/module, số lượng PR/commit thực tế và tỷ lệ đóng góp của từng người.
12. **Kết luận, Hạn chế trung thực & Hướng phát triển:** Tổng kết kết quả đạt được, nêu rõ các giới hạn hiện tại (sandbox/free tier/tính năng cắt ngoài MVP) và lộ trình mở rộng tương lai.

### 6.1b. Pipeline Tự động Dựng & Kiểm toán Chương 7 Báo cáo (Chuẩn 0% Lỗi Thủ công)
> **Bài học thực chiến:** Với đồ án 30–70+ màn hình, chụp tay + gõ tay từng bảng thành phần rất dễ sai số, sót ô Ghi chú, nặng hàng trăm MB DOCX và lọt thuật ngữ code (`onClick`, `localStorage`, `/api/`). Hãy dùng **Pipeline 4 script tự động**:

```text
[1] Playwright `capture_ucs.mjs`           → Chụp ảnh gắn badge số đỏ 1..N (né chồng lấn) + xuất `manifest_ucs.json`
        ↓
[2] `phan_he/phan_he_01..N.py`             → Metadata danh sách `SCR-xx` & bảng Sự kiện (Bảng b) theo từng phân hệ `PH1..PHn`
  + `normalize_components.py`              → Làm sạch tên (bỏ số đếm `(9)`, mã `(UCx.y)`, `\uFE0F`), map tập Kiểu UI chuẩn,
                                             điền 100% cột Ghi chú (0 ô trống)
        ↓
[3] `rebuild_chuong7.py`                   → Nén PNG → JPEG (`max_width=1280`, `quality=75–78`), lắp Bảng 7.1 + mục 7.2.x
                                             (Ảnh + Bảng a + Bảng b) vào DOCX + chạy `prune_orphan_media()` xóa ảnh rác ZIP
        ↓
[4] `audit_chuong7.py` (CI Gate Pass/Fail) → Kiểm toán 6 tiêu chí cứng trước khi nộp!
```

**6 Tiêu chí Cứng trong `audit_chuong7.py` (chỉ PASS khi đạt 100%):**
- [ ] **1. Đủ số lượng:** Đúng `N` mục `7.2.1..7.2.N` và đúng `1 + 2×N` bảng (1 bảng tổng hợp + `N` cặp Bảng a & Bảng b).
- [ ] **2. Khớp 1-1 với ảnh:** 0 ảnh thiếu file trên đĩa; **100% số dòng Bảng a khớp chính xác với số badge trên ảnh trong `manifest_ucs.json`**.
- [ ] **3. Kiểu UI chuẩn hóa:** 100% giá trị cột Kiểu thuộc tập kiểu chuẩn và tự động đổi tiêu đề/tập giá trị theo đúng nền tảng giao diện của dự án (VD: `Kiểu (React)` / `Kiểu (Vue)` / `Kiểu (Angular)` / `Kiểu (Flutter Widget)` / `Kiểu (Web UI)` với các nhóm `Input (...)`, `Textarea`, `Select`, `Checkbox`, `Radio`, `Button`, `Button (submit)`, `Group Button`, `Table`, `Table Row`, `Card`, `Alert Box`, `Image`, `Image List`).
- [ ] **4. 0 ô trống:** 0 ô cột **Ghi chú** bị bỏ trống trên toàn bộ thành phần.
- [ ] **5. Tên sạch ngôn ngữ nghiệp vụ:** Regex chặn 0% tên còn dính số đếm động `(9)`/`(5 phiếu)`, mã `(UCx.y)`, placeholder dữ liệu mẫu (`VD: ...`), ký tự ẩn `\uFE0F`.
- [ ] **6. 0% rò rỉ thuật ngữ lập trình (`CODE_LEAK_RE`):** Regex quét sạch Bảng a & Bảng b trên **mọi stack** — tuyệt đối không lọt `onClick`, `onSubmit`, `@click`, `v-model`, `ngModel`, `useEffect`, `onMounted`, `setState`, `localStorage`, `sessionStorage`, `handleXxx`, `.tsx`/`.vue`/`.svelte`/`.dart`/`.py`/`.go`/`.rs`/`.java`/`.cs`/`.php`, `/api/...` vào báo cáo phân tích thiết kế!

### 6.2. Kịch bản Video Demo & Tái Sử Dụng Bộ Video Pha 7 (`docs/evidence/VIDEO_INDEX.md`)
- **Tái sử dụng trực tiếp bộ video `V01..VN` từ Pha 7 (`docs/evidence/VIDEO_INDEX.md`):** Không phải quay lại từ đầu các kịch bản kiểm thử đã đạt chuẩn; chọn ra các clip tiêu biểu nhất hoặc giữ trọn bộ phụ lục video kiểm thử làm bằng chứng kỹ thuật.
- **Bổ sung bộ Clip Trình Diễn Bảo Vệ (`V0` + các clip ghép nếu cần, tổng 10–18 phút):**
  - **Clip V0 (1–2 phút):** Giới thiệu tổng quan bài toán, kiến trúc, các vai trò và link Cloud đang chạy thật.
  - **Clip V1–V4 (2–4 phút/clip):** Luồng nghiệp vụ sống còn + cố tình kích hoạt **1 ca lỗi biên / cấm chuyển trạng thái / chặn sai quyền** (hoặc dẫn trực tiếp từ `V01..VN`).
  - **Clip V5 (1–2 phút):** Chạy bộ test tự động (Playwright E2E / Boundary / Security Check) trong terminal & mở HTML Report hợp nhất.

### 6.3. Cheat Sheet Vấn đáp từng thành viên (`docs/CHEATSHEET_VAN_DAP_<Ten>.md`)
Mỗi thành viên có **1 file riêng** bám sát đúng module mình code, gồm **4 phần**: (1) Bản đồ file + commit mình trực tiếp viết, (2) Tóm tắt luồng dữ liệu từ UI → API → DB của module đó, (3) Bảng câu trả lời mẫu cho **Ngân hàng 20 câu hỏi xoáy của Hội đồng** dưới đây, và (4) Các con số/quyết định cần nhớ từ `ADRs.md`.

**Ngân hàng Câu hỏi Vấn đáp Xoáy (5 Nhóm trọng điểm):**
- **Nhóm 1 — Nghiệp vụ & Thiết kế DB:**
  1. Tại sao em tách bảng X và bảng Y thay vì gộp chung?
  2. Tại sao phải lưu snapshot giá/chính sách vào bảng giao dịch thay vì `JOIN` sang bảng sản phẩm?
  3. Bảng nào sẽ phình to nhanh nhất khi có 1 triệu bản ghi, em đánh Index theo cột nào và vì sao?
  4. Xóa dữ liệu ở phân hệ em dùng Soft Delete hay Hard Delete? Ảnh hưởng gì tới ràng buộc `UNIQUE`?
- **Nhóm 2 — Kiến trúc & Quyết định Kỹ thuật (`ADRs.md`):**
  5. Tại sao nhóm chọn kiến trúc Modular Monolith thay vì Microservices?
  6. Tại sao chọn Tech Stack & loại Database (SQL/NoSQL) này cho bài toán này?
  7. Nếu ngày mai phải đổi cổng thanh toán hoặc nhà cung cấp lưu trữ ảnh, em phải sửa bao nhiêu file?
  8. Backend và Frontend đồng bộ API Contract thế nào để 2 bên code song song không chờ nhau?
- **Nhóm 3 — Transaction, Concurrency & State Machine:**
  9. Nếu 2 khách hàng bấm đặt món/slot cuối cùng ở đúng cùng 1 mili-giây thì hệ thống xử lý ra sao?
  10. Tại sao không được giữ DB Transaction mở trong lúc gọi API cổng thanh toán hoặc gửi email?
  11. Nếu cổng thanh toán gửi lặp webhook callback 2 lần thì hệ thống có cộng/trừ tiền 2 lần không? Em chống bằng cơ chế gì?
  12. Nếu kẻ gian bỏ qua giao diện, dùng `curl`/Postman gọi thẳng API chuyển từ trạng thái A sang D (bỏ qua B, C) thì hệ thống chặn ở tầng nào?
- **Nhóm 4 — Bảo mật (OWASP) & Vận hành Production:**
  13. User A lấy JWT của mình nhưng sửa ID đơn hàng thành của User B rồi gọi API hủy đơn — code của em chặn chỗ nào?
  14. Nếu Admin khóa tài khoản User A trong khi JWT của User A vẫn còn hạn 30 phút thì sao?
  15. Em xử lý lỗi Mass Assignment (client cố tình gửi thêm `"role": "ADMIN"` hay `"price": 0`) như thế nào?
  16. Deploy lên Free Tier bị mất file upload khi redeploy hoặc ngủ sau 15 phút — nhóm em giải quyết ra sao?
- **Nhóm 5 — Đóng góp Cá nhân & Thử thách tại chỗ:**
  17. Chỉ cho thầy/cô đúng 3 file quan trọng nhất em tự viết và giải thích luồng chạy từng hàm.
  18. Bug khó nhất nhóm từng gặp là gì? Em đã truy vết root cause và khóa lỗi đó ra sao?
  19. Nếu bây giờ thầy yêu cầu thêm 1 trạng thái mới hoặc 1 quy tắc giảm giá mới, em sẽ sửa ở đúng những file nào?
  20. Điểm hạn chế lớn nhất hiện tại của hệ thống là gì và nếu có thêm 1 tháng em sẽ ưu tiên cải thiện gì trước?

**Khung trả lời gọn trước hội đồng (30–45 giây/câu):** *Trả lời thẳng kết luận (1 câu) → Giải thích cơ chế kỹ thuật cụ thể trong code/DB (2 câu) → Nếu hỏi sâu, mở đúng file/sơ đồ hoặc bằng chứng test minh họa.*

### 6.4. Phân vai Kịch bản 15 Phút Bảo vệ (Gợi ý)
- **Phút 0–3:** Giới thiệu bài toán, kiến trúc tổng thể & điểm nổi bật kỹ thuật (1 thành viên dẫn chính).
- **Phút 3–11:** Live Demo theo kịch bản xuyên suốt 3 Role trên Cloud (chia đều cho các thành viên demo đúng phân hệ mình làm; có ít nhất 1 ca test chặn lỗi/quyền).
- **Phút 11–13:** Show kết quả kiểm thử tự động (Playwright / Boundary / Security Audit) & điểm hạn chế trung thực.
- **Phút 13–15+:** Chuyển sang phần Vấn đáp của Hội đồng (mở sẵn IDE + `docs/diagrams/` + Cheat Sheet).

---

## 7. Pre-Launch Perimeter Check (Soft Hook `security-hunt`) & Cổng Duyệt Cuối Cùng

Trước mốc **Code Freeze**, chạy kiểm tra chu vi bảo mật *(Soft Hook **`/security-hunt`** ở chế độ **`Pre-Launch Perimeter & PII Hygiene`** nếu có; nếu chạy độc lập, tự thực thi đủ 2 nhóm checklist bên dưới)*:
- [ ] **Bề mặt công khai (External Perimeter):** Kiểm tra HTTPS, Security Headers (HSTS, CSP, X-Content-Type-Options), CORS đúng origin thật (cấm `*` kèm credentials), tắt debug/Swagger lộ nhạy cảm ở prod, 0 file `.env`/`.git`/source map rò rỉ ra public URL.
- [ ] **Dependency CVE & Secrets:** Chạy lại audit dependency của stack + quét secret lần cuối; kiểm tra 0% PII, mật khẩu thật hay token thật lọt vào ảnh Chương 7, Video `V01..VN` và Báo cáo PDF.

Dừng lại rà soát cùng người dùng toàn bộ checklist trước mốc **Code Freeze**:
- [ ] Link Cloud live xanh đủ **Smoke Test 5 phút**, **10 mục Production Hardening** và **Pre-Launch Perimeter Check**.
- [ ] **Rollback Runbook** + **Phương án dự phòng B (Local Docker)** + **Phương án C (Video `V0–V5` & `VIDEO_INDEX.md`)** đã chạy thử thành công.
- [ ] **Báo cáo PDF** + **Cheat Sheet Vấn đáp** cho từng thành viên đã hoàn thiện.

Chỉ xác nhận **"Sẵn sàng bảo vệ"** khi cả 3 hạng mục trên đều xanh.
