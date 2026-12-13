---
name: security-hunt
description: "Kiem thu bao mat & Shift-Left Security (lazy-load 85 skills Claude-BugHunter, 0 bloat). Dung cho Threat Tagging, Smoke Check, Active Hunt, Pre-Launch/Lab DUOC CAP PHEP."
---

# /security-hunt — Kiểm Thử Bảo Mật & Shift-Left Security (Lazy-Load 85 Skills)

Điều phối gọn nhẹ kho **85 skills + 16 workflows + `scope.py`** của `Claude-BugHunter` tại `../../vendor/Claude-BugHunter/` (cô lập ngoài `skills/` để 0 phình context).

> **Ranh giới Pháp lý (100% Bắt buộc):** CHỈ kiểm thử mục tiêu được ủy quyền (`localhost`/staging của bạn, bug bounty In-Scope, lab công khai như Juice Shop/DVWA). **CẤM** quét không phép, DoS, phá dữ liệu thật, internal AD lateral movement, C2, binary exploit.

## 0. Scope Lock Gate (Bắt buộc dừng chờ `Decision Lock`)
> **Pre-Flight (`deep-clarify` `targeted`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`targeted`** tập trung làm rõ 4 mục Scope Lock bên dưới. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`. **Ngoại lệ cứng:** Scope Lock là ranh giới pháp lý bắt buộc 100%, tuyệt đối không có ngoại lệ bỏ qua.)*

Trước khi gửi bất kỳ request nào, khóa đủ 4 mục sau:
1. **Chế độ:** `Threat Tagging` (0 request) | `Smoke Check` (1–3 lỗi quanh feature) | `Full Authorized Hunt` | `Pre-Launch Perimeter & PII` | `Standalone Bug Bounty / Lab`.
2. **Scope In/Out:** Domain/URL/Port được phép & cấm đụng.
3. **Tài khoản & Stack:** Tối thiểu 2 user A/B cùng role (test IDOR) + 1 role cao hơn + tech stack.
4. **Công cụ:** Mặc định `curl` + Playwright/Chrome DevTools + test tự động; chỉ bật Burp MCP khi đang chạy Burp (`../../vendor/Claude-BugHunter/engine/burp-mcp.json.example`).

## 1. Quy Trình 6 Bước
1. **Scope Lock:** Full Hunt/Standalone → đọc `skills/recon-scope-triage/SKILL.md` & chạy `python ../../vendor/Claude-BugHunter/engine/scope.py` (fail-closed).
2. **Web Search First:** Tra `search_web` CVE/advisory mới nhất đúng phiên bản stack (ghi ngày tra cứu).
3. **Recon & Surface Map:** Liệt kê endpoint, param, role, upload, webhook, LLM/RAG (`skills/bb-methodology/SKILL.md` khi cần).
4. **Targeted Hunt (CHỈ đọc 1–3 skill khớp bề mặt):** Mở `../../vendor/Claude-BugHunter/skills/<ten-skill>/SKILL.md` theo bảng mục lục dưới.
5. **7-Question Validation Gate:** Đọc `skills/triage-validation/SKILL.md` — mọi lỗi báo cáo phải có PoC tái hiện deterministic (0 false positive).
6. **Hygiene & Report:** Đọc `skills/evidence-hygiene/SKILL.md` (che sạch token/PII). Dự án có `docs/UAT_BUG_LOG.md` → ghi `P0/P1/P2` (Soft Hook `/dev-core fast-fix`); Bug Bounty → `skills/report-writing/SKILL.md`.

## 2. Mục Lục Lazy-Load (`../../vendor/Claude-BugHunter/skills/`)
| Nhóm | Thư mục skill |
|---|---|
| **Methodology & Triage** | `bb-methodology`, `recon-scope-triage`, `hunt-dispatch`, `triage-validation`, `exploit-completion`, `evidence-hygiene`, `report-writing`, `redteam-report-template`, `bugcrowd-reporting`, `redteam-mindset`, `regression-hunting`, `bb-local-toolkit`, `security-arsenal`, `bug-bounty` |
| **Auth & Access (API1/2/5)** | `hunt-idor`, `hunt-auth-bypass`, `hunt-ato`, `hunt-jwt-crypto`, `hunt-oauth`, `hunt-saml`, `hunt-session`, `hunt-mfa-bypass`, `hunt-forgot-password`, `hunt-brute-force` |
| **Business Logic & Race** | `hunt-business-logic`, `hunt-race-condition`, `hunt-exceptional-conditions`, `hunt-fintech-graphql`, `hunt-captcha-bypass` |
| **Injection & Input** | `hunt-sqli`, `hunt-nosqli`, `hunt-xss`, `hunt-dom`, `hunt-html-injection`, `hunt-ssti`, `hunt-xxe`, `hunt-lfi`, `hunt-rce`, `hunt-deserialization`, `hunt-ldap` |
| **API, Web & Upload** | `hunt-api-misconfig`, `hunt-shadow-api`, `hunt-spa-api`, `hunt-graphql`, `hunt-grpc`, `hunt-websocket`, `hunt-file-upload`, `hunt-ssrf`, `hunt-cors`, `hunt-csrf`, `hunt-clickjacking`, `hunt-open-redirect`, `hunt-host-header`, `hunt-cache-poison`, `hunt-http-smuggling`, `hunt-source-leak` |
| **AI / LLM / RAG** | `hunt-llm-ai`, `hunt-rag-vector` |
| **Framework / Stack** | `hunt-nodejs`, `hunt-nextjs`, `hunt-springboot`, `hunt-aspnet`, `hunt-laravel`, `hunt-sharepoint`, `hunt-misc` |
| **Recon, OSINT & Cloud** | `web2-recon`, `offensive-osint`, `osint-methodology`, `hunt-subdomain`, `hunt-tls-network`, `hunt-cloud-misconfig`, `cloud-iam-deep`, `hunt-k8s`, `hunt-cicd`, `supply-chain-attack-recon` |
| **Enterprise / Mobile / Web3** | `m365-entra-attack`, `okta-attack`, `enterprise-vpn-attack`, `vmware-vcenter-attack`, `hunt-ntlm-info`, `mid-engagement-ir-detection`, `apk-redteam-pipeline`, `ios-redteam-pipeline`, `web3-audit`, `meme-coin-audit` |

*(16 workflows nhanh: `../../vendor/Claude-BugHunter/commands/{scope,recon,surface,hunt,validate,triage,report,chain,diff,token-scan,autopilot}.md`)*

## 3. Quality Gate
- [ ] Khóa Scope In/Out được xác nhận tại Decision Lock; chỉ nạp 1–3 skill liên quan.
- [ ] Mọi lỗ hổng qua 7-Question Gate (PoC thật) & đã lọc sạch PII/token.
- [ ] Chốt 1–2 dòng phạm vi chưa quét và rủi ro tồn đọng.
