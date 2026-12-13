# PHA 2b: SƠ ĐỒ & ĐẶC TẢ USE CASE CHI TIẾT (`usecase`)

> Chuyển hóa **1-1 tuyệt đối** từ `DAC_TA_NGHIEP_VU.md` + `docs/diagrams/bfd/` thành **`docs/diagrams/usecases/DAC_TA_USE_CASES.md`** (đủ 100% UC chính `UCk.y` + phụ lục UC hỗ trợ `UCk.y.z`) và **`docs/diagrams/usecases/puml/`** (`UseCase_Overview.puml` + `UC_PH1..PHn_*.puml`) khớp 100% số lượng mã UC.

## 0. Đầu Vào, Luật Khóa 3 Chiều & Pre-Flight Gate
1. Đọc `docs/DAC_TA_NGHIEP_VU.md` (Mục 3, 4, 6, 7, 8) và `docs/diagrams/bfd/BFD_*.mmd`.
2. **Khóa 1-1 (Độ lệch = 0):** `PH1..PHn` khớp Pha 1/BFD; mỗi nút lá `k.y` trên BFD ánh xạ 1-1 sang `UCk.y`; tập mã `UCk.y` + `UCk.y.z` trong `docs/diagrams/usecases/DAC_TA_USE_CASES.md` **khớp 100%** với oval trên `docs/diagrams/usecases/puml/UC_PH*.puml`. **100% Stack-Agnostic** (cấm API/SQL/UI script).
3. **Pre-Flight (`deep-clarify` `targeted`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`targeted`** tập trung làm rõ: phân quyền chi tiết theo role, mức tách `«include»`/`«extend»`, ngoại lệ & ngưỡng nghiệp vụ còn mở. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*
4. **Template 1-shot (Progressive Disclosure):** **BẮT BUỘC mở đọc `references/templates/usecase-template.md` ngay sau khi đã khóa Decision Lock** để dùng đúng mẫu PlantUML & 10 trường `UC1.2` *(KHÔNG đọc file template này ở bước phỏng vấn)*.

## 1. Tách Mịn Chuẩn EBP (Cockburn + GearGo)
- **Phân hệ `PHk`** (Cloud/Kite) → **Use Case chính `UCk.y`** (Sea Level — *Coffee Break Test*: 1 tác nhân đạt 1 mục tiêu giá trị độc lập; cấm gộp *Đăng nhập & Đăng xuất* hay mega-CRUD) → **Use Case hỗ trợ `UCk.y.z`** (Fish Level — bước lặp/mở rộng có điều kiện, đặt trong `### Phụ lục: Các Use Case hỗ trợ Phân hệ k`, không nâng ngang UC chính).

## 2. Sơ Đồ PlantUML (`docs/diagrams/usecases/puml/` — Cấm Mermaid)
- Gồm `UseCase_Overview.puml` (Mức 1: Actor & `PH1..PHn`) và `UC_PH1..PHn_<TenNgan>.puml` (Mức 2: đủ `UCk.y` + `UCk.y.z`).
- **Ký hiệu UML bắt buộc:**
  - Association (cả Actor chính lẫn `<<system>>`): **CHỈ dùng `--`** (**CẤM `-->`/`<--`**).
  - `<<include>>`: `UC_Chinh ..> UC_Include : <<include>>`.
  - `<<extend>>`: **`UC_MoRong ..> UC_Goc : <<extend>>`** (hoặc `UC_Goc <.. UC_MoRong` — ngược chiều `include`!).
  - Kế thừa Actor: `Con --|> Cha`.
- Style đồng nhất: `@startuml...@enduml`, `skinparam shadowing false`, `left to right direction`, `title` ghi nguồn `DAC_TA_USE_CASES.md`.

## 3. Đặc Tả Chi Tiết (`docs/diagrams/usecases/DAC_TA_USE_CASES.md`)
- **Đầu file:** Header + **Tổng kiểm (Audit Counter)** (`N` phân hệ, `M = K chính + H hỗ trợ` khớp 100% `.puml`) + **Ma trận Truy vết** (`PHk | BFD | Mã UC | Loại | Tác nhân | File .puml | INV-xx`).
- **Mỗi phân hệ (`## PHÂN HỆ k (PHk): ...`):** Đủ `### UCk.y` rồi tới `### Phụ lục: Các Use Case hỗ trợ Phân hệ k` (`### UCk.y.z`).
- **10 trường bắt buộc cho MỌI UC:** `Use Case ID` | `Tên` | `Cấp độ` (Sea/Fish) | `Tác nhân` | `Tóm tắt` | `Tiền điều kiện` | `Dòng sự kiện chính` (đánh số) | `Dòng sự kiện phụ` (phân cấp `2.1.` → `2.1.1.`, **0 boilerplate copy-paste kể cả với `UCk.y.z`**) | `Hậu điều kiện` (**2 vế:** Thành công vs *Minimal Guarantee* khi thất bại) | `Quy tắc liên quan (`INV-xx`/`NFR`) & Quan hệ UML` (`«extend»` ghi rõ `EPk.y-<TEN>`) + **Acceptance Criteria (Gherkin Declarative)** *(UC hỗ trợ chỉ cần 1 scenario nếu gắn `INV-xx`/bảo mật)*.
- *(Hệ thống Phi-Web/CLI/AI: Actor là CLI/Cron/FS/API ngoài; Gherkin kiểm trên `Input Fixture → Output/Exit Code`.)*

## 4. Viết Cuốn Chiếu & Quality Gate
1. Viết cuốn chiếu **2 phân hệ/lượt** để giữ độ sâu đồng đều 100%.
2. **Chạy lệnh kiểm đếm tự động (Parity = 0):**
   - [ ] Tập mã `### UC...` trong `DAC_TA_USE_CASES.md` == **100%** tập oval trên `puml/UC_PH*.puml`.
   - [ ] 0 dòng association dùng `-->`/`<--` trong `puml/*.puml`; `<<include>>`, `<<extend>>`, `--|>` đúng chuẩn.
   - [ ] Tách mịn EBP, 0 boilerplate ngoại lệ, đủ Hậu điều kiện 2 vế, Gherkin, Ma trận Truy vết & 100% Stack-Agnostic.
- **DỪNG chờ `Accept`** → chuyển sang `/ooad-sdlc erd-rdm-class`.
