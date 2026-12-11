---
name: ooad-sdlc
description: "Spec-Driven Development 0-100 cho do an OOAD, he thong quan ly nghiep vu (ERP/CRM/LMS/Booking/TMĐT/Xep lich) va SaaS da vai tro (11 pha: domain-discovery -> bfd -> usecase -> erd-rdm-class -> sequence -> ui -> ui-prototype -> repo-architecture -> sprint-plan -> test-verify -> release-defense). Khong dung cho web nho (quick-ship), AI/OCR/Auto Trade (ai-eval-lab), hay script lat vat (dev-core)."
---

# /ooad-sdlc — Quy Trình Làm Đồ Án & Hệ Thống Nghiệp Vụ Chuẩn 0 → 100

Bộ quy trình **Spec-Driven Development (SDD) + Full OOAD SDLC + Shift-Left Security** (100% Polyglot, tổ chức dạng module Progressive Disclosure — chỉ nạp **đúng 1 file `references/<pha>.md`** mỗi lần dùng).

> **Phạm vi:** Đồ án tốt nghiệp/môn học OOAD, Hệ thống quản lý nghiệp vụ đa vai trò, SaaS lớn.
> *(Website/tool nhỏ 1–5 màn → `quick-ship`; AI Auto Trade/OCR/Pipeline → `ai-eval-lab`; Code/Fix/Refactor lẻ → `dev-core`.)*

## Lộ Trình Tổng Thể (0 → 100)

```text
[Pha 0-1] domain-discovery   (search_web app thật → Deep Interview → Decision Lock → DAC_TA_NGHIEP_VU.md)
    ↓
[Pha 2a]  bfd                (BFD 2 cấp .mmd trong docs/diagrams/bfd/ — đường thẳng ---, tách mịn EBP)
    ↓
[Pha 2b]  usecase            (DAC_TA_USE_CASES.md & puml/UseCase_Overview + UC_PH*.puml khớp 100%)
    ↓
[Pha 3a]  erd-rdm-class      (Khớp 3 chiều: erd/ + rdm/ + class/, gồm StateMachines & Data Dict)
    ↓
[Pha 3b]  sequence           (100% 1-1 Sequence BCE .puml cho mọi UC chính, khớp Class & RDM)
    ↓
[Pha 3c]  ui                 (UI_SPEC.md SCR-xx gắn 100% UC + Wireflow.mmd + 4 trạng thái + WCAG 2.2)
    ↓
[Pha 3d]  ui-prototype       (Creative Interview + dữ liệu thật → Prototype tương tác khớp 100% UC/Seq/RDM)
    ↓
[Pha 4]   repo-architecture  (search_web LTS/Stack → Interview 7 Trục → ADRs + Repo + API Contract + CI)
    ↓
[Pha 5]   sprint-plan        (Team/Solo → Plan W#-Tn / S#-xx có Test Deliverables + Security Tags [Sec: ...])
    ↓
[Pha 6]   ──► Soft Hook `dev-core` (feature-build | test-code + Video UI | fast-fix | refactor | git-flow)
    ↓
[Pha 7]   test-verify        (TEST_INVENTORY Rollup → Video_Test_Plan 10-20 clip + CI Shards + Security Hunt + UAT)
    ↓
[Pha 8]   release-defense    (Deploy LTS + Rollback + Perimeter Check + Chương 7/PDF/Video/Vấn đáp)
```

## Usage & Danh Sách References

