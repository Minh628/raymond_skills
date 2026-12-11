---
name: security-hunt
description: "Kiem thu bao mat & Shift-Left Security (boc kho 85 skills Claude-BugHunter co lap tai vendor, 0 bloat context, doc lap moi AI/IDE). Dung cho Threat Tagging, Security Smoke Check, Active Hunt, Pre-Launch Check, hoac bug bounty/lab (DVWA, Juice Shop) tren muc tieu DUOC CAP PHEP."
---

# /security-hunt — Kiểm Thử Bảo Mật & Shift-Left Security (Lazy-Load 85 Skills)

Skill điều phối gọn nhẹ (Progressive Disclosure) bọc kho **85 skills + 16 workflows + `scope.py`** của `Claude-BugHunter` cô lập tại `../../vendor/Claude-BugHunter/` (`~/.agents/vendor/Claude-BugHunter/` — đặt ngoài `skills/` để 0 phình context đầu phiên).

> **Ranh giới Pháp lý & Đạo đức (100% Bắt buộc):**
> - **CHỈ** kiểm thử mục tiêu được cấp phép rõ ràng (`localhost`/staging dự án của bạn, bug bounty In-Scope, hoặc lab công khai như OWASP Juice Shop, DVWA, Hacker101).
> - **CẤM TUYỆT ĐỐI** quét mục tiêu chưa ủy quyền, DoS/phá dữ liệu thật, internal AD lateral movement, C2 hay binary exploitation.

---

## 0. Scope Lock Gate (Soft Hook `deep-clarify` hoặc Hỏi Trực Tiếp)

Trước khi gửi bất kỳ request nào, khóa đủ 4 thông tin và **DỪNG chờ người dùng xác nhận (`Decision Lock`)**:
1. **Chế độ:** `Threat Tagging` (chỉ gắn tag rủi ro, 0 gửi request) | `Smoke Check` (1–3 lỗi đúng phạm vi feature vừa code) | `Full Authorized Hunt` (6 bước + 7-Question Gate) | `Pre-Launch Perimeter & PII Hygiene` | `Standalone Bug Bounty / Lab`.
2. **Scope In/Out:** Domain/URL/Port được phép và danh sách cấm đụng.
3. **Tài khoản & Stack:** Tối thiểu 2 user A/B cùng role (test IDOR) + 1 role cao hơn (nếu có) và tech stack.
4. **Công cụ:** Mặc định `curl` + Playwright / Chrome DevTools + automated test; chỉ bật Burp MCP khi người dùng đang chạy Burp Suite (`../../vendor/Claude-BugHunter/engine/burp-mcp.json.example`).

---

## 1. Quy Trình 6 Bước Chuẩn + Web Search First

1. **Scope Lock:** Khi chạy Full Hunt/Standalone, đọc `vendor/Claude-BugHunter/skills/recon-scope-triage/SKILL.md` và khóa biên bằng `python ../../vendor/Claude-BugHunter/engine/scope.py` (fail-closed, chặn mọi URL ngoài scope).
2. **Web Search First:** Tra `search_web` kiểm tra CVE/advisory mới nhất cho đúng phiên bản framework/ORM/auth lib của mục tiêu (ghi ngày tra cứu).
3. **Recon & Surface Map:** Liệt kê endpoint, tham số, role, upload, webhook, LLM/RAG (đọc `skills/bb-methodology/SKILL.md` khi cần).
4. **Targeted Hunt (CHỈ đọc 1–3 skill khớp bề mặt — CẤM đọc tràn lan 85 skill):** Mở đúng `../../vendor/Claude-BugHunter/skills/<ten-skill>/SKILL.md` theo bảng mục lục bên dưới.
5. **7-Question Validation Gate (Chống False Positive):** Đọc `skills/triage-validation/SKILL.md` — mọi lỗ hổng báo cáo phải có PoC tái hiện deterministic, không ghi lỗi lý thuyết suông.
6. **Evidence Hygiene & Report:** Đọc `skills/evidence-hygiene/SKILL.md` (xóa/che sạch token, mật khẩu, PII khỏi log/screenshot). Dự án có `docs/UAT_BUG_LOG.md` → ghi mức `P0/P1/P2` (Soft Hook `/dev-core fast-fix` để vá); Bug Bounty/Pentest → dùng `skills/report-writing/SKILL.md`.

