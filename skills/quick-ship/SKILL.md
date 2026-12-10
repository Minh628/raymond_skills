---
name: quick-ship
description: "Quy trinh sieu gon (High Degrees of Freedom, kieu GSD + BMAD Quick Flow) cho website nho, landing page, portfolio, tool mini, dashboard nho va viec lat vat. Kich hoat khi nguoi dung muon lam nhanh san pham nho trong vai chuc phut den vai gio ma KHONG can BFD/UseCase/ERD/Sequence nang ne. Khong dung cho do an OOAD lon (dung ooad-sdlc) hay AI Auto Trade/OCR (dung ai-eval-lab)."
---

# /quick-ship — Quy Trình Làm Nhanh Website Nhỏ, Tool Mini & Việc Lặt Vặt

Quy trình **độ tự do cao (High Degrees of Freedom)** lấy cảm hứng từ GSD & BMAD Quick Flow: bỏ toàn bộ giấy tờ OOAD nặng nề, đi từ ý tưởng tới sản phẩm chạy thật trong **5 bước gọn nhẹ** mà vẫn giữ chuẩn thẩm mỹ, an toàn và không phình phạm vi.

> **Khi nào dùng:** Landing page, Portfolio, Blog/Docs tĩnh, Tool tiện ích nội bộ, Mini Web App / Dashboard 1–5 màn hình, Chrome extension, Script UI.
> **Nếu dự án bắt đầu phình lên > 5 màn hình, ≥ 2 vai trò phân quyền phức tạp hoặc nhiều bảng giao dịch tiền bạc:** Dừng lại và đề xuất nâng cấp sang **`ooad-sdlc`**.

---

## Vòng lặp 5 Bước (`Discuss → 1-Page Spec → Execute → Verify → Ship`)

### Bước 1 — Discuss (Gọi skill `deep-clarify` chế độ `targeted`)
Gọi skill **`deep-clarify`** (`~/.agents/skills/deep-clarify/SKILL.md`, chế độ `targeted` — `search_web` khi chạm thư viện/API/AI provider mới + `ask_question` đa vòng tới khi 0 còn giả định ngầm + Decision Lock) để chốt đủ 4 trục sống còn — **CẤM tự áp đặt AI provider (như OpenAI), DB hay nền tảng deploy**:
- **Mục tiêu & Người dùng cuối:** Ai dùng và hành động chính duy nhất họ cần hoàn thành là gì?
- **Nguồn dữ liệu & Tích hợp ngoài:** Tĩnh (Markdown/JSON) / LocalStorage / SQLite nhẹ / API có sẵn? Nếu dùng AI/LLM thì chọn hãng/model nào (Gemini, Claude, OpenAI, Local...)?
- **Gu thẩm mỹ (nếu có UI):** Tông màu, vibe mong muốn, hoặc website tham chiếu → **kết hợp skill `frontend-design`** để tạo giao diện có cá tính, tránh mẫu AI đại trà.
- **Đích chạy & Mức test:** Static deploy (Vercel / Cloudflare Pages / GitHub Pages) hay chạy local 1 lệnh; có cần quay video kiểm chứng UI không?
- **Decision Lock nhanh:** Chốt gọn phạm vi vào `docs/MINI_SPEC.md` và chờ người dùng gật đầu trước khi code.

### Bước 2 — 1-Page Spec (`docs/MINI_SPEC.md` ≤ 50 dòng)
Viết nhanh tệp `docs/MINI_SPEC.md` (tối đa **50 dòng**) làm nguồn chân lý duy nhất, gồm đúng 4 mục:
```markdown
# MINI SPEC — <Tên dự án>
- **Mục tiêu:** <1 câu> | **Stack:** <tối giản nhất, VD: React+Vite+Tailwind hoặc HTML/JS thuần hoặc Python CLI>
- **Dữ liệu:** <JSON tĩnh / LocalStorage / SQLite / API X>

## 1. Phạm vi cốt lõi (1–5 màn hình hoặc chức năng)
1. <Màn hình / Chức năng 1 — luồng người dùng chính>
2. <Màn hình / Chức năng 2>

## 2. KHÔNG làm ở bản này (Non-Goals — Chống phình việc)
- Không làm Auth/RBAC phức tạp, Admin Panel, thanh toán, đa ngôn ngữ... (liệt kê cụ thể)

## 3. Tiêu chí xong (Definition of Done)
- [ ] Chạy local 1 lệnh không lỗi Build/Console
- [ ] Responsive Desktop + Mobile (375px) & Pass 1 Happy Path + 1 Edge Case
```
> **Cổng duyệt nhẹ:** Cho người dùng liếc qua `MINI_SPEC.md` (~5 giây). Nếu yêu cầu đã quá rõ ràng và nhỏ (< 30 phút), chốt inline và đi thẳng sang Bước 3.

