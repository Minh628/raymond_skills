---
name: raymond-brain
description: "Bo nho ngoai & ban giao ca (Obsidian Raymond_Brain) chuan Context Engineering 2026 (4 tang L0->L1->L1.5->L2, Verify-on-Load/End, Default-FAIL, Dead-ends, Auto-Dream, doc lap moi du an va AI/IDE). Dung cho 4 lenh: load, end, save note, archive."
---

# /raymond-brain — Giao Thức Bàn Giao Ca & Trí Nhớ Ngoài (Độc Lập Mọi Dự Án)

- **Vault đa OS:** `~/Desktop/Raymond_Brain` (Windows: `%USERPROFILE%/Desktop/Raymond_Brain`). Cấm hardcode đường dẫn máy cá nhân vào Vault hay dự án.
- **Triết lý "Nhân viên thay ca":** Mỗi phiên chat là 1 kỹ sư mới nhận ca; Context Window là **RAM đắt đỏ**, Vault là **Ổ đĩa chuẩn hóa**.
- **Luật Non-Inferable Only:** Trong `STATE.md`, chỉ ghi những gì AI không thể suy ra nhanh từ cây thư mục (lệnh build/test đặc thù, bất biến, quyết định đã loại bỏ, ngõ cụt đã thử sai, và điểm vào `L1.5` cấp symbol/slice).
- **Chủ động chống Context Rot (Compaction Trigger):** Khi phiên code dài chạm ~30–40% context hoặc chuyển sang phân hệ lớn mới → chủ động gợi ý người dùng chạy `end` để mở phiên mới sạch tinh rồi `load`.

---

## 1. Ngân Sách Token & Quy Chuẩn 4 Tầng (`Progressive Disclosure`)

| Tầng | Nguồn dữ liệu | Trần đọc / ghi | Khi nào được mở |
|---|---|---|---|
| **L0 — Bản đồ** | `INDEX.md` | `<= 60 dòng` | Khi `load`, `end` hoặc `archive`. |
| **L1 — Biên bản Ca** | `01-Projects/<TenDuAn>/STATE.md` | Mục tiêu `80–150 dòng` (trần `<= 200 dòng`) | Khi `load` / `end`. Đọc khối **`0. Biên bản Bàn giao Ca`** đầu tiên. |
| **L1.5 — Điểm vào Symbol/Slice** | Đúng tệp + symbol/`rg` ghi trong `Ca sau PHẢI đọc trước` | `<= 150 dòng/tệp` | Chỉ mở khi bắt đầu làm việc; cấm đọc lan sang phân hệ khác (*Zero Cross-Pollination*). |
| **L2 — Lịch sử & Tri thức** | `WorkLog/`, `Brainstorm/`, `Report/`, `02-Knowledge/`, `03-Archive/` | Chỉ đọc đúng 1 tệp/lát cắt khớp `rg` | **CẤM tự động đọc khi `load`**. Chỉ mở khi tra lịch sử cũ hoặc kiến thức dùng chung. |

---

## 2. Lệnh 1 — Nhận Ca (`load [<TenDuAn>]` / `load brain`)

1. **Đọc `L0 → L1`:** Đọc `INDEX.md` xác định `<TenDuAn>`, `workspace`, `STATE.md`. Nếu chưa rõ dự án đích → liệt kê dự án đang hoạt động (1 dòng/dự án) và **hỏi xác nhận** trước khi đọc L1. Sau đó đọc `STATE.md` (trọng tâm khối `0. Biên bản Bàn giao Ca`, Bất biến lõi, Gotchas, Bản đồ Nguồn chân lý).
2. **Đối chiếu Hiện trường (`Shift Check`):** Nếu workspace tồn tại, chạy đúng 1 lệnh ngắn trỏ thẳng `<workspace>`:
   `git -C <workspace> status -s; git -C <workspace> log -n 5 --oneline` *(nếu chưa có Git thì liệt kê thư mục đầu ra hiện hành)* để đối chiếu `HEAD` thực tế với `STATE.md` (phát hiện commit/sửa đổi chưa chạy `end`).
3. **Nạp `L1.5` theo Intent (Độc lập mọi quy trình / track):**
   - Nếu chỉ gõ `load <TenDuAn>` (chưa giao việc ngay) → **DỪNG ở L1 + Shift Check**, chỉ hiển thị sẵn danh sách `L1.5` sẽ đọc trong `Shift Brief`.
   - Nếu giao ngay tác vụ cụ thể:
     1. **Ưu tiên số 1:** Mở đúng 1–4 mục trong `Ca sau PHẢI đọc trước (L1.5)` (`<= 150 dòng/tệp` bằng `rg`/`Select-String`; nếu ngoài `L1.5` và repo có `graphify-out/`, chạy `graphify query "<tác vụ>" --budget 1500`).
     2. **Dự phòng (nếu `L1.5` trống):** Đọc đúng tệp đầu tiên tương ứng trong **`Bản đồ Nguồn chân lý`** của `STATE.md` (VD: `MINI_SPEC.md`, `PIPELINE_SPEC.md`, `Plan_WeekN.md`, `README.md` — không khóa cứng tên track/skill nào).