---

## 2. Mục Lục Lazy-Load (`../../vendor/Claude-BugHunter/skills/`)

| Nhóm bề mặt / Lỗ hổng | Tên thư mục skill |
|---|---|
| **Phương pháp, Scope & Triage** | `bb-methodology`, `recon-scope-triage`, `hunt-dispatch`, `triage-validation`, `exploit-completion`, `evidence-hygiene`, `report-writing`, `redteam-report-template`, `bugcrowd-reporting`, `redteam-mindset`, `regression-hunting`, `bb-local-toolkit`, `security-arsenal`, `bug-bounty` |
| **Auth, Session & Quyền (API1/2/5)** | `hunt-idor`, `hunt-auth-bypass`, `hunt-ato`, `hunt-jwt-crypto`, `hunt-oauth`, `hunt-saml`, `hunt-session`, `hunt-mfa-bypass`, `hunt-forgot-password`, `hunt-brute-force` |
| **Logic Nghiệp vụ & Concurrency** | `hunt-business-logic`, `hunt-race-condition`, `hunt-exceptional-conditions`, `hunt-fintech-graphql`, `hunt-captcha-bypass` |
| **Injection & Input** | `hunt-sqli`, `hunt-nosqli`, `hunt-xss`, `hunt-dom`, `hunt-html-injection`, `hunt-ssti`, `hunt-xxe`, `hunt-lfi`, `hunt-rce`, `hunt-deserialization`, `hunt-ldap` |
| **API, Web & Upload** | `hunt-api-misconfig`, `hunt-shadow-api`, `hunt-spa-api`, `hunt-graphql`, `hunt-grpc`, `hunt-websocket`, `hunt-file-upload`, `hunt-ssrf`, `hunt-cors`, `hunt-csrf`, `hunt-clickjacking`, `hunt-open-redirect`, `hunt-host-header`, `hunt-cache-poison`, `hunt-http-smuggling`, `hunt-source-leak` |
| **AI / LLM / RAG** | `hunt-llm-ai`, `hunt-rag-vector` |
| **Theo Framework / Stack** | `hunt-nodejs`, `hunt-nextjs`, `hunt-springboot`, `hunt-aspnet`, `hunt-laravel`, `hunt-sharepoint`, `hunt-misc` |
| **Recon, OSINT & Cloud/Infra** | `web2-recon`, `offensive-osint`, `osint-methodology`, `hunt-subdomain`, `hunt-tls-network`, `hunt-cloud-misconfig`, `cloud-iam-deep`, `hunt-k8s`, `hunt-cicd`, `supply-chain-attack-recon` |
| **Enterprise / Mobile / Web3** | `m365-entra-attack`, `okta-attack`, `enterprise-vpn-attack`, `vmware-vcenter-attack`, `hunt-ntlm-info`, `mid-engagement-ir-detection`, `apk-redteam-pipeline`, `ios-redteam-pipeline`, `web3-audit`, `meme-coin-audit` |

*(16 workflows tham chiếu nhanh nằm tại `../../vendor/Claude-BugHunter/commands/`: `scope.md`, `recon.md`, `surface.md`, `hunt.md`, `validate.md`, `triage.md`, `report.md`, `chain.md`, `diff.md`, `token-scan.md`, `autopilot.md`...)*

---

## 3. Quality Gate
- [ ] Đã khóa Scope In/Out và được người dùng xác nhận tại Decision Lock.
- [ ] Chỉ nạp chọn lọc 1–3 skill liên quan (0 bloat context).
- [ ] Mọi lỗ hổng đã qua **7-Question Validation Gate** (PoC deterministic, 0 đoán mò) và làm sạch PII/token (`evidence-hygiene`).
- [ ] Chốt 1–2 dòng cuối nêu phạm vi chưa quét và rủi ro tồn đọng.