| Pha | Lệnh | File chi tiết (CHỈ đọc đúng 1 file) | Đầu ra chính trong repo |
|---|---|---|---|
| 0–1 | `/ooad-sdlc domain-discovery` | [references/domain-discovery.md](references/domain-discovery.md) | `docs/DAC_TA_NGHIEP_VU.md` |
| 2a | `/ooad-sdlc bfd` | [references/bfd.md](references/bfd.md) | `docs/diagrams/bfd/BFD_*.mmd` |
| 2b | `/ooad-sdlc usecase` | [references/usecase.md](references/usecase.md) | `docs/diagrams/usecases/DAC_TA_USE_CASES.md`, `puml/*.puml` |
| 3a | `/ooad-sdlc erd-rdm-class` | [references/erd-rdm-class.md](references/erd-rdm-class.md) | `docs/diagrams/{erd,rdm,class}/...` (khớp 3 chiều) |
| 3b | `/ooad-sdlc sequence` | [references/sequence.md](references/sequence.md) | `docs/diagrams/sequences/SEQUENCE_INDEX.md`, `PH*/seq_*.puml` |
| 3c | `/ooad-sdlc ui` | [references/ui.md](references/ui.md) | `docs/diagrams/ui-spec/{UI_SPEC.md,Wireflow.mmd}` |
| 3d | `/ooad-sdlc ui-prototype` | [references/ui-prototype.md](references/ui-prototype.md) | `prototype/` (React/HTML + `PROTOTYPE_NOTES.md`) hoặc Figma |
| 4 | `/ooad-sdlc repo-architecture` | [references/repo-architecture.md](references/repo-architecture.md) | `docs/ADRs.md`, `docs/API_CONTRACT.md`, `SETUP.md`, repo + CI |
| 5 | `/ooad-sdlc sprint-plan` | [references/sprint-plan.md](references/sprint-plan.md) | `docs/plans/Plan_WeekN.md` / `Solo_Plan_SprintN.md` (+ Test & Sec tags) |
| 6 | *Triển khai code* | *Soft Hook `dev-core` (hoặc tự code sạch Core/Shell + Test + Video)* | Code + Unit/Int/E2E + Video Evidence |
| 7 | `/ooad-sdlc test-verify` | [references/test-verify.md](references/test-verify.md) | `TEST_INVENTORY.md`, `Video_Test_Plan.md`, `V01..VN`, CI Shards, UAT |
| 8 | `/ooad-sdlc release-defense` | [references/release-defense.md](references/release-defense.md) | `Plan_Release.md`, Rollback, Perimeter Check, Chương 7 & Vấn đáp |
| — | `/ooad-sdlc audit` | *(Không đọc 11 file — quét trực tiếp repo)* | Báo cáo đang ở Pha mấy, Cross-Artifact Drift & bước kế tiếp |

## Quy Tắc Hiến Pháp & Soft Composable Hooks

1. **Phỏng vấn sâu & `Web Search First` (Cấm tự áp đặt):**
   - Trước khi sinh tài liệu/thiết kế ở pha còn điểm mở → gọi Soft Hook **`deep-clarify`** *(chế độ `full` cho Pha 0–1, 3d, 4; `targeted` cho các pha còn lại)*; nếu môi trường không có `deep-clarify` → tự chạy `search_web` và phỏng vấn đa vòng bằng `ask_question` tới khi 0 giả định ngầm + dừng tại **Decision Lock** *(chỉ bỏ qua khi user nói rõ `tự quyết giúp tôi / fast mode`)*.
2. **Soft Composable Hooks (Độc lập — Tối đa nạp thêm 1–2 skill/lượt):**
   - *Pha 6 (Code/Test/Fix/Refactor/Git):* Nếu có `dev-core` thì chuyển giao; nếu chạy độc lập thì code theo Vertical Slice + Pure Core/Shell + trần ≤ 250–300 dòng/file + Video Evidence cho UI.
   - *Pha 5–8 (Shift-Left Security):* Gắn tag `[Sec: ...]` ở Pha 5; Smoke Check ở Pha 6; nếu có `security-hunt` thì gọi ở Pha 7–8 (Active Hunt + Perimeter Check); nếu không có thì tự chạy kiểm tra IDOR/RBAC/Mass Assignment/CORS/Headers/`.env`.
   - *Pha 3d & Render Sơ đồ:* Tận dụng `frontend-design`, `archify` hoặc `figma-*` khi môi trường có sẵn.
3. **Linh hoạt Dài hạn:** Mọi bảng công nghệ/mô hình trong `references/` chỉ là khung tham khảo — tự thích ứng bài toán thực tế, cấm khóa cứng tên hãng AI hay version cũ.
4. **Quy ước Sơ đồ:**
   - **UML → PlantUML (`.puml`):** Use Case, Class Diagram, Sequence BCE.
   - **Phi-UML / Dữ liệu / Luồng → Mermaid (`.mmd`):** BFD (dùng `---`), ERD, State Machine, RDM 3NF, Wireflow.
5. **Spec-First Delta Update & Gate:** Đổi yêu cầu giữa chừng → sửa `docs/` trước rồi mới sửa code & test. Bắt buộc dừng chờ duyệt (`Accept`) sau Pha 0–5, 7 và `release-defense`.