4. **Trả về `Shift Brief` gọn (6–8 dòng — CẤM in cả `STATE.md`):**
   - **Dự án & Quy trình:** `<TenDuAn>` (`<track | general>`) — Workspace: `<path>`
   - **Hiện trường (`Shift Check`):** `<phase>` | `Khớp Git` *(hoặc cảnh báo 1 dòng nếu lệch)*
   - **Ca trước & Kiểm chứng:** `<việc xong>` | `Verified: <PASS / CHƯA TEST / FAIL>`
   - **Ngõ cụt cần né / Gotcha nóng:** `<Dead-end + 1–2 lưu ý lõi>`
   - **Việc đầu tiên + DoD:** `<1 mục tiêu #1>` → **Xong khi:** `<tiêu chí>`
   - **Sẽ đọc ngay (`L1.5`):** `<1–4 mục: file [symbol/rg] — đọc để làm gì>`

---

## 3. Lệnh 2 — Giao Ca & Dọn Trí Nhớ (`end [<TenDuAn>]` / `end the session`)

1. **Khóa dự án & Verify đĩa:** Đối chiếu `<TenDuAn>` với `INDEX.md` (cấm đoán mù theo CWD). Chạy `git -C <workspace> status -s; git -C <workspace> log -n 3 --oneline` để lấy `HEAD: <short-hash>` thật (chống Context Poisoning). Nếu dự án mới chưa có trong `01-Projects/`, khởi tạo từ `_Templates/Project-STATE.md` & `WorkLog-Daily.md`.
2. **Cập nhật `STATE.md` + `Auto-Dream`:**
   - Cập nhật frontmatter (`phase`, `updated: YYYY-MM-DD`, `status`, `workspace`).
   - Ghi đè khối `0. Biên bản Bàn giao Ca` (`<= 10 dòng`): `Đang ở (phase/branch/HEAD)`, `Ca trước đã làm + Verified` (luật **Default-FAIL**: chỉ ghi `PASS` kèm lệnh đã chạy thật trong ca), `Ngõ cụt đã thử`, `Việc đầu tiên + DoD`, **`Ca sau PHẢI đọc trước (L1.5)`** (1–4 mục theo cú pháp `` `<file>` [`<symbol/mục/rg>`] — `<để làm gì>` ``), `Blocker`.
   - **Bản đồ Nguồn chân lý:** Append-Only (chỉ cập nhật trạng thái `⬜→🔄→✅` và cộng dồn, cấm xóa link pha cũ).
   - **Auto-Dream Reconcile:** Xóa sạch câu cũ mâu thuẫn với quyết định mới; tỉa Gotchas > 30 ngày đã hết hạn; giữ trần `<= 150 dòng` (trần cứng `<= 200 dòng`, đẩy chi tiết sang `WorkLog/`/`Report/`).
3. **Nối `WorkLog/YYYY-MM-DD.md`:** Nối mục `## Phiên N` (`<= 20 dòng`: Đã làm & Verified, Tệp sửa, Quyết định/Ngõ cụt, Bàn giao). Cấm dán raw log/diff dài.
4. **Đồng bộ & Báo cáo chốt ca (3–5 dòng):** Cập nhật `INDEX.md` khi đổi pha/dự án mới; không chạy `graphify` trong Vault; in tóm tắt ngắn + hỏi 1 câu có muốn commit/push Git không (chỉ thực hiện khi đồng ý).

---

## 4. Lệnh 3 & 4 — `save note` & `archive`

- **`save note` / `end note`:** Lưu tri thức dùng chung vào `02-Knowledge/<ChuDe>/<ten-kebab-case>.md` (YAML frontmatter `type: knowledge-note`, `topic`, `tags`, `updated`, `index: "[[INDEX]]"`, cấu trúc **Vấn đề → Giải pháp/Pattern → Bẫy cần tránh**). **Cách ly tuyệt đối: KHÔNG chạm `01-Projects/` hay bảng dự án trong `INDEX.md`.**
- **`archive <TenDuAn>`:** Đặt `status: archived` + `completed: YYYY-MM-DD` trong `STATE.md` → chuyển `01-Projects/<TenDuAn>/` sang `03-Archive/<TenDuAn>/` → chuyển dòng tương ứng sang bảng Lưu trữ trong `INDEX.md`.

---

## 5. Delta Ripple & 6 Phản Mẫu Cấm

- **Delta Ripple:** Phát hiện lỗi ở Spec thượng nguồn → sửa Spec thượng nguồn trước → cập nhật xuôi dòng → sửa code → ghi 1 dòng vào `STATE.md`.
- **6 Phản mẫu CẤM:** (1) Nhồi raw schema/log/diff vào `STATE.md`; (2) Đọc tệp `> 150 dòng` thay vì `rg`; (3) Tự đọc `WorkLog/` khi `load`; (4) Ghi `Verified: PASS` khi chưa chạy lệnh thật (*Default-FAIL*); (5) Để lại câu cũ mâu thuẫn (*Auto-Dream*); (6) In nguyên `STATE.md` ra chat.
