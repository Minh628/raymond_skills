---
name: ooad-sdlc
description: "Bo quy trinh Spec-Driven Development 0-100 chuyen sau cho DO AN OOAD, he thong quan ly nghiep vu, thuong mai dien tu, dat dich vu va SaaS da vai tro (11 pha: domain-discovery, bfd, usecase, erd-rdm-class, sequence, ui, ui-prototype, repo-architecture, sprint-plan, test-verify, release-defense; Pha 6 goi sang dev-core; Pha 5-8 tich hop security-hunt). Chi kich hoat khi lam do an/he thong nghiep vu lon hoac go /ooad-sdlc <ten>. CAM tu kich hoat cho website nho/landing page (dung quick-ship), AI Auto Trade/OCR/Bot/Data Pipeline (dung ai-eval-lab), script lat vat (dung dev-core) hay lam CV (dung tech-harvard-cv)."
---

# /ooad-sdlc — Quy Trình Làm Đồ Án & Hệ Thống Nghiệp Vụ Chuẩn 0 → 100

Bộ quy trình chuyên sâu theo chuẩn **Spec-Driven Development (SDD)** + **Full OOAD SDLC** + **Shift-Left Security** (tích hợp Deep Interview Gate chống áp đặt, `Web Search First` cập nhật dài hạn, dây chuyền Test & Video Bằng Chứng). Tổ chức dạng module để tra cứu **đúng 1 file** mỗi lần dùng (Progressive Disclosure) và phối hợp trực tiếp với **`dev-core`** (Pha 6), **`security-hunt`** (Pha 5–8) cùng các công cụ sẵn có (`graphify-first`, `ponytail`, `archify`, `frontend-design`, `figma-*`, `/grill-me`, `/boost`).

> **Phạm vi áp dụng:** Chỉ dùng cho **Đồ án tốt nghiệp/môn học OOAD, Hệ thống quản lý (ERP/CRM/HRM/LMS/Booking/E-Commerce/Xếp lịch), SaaS đa vai trò**.
> - Website nhỏ / Landing Page / Portfolio / Tool mini → dùng skill **`quick-ship`**.
> - AI Auto Trade / Nhận diện tài liệu (OCR) / Bot / Data-ML Pipeline → dùng skill **`ai-eval-lab`**.
> - Code, Test+Video, Debug 4 bước, Refactor, Git/PR ở Pha 6 → gọi sang skill **`dev-core`**.
> - Kiểm thử bảo mật chuyên sâu / Bug Bounty / Pentest được cấp phép → gọi sang skill **`security-hunt`**.

## Lộ trình tổng thể (0 → 100)

```text
[Pha 0-1] domain-discovery   (search_web app thật → Deep Interview đa vòng → Decision Lock → DAC_TA_NGHIEP_VU.md)
    ↓
[Pha 2a]  bfd                (Pre-Flight Interview → BFD 2 cấp .mmd trong docs/diagrams/bfd/ — đường thẳng ---, tách mịn EBP)
    ↓
[Pha 2b]  usecase            (Pre-Flight Interview → DAC_TA_USE_CASES.md & puml/UseCase_Overview + UC_PH*.puml khớp 100%)
    ↓
[Pha 3a]  erd-rdm-class      (Pre-Flight Interview → Khớp 3 chiều: erd/ + rdm/ + class/, gồm StateMachines & Data Dict)
    ↓
[Pha 3b]  sequence           (Pre-Flight Interview → 100% 1-1 Sequence BCE .puml cho mọi UC chính, khớp Class & RDM)
    ↓
[Pha 3c]  ui                 (Pre-Flight Interview → UI_SPEC.md SCR-xx gắn 100% UC + Wireflow.mmd + 4 trạng thái + WCAG 2.2)
    ↓
[Pha 3d]  ui-prototype       (Deep Creative Interview + search_web dữ liệu thật → Prototype tương tác khớp 100% UC/Seq/RDM)
    ↓
[Pha 4]   repo-architecture  (search_web LTS/Model/Stack → Deep Interview 7 Trục Doanh Nghiệp → Decision Lock → ADRs + Repo + CI)
    ↓
[Pha 5]   sprint-plan        (Hỏi Team/Solo → Plan W#-Tn / S#-xx BẮT BUỘC có Test Deliverables + Tag bảo mật [Sec: ...])
    ↓
[Pha 6]   ──► Gọi `dev-core` (feature-build | test-code | fast-fix | refactor | git-flow — BẮT BUỘC test-code + Smart Video + Sec Smoke)
    ↓
[Pha 7]   test-verify        (Bước 0 Rollup test từ Pha 6 → Interview lập Video_Test_Plan 10-20 clip → CI Shards + /security-hunt + UAT)
    ↓
[Pha 8]   release-defense    (search_web LTS deploy → Interview → Deploy/Rollback + Perimeter Check `/security-hunt` + Video/PDF/Vấn đáp)
```

