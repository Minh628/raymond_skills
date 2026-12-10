---
name: security-hunt
description: "Skill cua ngo bao mat & Shift-Left Security boc tron kho 85 skills cua elementalsouls/Claude-BugHunter (co lap tai vendor, 0 bloat context). Kich hoat khi lam Threat Modeling Pha 5, Security Smoke Check Pha 6, Active Security Hunt Pha 7, Pre-Launch Perimeter Check Pha 8, hoac kiem thu bao mat / bug bounty / lab (DVWA, Juice Shop, Hacker101) tren he thong DUOC CAP PHEP."
---

# /security-hunt — Cửa Ngõ Kiểm Thử Bảo Mật & Shift-Left Security

Skill điều phối gọn nhẹ (Progressive Disclosure) bọc trọn bộ **85 skills + 16 commands + 681 mẫu báo cáo + `scope.py`** của `elementalsouls/Claude-BugHunter` được lưu cô lập tại:
- **Kho cục bộ:** `~/.agents/vendor/Claude-BugHunter/` *(tương đối: `../../vendor/Claude-BugHunter/`; trên Windows `~` tương đương `%USERPROFILE%`, dùng `/` chạy chung cho macOS, Linux, Windows — đặt ngoài thư mục `skills/` để tuyệt đối không làm phình danh sách `<skills>` ở chat hàng ngày)*.

> **Ranh giới Pháp lý & Đạo đức (Bắt buộc 100%):**
> - **CHỈ** chạy trên mục tiêu được cấp phép rõ ràng: ứng dụng do bạn sở hữu (`localhost`, staging/dev của dự án), chương trình bug bounty trong phạm vi In-Scope, hoặc lab luyện tập công khai (OWASP Juice Shop, DVWA, Hacker101, Vulnweb).
> - **CẤM TUYỆT ĐỐI** quét mục tiêu không có ủy quyền, tấn công DoS/phá hoại dữ liệu thật, internal Active Directory lateral movement, C2 framework hoặc binary exploitation.

---

## 0. Deep Interview & Scope Lock Gate (Gọi skill `deep-clarify` chế độ `targeted`)

Trước khi chạy bất kỳ kiểm tra nào, **BẮT BUỘC gọi skill `deep-clarify`** (`~/.agents/skills/deep-clarify/SKILL.md`, chế độ `targeted`) để phỏng vấn đa vòng tới khi 0 còn điểm mù về Scope và khóa đủ 4 thông tin:
1. **Chế độ thực thi:**
   - `Pha 5 — Threat Tagging` (gắn tag nhóm lỗ hổng cần phòng thủ vào `Plan_WeekN` / `Solo_Plan`, chỉ đọc lý thuyết, **không gửi request**).
   - `Pha 6 — Task Security Smoke Check` (kiểm tra nhanh 1–3 lỗ hổng đúng phạm vi tính năng vừa code trong `dev-core`).
   - `Pha 7 — Full Authorized Hunt` (chạy đầy đủ 6 bước + 7-Question Validation Gate trên `localhost` / staging dự án, đẩy bug vào `docs/UAT_BUG_LOG.md`).
   - `Pha 8 — Pre-Launch Perimeter & PII Hygiene` (rà bề mặt công khai, CORS, security headers, lộ `.env`/source, dependency CVE & sạch PII trước khi bàn giao).
   - `Standalone — Bug Bounty / Lab Practice` (quy trình đầy đủ cho OWASP Juice Shop / chương trình hợp lệ).
2. **Phạm vi được cấp phép (Scope):** Domain/URL/Port chính xác (`http://localhost:...`, staging URL, hoặc file scope chương trình) và danh sách **Out-of-Scope** cấm đụng.
3. **Tài khoản & Stack mục tiêu:** Tài khoản test (ít nhất 2 user A/B cùng role để test IDOR + 1 role cao hơn nếu có) và tech stack chính (Node/Next/Spring/.NET/Laravel/GraphQL/LLM...).
4. **Công cụ thực thi:** Mặc định dùng `curl` + Playwright / Chrome DevTools + automated test; hỏi xem có bật **Burp MCP** (chỉ khi người dùng đang mở Burp Suite) hay không.

