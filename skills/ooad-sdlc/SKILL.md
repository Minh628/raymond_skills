---
name: ooad-sdlc
description: "SDD & OOAD 0-100 cho do an/he thong nghiep vu lon, ERP/CRM/LMS/TMDT/SaaS (11 pha). Khong dung cho web nho (quick-ship) hay AI/OCR (ai-eval-lab)."
---

# /ooad-sdlc — Quy Trình OOAD & SDLC 0 → 100 (Polyglot)

> **Progressive Disclosure:** Chỉ nạp **đúng 1 file `references/<pha>.md`** mỗi lần dùng.
> **Template theo pha:** Chỉ được phép nạp thêm **đúng 1 file `references/templates/*.md`** **sau khi đã khóa Decision Lock** khi file pha yêu cầu (cấm đọc trước ở bước phỏng vấn).
> **Linh hoạt Dài hạn:** Mọi bảng công nghệ, thư viện, mô hình AI trong `references/` chỉ là khung tham khảo — cấm khóa cứng hãng AI hay version cũ; luôn đối chiếu qua `search_web` khi chạm công nghệ mới.
> *(Web 1–5 màn → `quick-ship`; AI/OCR/Bot → `ai-eval-lab`; Code/Fix/Refactor lẻ → `dev-core`.)*

## 1. Lộ Trình & References (11 Pha + Audit)

| Pha | Lệnh | Reference (CHỈ đọc 1 file) | Đầu ra chính |
|---|---|---|---|
| 0–1 | `/ooad-sdlc domain-discovery` | `references/domain-discovery.md` | `docs/DAC_TA_NGHIEP_VU.md` |
| 2a | `/ooad-sdlc bfd` | `references/bfd.md` | `docs/diagrams/bfd/BFD_*.mmd` |
| 2b | `/ooad-sdlc usecase` | `references/usecase.md` | `docs/diagrams/usecases/DAC_TA_USE_CASES.md`, `puml/*.puml` |
| 3a | `/ooad-sdlc erd-rdm-class` | `references/erd-rdm-class.md` | `docs/diagrams/{erd,rdm,class}/` (khớp 3 chiều) |
| 3b | `/ooad-sdlc sequence` | `references/sequence.md` | `docs/diagrams/sequences/SEQUENCE_INDEX.md`, `PH*/seq_*.puml` |
| 3c | `/ooad-sdlc ui` | `references/ui.md` | `docs/diagrams/ui-spec/{UI_SPEC.md,Wireflow.mmd}` |
| 3d | `/ooad-sdlc ui-prototype` | `references/ui-prototype.md` | `prototype/` + `PROTOTYPE_NOTES.md` (hoặc Figma) |
| 4 | `/ooad-sdlc repo-architecture` | `references/repo-architecture.md` | `docs/ADRs.md`, `docs/API_CONTRACT.md`, `SETUP.md`, CI |
| 5 | `/ooad-sdlc sprint-plan` | `references/sprint-plan.md` | `docs/plans/Plan_WeekN.md` / `Solo_Plan_SprintN.md` |
| 6 | *Code* | *Soft Hook `dev-core`* | Code Core/Shell + Unit/Int/E2E + Video UI |
| 7 | `/ooad-sdlc test-verify` | `references/test-verify.md` | `TEST_INVENTORY.md`, `Video_Test_Plan.md`, CI Shards, UAT |
| 8 | `/ooad-sdlc release-defense` | `references/release-defense.md` | `Plan_Release.md`, Rollback, Perimeter Check, Chương 7 & Vấn đáp |
| — | `/ooad-sdlc audit` | *(Quét repo trực tiếp)* | Trạng thái pha, Cross-Artifact Drift & bước kế tiếp |

## 2. Luật Hiến Pháp & Soft Hooks

1. **Pre-Flight (`deep-clarify` `full` / `targeted`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`full`** (Pha 0–1, 3d, 4) hoặc **`targeted`** (Pha 2a, 2b, 3a, 3b, 3c, 5, 7, 8) tập trung làm rõ điểm mở nghiệp vụ, kiến trúc, bảo mật & phạm vi của pha hiện tại. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*
2. **Soft Hooks (tối đa 1–2 skill/lượt):**
   - *Pha 6:* Chuyển giao `dev-core` (hoặc tự code Vertical Slice + Pure Core/Shell + ≤ 300 dòng/file + Video UI).
   - *Pha 5–8 Security:* Gắn `[Sec: ...]` ở Pha 5 → Smoke Check ở Pha 6 → gọi `security-hunt` ở Pha 7–8 (hoặc tự kiểm IDOR/RBAC/Mass Assignment/CORS/Headers/`.env`).
   - *Pha 3d & Sơ đồ:* Dùng `frontend-design` / `archify` / `figma-*` nếu có.
3. **Chuẩn sơ đồ:** **PlantUML (`.puml`)** cho Use Case, Class, Sequence BCE; **Mermaid (`.mmd`)** cho BFD (`---`), ERD, State Machine, RDM 3NF, Wireflow.
4. **Spec-First Delta & Gate:** Đổi yêu cầu → sửa `docs/` trước rồi mới sửa code/test. **BẮT BUỘC dừng chờ `Accept`** sau Pha 0–5, 7 và `release-defense`.