## Usage

```text
/ooad-sdlc domain-discovery     # Pha 0-1: Khảo sát web, phỏng vấn sâu đa vòng, chốt nghiệp vụ & MVP
/ooad-sdlc bfd                  # Pha 2a:  BFD 2 cấp (.mmd) xuất vào docs/diagrams/bfd/
/ooad-sdlc usecase              # Pha 2b:  Đặc tả UC chi tiết & sơ đồ .puml khớp 100% trong docs/diagrams/usecases/
/ooad-sdlc erd-rdm-class        # Pha 3a:  ERD + State (erd/), RDM 3NF (rdm/), Class Diagram (class/) khớp 3 chiều
/ooad-sdlc sequence             # Pha 3b:  Sequence Diagram BCE (.puml) phủ 100% 1-1 mọi UC chính trong docs/diagrams/sequences/
/ooad-sdlc ui                   # Pha 3c:  UI Spec (SCR-xx, 4 trạng thái, WCAG 2.2) & Wireflow trong docs/diagrams/ui-spec/
/ooad-sdlc ui-prototype         # Pha 3d:  Phỏng vấn thẩm mỹ sâu + dữ liệu thật → Prototype tương tác (React/HTML/Figma)
/ooad-sdlc repo-architecture    # Pha 4:   search_web + Phỏng vấn 7 trục doanh nghiệp → ADRs, khung BE/FE/tests, API Contract & CI
/ooad-sdlc sprint-plan          # Pha 5:   Hỏi Team/Solo → Plan chi tiết kèm Test Deliverables & Security Threat Tags
/ooad-sdlc test-verify          # Pha 7:   Tổng hợp test Pha 6 (TEST_INVENTORY) → Video_Test_Plan (10-20 clip) + CI Shards + /security-hunt + UAT
/ooad-sdlc release-defense      # Pha 8:   Deploy LTS mới nhất, Rollback, Perimeter Check (/security-hunt), Pipeline Chương 7 & Vấn đáp
/ooad-sdlc audit                # Kiểm toán nhanh repo hiện tại đang ở Pha nào, phát hiện lệch Spec↔Code & gợi ý bước tiếp
```

*(Pha 6 thực thi trực tiếp bằng skill **`dev-core`**: `/dev-core feature-build`, `/dev-core test-code`, `/dev-core fast-fix`, `/dev-core refactor`, `/dev-core git-flow`.)*

## Quy tắc Hiến pháp (Bắt buộc mọi Pha)