> **Cổng Khóa Quyết Định (Decision Lock):** Tóm tắt ngắn gọn `Chế độ | Mục tiêu In-Scope | Danh sách nhóm lỗ hổng dự kiến | Ranh giới cấm đụng` → **dừng chờ người dùng xác nhận** trước khi gửi bất kỳ request nào!
> *(Chế độ `Pha 5 Threat Tagging` & `Pha 6 Smoke Check` nội bộ có thể chốt gọn trong 1 lượt hỏi nếu đã rõ từ Plan/Task.)*

---

## 1. Quy Trình 6 Bước Chuẩn + Web Search First

1. **Scope Lock:** Đọc `~/.agents/vendor/Claude-BugHunter/skills/recon-scope-triage/SKILL.md` (khi chạy Pha 7 / Standalone) và kiểm tra ranh giới bằng `python3 ~/.agents/vendor/Claude-BugHunter/engine/scope.py` (trên Windows có thể dùng `python` — fail-closed, mọi URL ngoài scope bị chặn ngay).
2. **Web Search First (Cập nhật CVE & OWASP mới nhất):** Dùng `search_web` kiểm tra CVE/advisory mới nhất cho đúng phiên bản framework/ORM/auth library mà mục tiêu đang chạy (VD: Next.js, Express, Prisma, Spring Boot, ASP.NET, Laravel, JWT libs) và trích dẫn ngày tra cứu.
3. **Recon & Surface Map:** Lập danh sách endpoint, tham số, role, upload, webhook, tính năng AI/LLM (đọc `skills/bb-methodology/SKILL.md` hoặc `commands/surface.md` khi cần).
4. **Targeted Hunt (Progressive Disclosure — CHỈ đọc 1–3 skill liên quan):** Tra bảng Mục lục bên dưới → mở đúng `~/.agents/vendor/Claude-BugHunter/skills/<ten-skill>/SKILL.md` tương ứng với bề mặt thật của mục tiêu. **CẤM đọc tràn lan 85 skill.**
5. **7-Question Validation Gate (Chống báo động giả):** Bắt buộc đọc `skills/triage-validation/SKILL.md` trước khi kết luận bất kỳ lỗi nào là lỗ hổng thật (phải chứng minh tác động thực tế bằng bằng chứng tái hiện deterministic, không ghi lỗi lý thuyết suông).
6. **Evidence Hygiene & Report:** Đọc `skills/evidence-hygiene/SKILL.md` (che/xóa sạch token thật, mật khẩu, PII khỏi log/screenshot/báo cáo).
   - Trong dự án `ooad-sdlc` → ghi vào `docs/UAT_BUG_LOG.md` (gắn mức `P0/P1/P2`) và sửa bằng `/dev-core fast-fix`.
   - Trong Bug Bounty / Pentest → đọc `skills/report-writing/SKILL.md` hoặc `skills/redteam-report-template/SKILL.md`.

---

## 2. Mục Lục Lazy-Load (85 Skills tại `~/.agents/vendor/Claude-BugHunter/skills/`)

Chỉ mở đúng `<ten-skill>/SKILL.md` khớp với bề mặt mục tiêu:

| Nhóm bề mặt / Lỗ hổng | Tên thư mục skill trong `vendor/Claude-BugHunter/skills/` |
|---|---|
| **Phương pháp, Scope & Triage** | `bb-methodology`, `recon-scope-triage`, `hunt-dispatch`, `triage-validation`, `exploit-completion`, `evidence-hygiene`, `report-writing`, `redteam-report-template`, `bugcrowd-reporting`, `redteam-mindset`, `regression-hunting`, `bb-local-toolkit`, `security-arsenal`, `bug-bounty` |
| **Auth, Session & Quyền (API1/2/5)** | `hunt-idor`, `hunt-auth-bypass`, `hunt-ato`, `hunt-jwt-crypto`, `hunt-oauth`, `hunt-saml`, `hunt-session`, `hunt-mfa-bypass`, `hunt-forgot-password`, `hunt-brute-force` |
| **Logic Nghiệp vụ & Concurrency** | `hunt-business-logic`, `hunt-race-condition`, `hunt-exceptional-conditions`, `hunt-fintech-graphql`, `hunt-captcha-bypass` |
| **Injection & Input** | `hunt-sqli`, `hunt-nosqli`, `hunt-xss`, `hunt-dom`, `hunt-html-injection`, `hunt-ssti`, `hunt-xxe`, `hunt-lfi`, `hunt-rce`, `hunt-deserialization`, `hunt-ldap` |
| **API, Web & Upload** | `hunt-api-misconfig`, `hunt-shadow-api`, `hunt-spa-api`, `hunt-graphql`, `hunt-grpc`, `hunt-websocket`, `hunt-file-upload`, `hunt-ssrf`, `hunt-cors`, `hunt-csrf`, `hunt-clickjacking`, `hunt-open-redirect`, `hunt-host-header`, `hunt-cache-poison`, `hunt-http-smuggling`, `hunt-source-leak` |
| **AI / LLM / RAG** | `hunt-llm-ai`, `hunt-rag-vector` |
| **Theo Framework / Stack** | `hunt-nodejs`, `hunt-nextjs`, `hunt-springboot`, `hunt-aspnet`, `hunt-laravel`, `hunt-sharepoint`, `hunt-misc` |
| **Recon, OSINT & Hạ tầng/Cloud** | `web2-recon`, `offensive-osint`, `osint-methodology`, `hunt-subdomain`, `hunt-tls-network`, `hunt-cloud-misconfig`, `cloud-iam-deep`, `hunt-k8s`, `hunt-cicd`, `supply-chain-attack-recon` |
| **Enterprise / Mobile / Web3** | `m365-entra-attack`, `okta-attack`, `enterprise-vpn-attack`, `vmware-vcenter-attack`, `hunt-ntlm-info`, `mid-engagement-ir-detection`, `apk-redteam-pipeline`, `ios-redteam-pipeline`, `web3-audit`, `meme-coin-audit` |

- **16 Workflows tham chiếu nhanh** nằm tại `~/.agents/vendor/Claude-BugHunter/commands/` (`scope.md`, `recon.md`, `surface.md`, `hunt.md`, `validate.md`, `triage.md`, `report.md`, `chain.md`, `diff.md`, `token-scan.md`, `autopilot.md`...).

---

## 3. Tích Hợp Shift-Left Security (Pha 5 → Pha 8)

| Pha | Vai trò của `security-hunt` | Đầu ra bắt buộc |
|---|---|---|
| **Pha 5 (`sprint-plan`)** | Gắn thẻ `[Sec: ...]` cho từng task chạm Auth/Tiền/Kho/Upload/Webhook/LLM | Tag rủi ro + ca test phòng thủ trong `X.G` / Solo Slice |
| **Pha 6 (`dev-core test-code`)** | Chạy Security Smoke Check cục bộ đúng tag `[Sec: ...]` của task vừa code | 1–3 test tự động Pass/Fail (IDOR, RBAC, Mass Assignment, Race...) |
| **Pha 7 (`test-verify`)** | Chạy đầy đủ 6 bước trên `localhost`/staging + 7-Question Validation Gate | Danh sách lỗ hổng đã xác thực đẩy vào `docs/UAT_BUG_LOG.md` |
| **Pha 8 (`release-defense`)** | Perimeter Check (CORS, headers, `.env`/source leak, CVE) & PII Hygiene | Checklist bảo mật sạch + 0% lộ secret/PII trong báo cáo & video |

---

## 4. Tùy Chọn Bật Burp MCP (Mặc định Tắt)

Chỉ cấu hình khi bạn thực sự chạy **Burp Suite** song song:
- Tham khảo mẫu cấu hình tại `~/.agents/vendor/Claude-BugHunter/engine/burp-mcp.json.example` và `~/.agents/vendor/Claude-BugHunter/INSTALL.md`.
- Nếu không dùng Burp Suite, skill hoạt động trọn vẹn 100% bằng `curl` / HTTP client, Playwright, Chrome DevTools MCP và bộ script test tự động.

---

## 5. Quality Gate (Trước khi kết thúc lượt)

- [ ] Đã khóa Scope In/Out rõ ràng và được người dùng xác nhận ở Decision Lock (không bắn ngoài phạm vi).
- [ ] Chỉ nạp chọn lọc 1–3 file skill liên quan trong `vendor/Claude-BugHunter/skills/` (không đọc tràn lan).
- [ ] Mọi phát hiện báo cáo đều đã qua **7-Question Validation Gate** (có PoC tái hiện thật, 0 lỗi đoán mò).
- [ ] Đã làm sạch PII, token, mật khẩu thật khỏi log/báo cáo (`evidence-hygiene`).
- [ ] Chốt 1–2 dòng theo `ponytail.md` nêu phạm vi chưa quét và rủi ro còn lại.
