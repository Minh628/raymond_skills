# PHA 3d: VIBE PROTOTYPE GIAO DIỆN TƯƠNG TÁC (`ui-prototype`)

> Biến bộ đặc tả giấy thành **Prototype bấm tương tác thật, thẩm mỹ độc bản (chống AI Slop)** tại **`prototype/`** (hoặc **Figma**) **TRƯỚC** Pha 4 (`repo-architecture`). *(Pure CLI/Engine bỏ qua Pha 3d → đi thẳng Pha 4).*

## 0. Nạp Thượng Nguồn Chọn Lọc
- Đọc đầy đủ: `docs/diagrams/ui-spec/UI_SPEC.md`, `docs/diagrams/ui-spec/Wireflow.mmd`, `docs/diagrams/erd/STATE_MACHINES.md`.
- Tra chọn lọc (`rg`): `docs/DAC_TA_NGHIEP_VU.md` (công thức tiền/thuế/ship), `docs/diagrams/usecases/DAC_TA_USE_CASES.md`, `docs/diagrams/rdm/RDM.mmd`, `docs/diagrams/class/CLASS_SPEC.md`, `docs/diagrams/sequences/SEQUENCE_INDEX.md` để đúng 100% tên trường, trạng thái, công thức & RBAC.
- *(Soft Hooks)* Dùng `frontend-design` (nếu có) cho thẩm mỹ sâu; dùng `figma-use` + `figma-generate-design` nếu user chọn Figma.

## 1. Bước 1 — Creative Interview & Decision Lock
> **Pre-Flight (`deep-clarify` `full`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`full`** tập trung làm rõ: hình thức prototype (`prototype/` hay Figma), Brand Vibe (2–3 hướng đối lập đúng ngành), tên thương hiệu, 1–2 Signature Moments, phạm vi màn hình (`SCR-01..SCR-n` + `SCR-403`) & Studio Bar. *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khảo sát UI/UX ngành thật + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock và DỪNG chờ `Accept`; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

Khảo sát UI/UX ngành thật trước, rồi chốt đủ 4 quyết định:
1. **Hình thức:** React/Vite/Tailwind (`prototype/`), HTML/CSS/JS độc lập (`prototype/`), hoặc Figma.
2. **Brand Vibe:** Đề xuất 2–3 hướng thẩm mỹ đối lập rõ ràng đúng chất liệu ngành (màu, light/dark, typography) — cấm kiểu "hiện đại tối giản" chung chung.
3. **Tên thương hiệu & 1–2 Signature Moments** gắn đặc thù đề tài.
4. **Phạm vi màn hình** (`SCR-01..SCR-n` + `SCR-403`) & Studio Bar.
5. **Decision Lock:** Tóm tắt Design Brief → **DỪNG chờ `Accept`** *(trừ `fast mode`)*.

## 2. Bước 2 — Dữ Liệu Thật & 2-Pass Anti-AI-Slop
1. **`search_web` thu thập dữ liệu ngành thật 100%** (tên thật, giá sát thị trường, nội dung tự nhiên) đặt vào `data/fixtures.*` — **CẤM** Lorem Ipsum / *"Sản phẩm A"* / *"User 1"*.
2. **2-Pass Review:** Lượt 1 chốt 4–6 hex + cặp font hỗ trợ tiếng Việt mượt; Lượt 2 tự cắt thẳng tay card bo giống nhau đổ bóng mờ, gradient tím/xanh vô nghĩa, eyebrow ALL-CAPS, fade-up lặp mọi section.

## 3. Bước 3 — Dựng Prototype Khớp 100% Nghiệp Vụ (`prototype/`)
- **Tương tác thật trên state cục bộ:** Tìm kiếm, lọc đa chiều, công thức đúng `DAC_TA_NGHIEP_VU.md`, chống double-submit, chuyển trạng thái khớp `STATE_MACHINES.md`, ghi Audit Log cho thao tác nhạy cảm.
- **Prototype Studio Bar (thu gọn được):** Chuyển nhanh Vai trò (test được `SCR-403`), bật thử 4 trạng thái (`Loading`/`Empty`/`Error`/`Success`), mục lục nhảy nhanh `SCR-xx` gắn `PHk` & `UCk.y`.
- **Code sạch & WCAG 2.2 AA:** Tách CSS (`tokens`/`base`/component) & `data/fixtures.*`, trần **`≤ 250–300 dòng/file`** (0 God-file), cấm `innerHTML` nối dữ liệu động; tiền `tabular-nums`, giờ `UTC+7`, badge `Màu + Icon + Nhãn`, responsive Desktop/Mobile, `Esc` đóng modal, tương phản `≥ 4.5:1`.

## 4. Bước 4 — Kiểm Định & Cổng Duyệt
- Build 0 lỗi + mở kiểm trực quan trên trình duyệt thật (Desktop + Mobile: 0 vỡ layout/font tiếng Việt, bấm thông luồng lõi + 4 trạng thái + `SCR-403`).
- Ghi **`prototype/PROTOTYPE_NOTES.md`** (`<= 40 dòng`): lệnh chạy 1 bước, Design Tokens đã chốt & lưu ý trải nghiệm cho Pha 4–5.
- **DỪNG chờ người dùng trải nghiệm & `Accept`** → chuyển sang `/ooad-sdlc repo-architecture`.