1. **Ủy quyền Phỏng Vấn Sâu & `Web Search First` qua skill `deep-clarify` (CẤM TỰ ÁP ĐẶT):**
   - Trước khi sinh tài liệu, sơ đồ, thiết kế repo hay kế hoạch ở **bất kỳ pha nào còn điểm quyết định mở**, **BẮT BUỘC gọi skill `deep-clarify`** (`~/.agents/skills/deep-clarify/SKILL.md`):
     - Chế độ **`full`** (bắt buộc `search_web` + `ask_question` đa vòng tới khi 0 điểm mù + dừng tại Decision Lock): Pha `0–1` (`domain-discovery`), `3d` (`ui-prototype`), `4` (`repo-architecture`).
     - Chế độ **`targeted`** (khóa đúng điểm mở theo pha + `search_web` khi chạm công nghệ/bảo mật/deploy + dừng tại Decision Lock): Pha `2a`, `2b`, `3a`, `3b`, `3c`, `5`, `7`, `8`.
   - Không dừng ở 3–4 câu sơ sài; hỏi tới khi **0 còn giả định ngầm** (cấm tự chọn AI/LLM provider như OpenAI, Tech Stack, DB, Cloud, Payment hay Team/Solo). Chỉ bỏ qua khi user nói rõ *"tự quyết giúp tôi / fast mode"*.
2. **Linh hoạt Dài hạn (Không Khuôn Mẫu Cứng):**
   - Toàn bộ bảng công nghệ, mô hình, ví dụ trong các file `references/` chỉ là **khung tham khảo linh hoạt** — tự thích ứng theo bài toán thực tế (VD: hệ thống xếp lịch/học vụ/y tế không có giỏ hàng hay thanh toán thì bỏ qua phần thương mại; dự án có AI thì dùng `deep-clarify` tra `search_web` và phỏng vấn chọn đúng model provider hiện hành, cấm khóa cứng tên hãng hay version cũ).
3. **Dây chuyền Test, Video & Shift-Left Security (Pha 5 → 6 → 7 → 8):**
   - **Pha 5 (`sprint-plan`):** Dù Team hay Solo, mọi task đều phải có mục **Test Deliverables** (đường dẫn file test chuẩn để Pha 7 gom lại) và **Security Threat Tags (`[Sec: ...]`)** cho vùng nhạy cảm.
   - **Pha 6 (`dev-core`):** Mọi `feature-build`, `fast-fix`, `refactor` đều kết thúc bằng gọi **`/dev-core test-code`** (Playwright / Chrome DevTools MCP + Smart Video Evidence + Shift-Left Security Smoke Check).
   - **Pha 7 (`test-verify`):** Bắt đầu bằng **Test Inventory Rollup** (quét toàn bộ test nhóm/solo đã viết ở Pha 6 → `docs/TEST_INVENTORY.md`), phỏng vấn lập **`docs/plans/Video_Test_Plan.md`** (VD 10–20 video kịch bản), xuất bộ video `V01..VN` + `VIDEO_INDEX.md` + CI Shards + gọi **`/security-hunt`** (có `scope.py` & 7-Question Validation Gate).
   - **Pha 8 (`release-defense`):** Pre-Launch Perimeter Check & Evidence Hygiene qua **`/security-hunt`**, tận dụng lại bộ video từ Pha 7.
4. **Progressive Disclosure & Audit nhanh:**
   - **Chỉ đọc duy nhất 1 file `references/<subcommand>.md` tương ứng** với pha đang làm.
   - Nếu người dùng gõ `/ooad-sdlc audit`: không đọc 11 file references — quét trực tiếp `docs/`, `prototype/`, `tests/` và cây thư mục repo để báo cáo: **(a) Dự án đang ở Pha mấy (0→8)**, **(b) Cross-Artifact Drift**, và **(c) Gợi ý bước tiếp**.