### Bước 3 — Execute (Code thẳng theo Vertical Slice)
- **KHÔNG** vẽ BFD, Use Case, ERD, RDM, Sequence, OpenAPI hay dựng Docker/Kubernetes nếu bài toán không thực sự yêu cầu.
- Code thẳng từng lát cắt hoàn chỉnh (dữ liệu mẫu thật + logic + giao diện dùng được ngay), tuân thủ `ponytail.md` (ít code mới nhất, không abstraction thừa), `graphify-first.md` và `security-standards.md` (không hardcode API key, đọc `.env`, validate input cơ bản).
- Nếu có UI: gọi skill **`frontend-design`** để chốt bảng màu, typography, layout sáng tạo và có trạng thái rỗng/lỗi cơ bản.
- Khi cần sửa lỗi hoặc dọn code trong lúc làm → gọi **`/dev-core fast-fix`** hoặc **`/dev-core refactor`**.

### Bước 4 — Verify (Gọi `/dev-core test-code` & Kiểm Chứng Thực Tế)
Chạy thật ứng dụng trước khi báo xong (tuyệt đối không đoán) theo quy trình **`/dev-core test-code`**:
- [ ] **Build & Type-check xanh:** `npm run build` / lệnh chạy tương ứng trả exit code `0`.
- [ ] **0 lỗi Console / Network & Responsive:** Kiểm tra trực tiếp bằng **Playwright** hoặc **Chrome DevTools MCP** cả Desktop (~1440px) và Mobile (~375px), 0 lỗi đỏ JS/asset 404, không vỡ tràn ngang (`overflow-x`).
- [ ] **2 ca kiểm tra tối thiểu + Smart Video Evidence:** 1 **Happy Path** + 1 **Edge Case** (input rỗng/sai định dạng, dữ liệu trống, hoặc API timeout); xuất video bằng chứng vào `tests/evidence/videos/` khi có UI web.
- [ ] **Bảo mật nhanh (nếu app có Auth/API công khai):** Chạy nhanh kiểm tra cơ bản hoặc gọi **`/security-hunt`** (chế độ `Pha 6 Smoke Check`).

### Bước 5 — Ship (Bàn giao & Deploy 1 bước)
1. Đảm bảo lệnh chạy local gọn trong **1 lệnh duy nhất** (ghi rõ trong `README.md` ngắn 10–15 dòng kèm biến `.env.example` nếu có).
2. Chọn phương án deploy nhanh phù hợp:
   - **Static / SPA / Next / Astro:** Vercel (`vercel --prod`), Cloudflare Pages (`wrangler pages deploy dist`), hoặc Netlify/GitHub Pages.
   - **CLI / Tool local:** 1 script chạy thẳng (`npm start`, `python main.py`, binary đơn).
3. Khi cần commit/tạo PR sạch lên Git → gọi **`/dev-core git-flow`** (quét chặn lộ secret + 3 Conventional Commits chuẩn).

---

## Anti-Patterns (Cấm tuyệt đối)

- **Bệnh Over-Engineering:** Làm landing page / tool 2 màn hình mà tự ý dựng microservices, Redis, Docker Compose, 4 tầng Repository/Factory, hay vẽ 5 loại sơ đồ UML.
- **Tự ý áp đặt công nghệ/AI provider hoặc hỏi qua loa rồi code đại:** Chưa hỏi user chọn hãng AI/API/dữ liệu nào đã tự viết code gắn cứng OpenAI hay dịch vụ lạ.
- **Vòng hỏi lan man vô ích:** Hỏi các chi tiết không liên quan tới phạm vi sản phẩm nhỏ, nhưng tuyệt đối không bỏ qua các quyết định dễ gây phải sửa lại.
- **Bỏ quên Non-Goals:** Tự ý nhồi thêm Dark Mode, Login, Export PDF, Animation rối mắt không ai yêu cầu.
- **Bỏ qua bước Verify:** Viết xong code rồi báo "xong" mà chưa build thử hoặc chưa kiểm tra Mobile/Console.

## Quality Gate (Trước khi bàn giao)

- [ ] `docs/MINI_SPEC.md` ≤ 50 dòng, ghi rõ phạm vi và danh sách **KHÔNG làm**.
- [ ] Không hardcode secret/key; validate dữ liệu biên cơ bản.
- [ ] Build sạch, 0 lỗi Console, hiển thị gọn cả Desktop & Mobile (nếu có UI).
- [ ] Đã kiểm chứng thực tế tối thiểu **1 Happy Path + 1 Edge Case**.
- [ ] Kết thúc báo cáo bằng 1–2 dòng theo `ponytail.md` nêu rõ phần đã bỏ qua / giới hạn hiện tại.