5. **100% Polyglot & Quy ước Sơ đồ:**
   - Hỗ trợ mọi nền tảng/ngôn ngữ (Web, Mobile, CLI/Desktop/Engine, AI Hybrid).
   - **Chuẩn UML → PlantUML (`.puml`):** Use Case (`docs/diagrams/usecases/puml/*.puml`), Class Diagram (`docs/diagrams/class/ClassDiagram_*.puml`), Sequence BCE (`docs/diagrams/sequences/PH*/seq_*.puml`).
   - **Phi-UML / Dữ liệu / Luồng → Mermaid (`.mmd`):** BFD (`docs/diagrams/bfd/BFD_*.mmd` — dùng `---`), ERD logic (`docs/diagrams/erd/ERD.mmd`), State Machine (`docs/diagrams/erd/StateMachines.mmd`), RDM 3NF (`docs/diagrams/rdm/RDM.mmd`), Wireflow (`docs/diagrams/ui-spec/Wireflow.mmd`).
   - Render đẹp cho báo cáo khi cần bằng PlantUML / `archify` / `figma-generate-diagram`; UI thẩm mỹ gọi `frontend-design` / `figma-design-to-code`.
6. **Spec-First Delta Update & Cổng duyệt (Gate):**
   - Đổi yêu cầu giữa chừng → cập nhật `docs/` trước rồi mới sửa code & test.
   - Bắt buộc dừng chờ người dùng xác nhận (`Accept`) sau khi hoàn thành tài liệu/kế hoạch ở Pha 0–5, 7 và `release-defense`.

## Danh sách References

| Pha | Lệnh | File chi tiết | Đầu ra chính trong repo |
|---|---|---|---|
| 0–1 | `/ooad-sdlc domain-discovery` | [references/domain-discovery.md](references/domain-discovery.md) | `docs/DAC_TA_NGHIEP_VU.md` |
| 2a | `/ooad-sdlc bfd` | [references/bfd.md](references/bfd.md) | `docs/diagrams/bfd/BFD_Overview.mmd`, `BFD_Detail_*.mmd` |
| 2b | `/ooad-sdlc usecase` | [references/usecase.md](references/usecase.md) | `docs/diagrams/usecases/DAC_TA_USE_CASES.md`, `puml/*.puml` |
| 3a | `/ooad-sdlc erd-rdm-class` | [references/erd-rdm-class.md](references/erd-rdm-class.md) | `docs/diagrams/{erd,rdm,class}/...` (khớp 3 chiều) |
| 3b | `/ooad-sdlc sequence` | [references/sequence.md](references/sequence.md) | `docs/diagrams/sequences/SEQUENCE_INDEX.md`, `PH*/seq_*.puml` |
| 3c | `/ooad-sdlc ui` | [references/ui.md](references/ui.md) | `docs/diagrams/ui-spec/{UI_SPEC.md,Wireflow.mmd}` |
| 3d | `/ooad-sdlc ui-prototype` | [references/ui-prototype.md](references/ui-prototype.md) | `prototype/` (React/HTML + `PROTOTYPE_NOTES.md`) hoặc Figma |
| 4 | `/ooad-sdlc repo-architecture` | [references/repo-architecture.md](references/repo-architecture.md) | `docs/ADRs.md`, `docs/API_CONTRACT.md`, `SETUP.md`, khung repo + CI |
| 5 | `/ooad-sdlc sprint-plan` | [references/sprint-plan.md](references/sprint-plan.md) | `docs/plans/Plan_WeekN.md` hoặc `Solo_Plan_SprintN.md` (+ Test & Sec tags) |
| 6 | `/dev-core <subcommand>` | *(Skill độc lập `dev-core`)* | `feature-build` \| `test-code` \| `fast-fix` \| `refactor` \| `git-flow` |
| 7 | `/ooad-sdlc test-verify` | [references/test-verify.md](references/test-verify.md) | `docs/TEST_INVENTORY.md`, `Video_Test_Plan.md`, `V01..VN`, `VIDEO_INDEX.md`, CI Shards, `/security-hunt`, UAT |
| 8 | `/ooad-sdlc release-defense` | [references/release-defense.md](references/release-defense.md) | `Plan_Release.md`, Smoke/Rollback, Perimeter Check, Chương 7, PDF/Video & Vấn đáp |
