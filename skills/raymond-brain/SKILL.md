---
name: raymond-brain
description: "Giao thức quản lý bộ nhớ ngoài Raymond_Brain (Obsidian) theo chuẩn Context Engineering & Shift Handoff cuối 2026 (4 tầng L0->L1->L1.5->L2, Verify-on-Load/End, Default-FAIL, Dead-ends, Auto-Dream Reconcile) cho 4 lệnh: load, end, save note, archive."
---

# /raymond-brain — Giao Thức Bàn Giao Ca & Trí Nhớ Ngoài (Chuẩn 2026)

- **Vault đa OS:** `~/Desktop/Raymond_Brain` (trên Windows tương đương `%USERPROFILE%/Desktop/Raymond_Brain`). Tuyệt đối **không hardcode đường dẫn máy cá nhân** vào bất kỳ tệp nào trong Vault hoặc dự án.
- **Triết lý vận hành ("Nhân viên thay ca"):** Coi mỗi phiên chat là **1 kỹ sư mới vào nhận ca**, Context Window là **RAM đắt đỏ**, Vault `Raymond_Brain` là **Ổ đĩa chuẩn hóa**.
- **Luật Non-Inferable Only (ETH Zurich 2026):** Trong `STATE.md`, **chỉ ghi những gì AI không thể tự suy ra nhanh từ cây thư mục** (lệnh build/test đặc thù, bất biến, quyết định đã loại bỏ, ngõ cụt đã thử sai, và điểm vào `L1.5` chính xác). Cấm viết mô tả chung chung dài dòng.

---

## 1. Ngân Sách Token & Quy Chuẩn 4 Tầng Đọc (`Progressive Disclosure`)

| Tầng | Nguồn dữ liệu | Trần đọc / ghi | Khi nào được phép mở |
|---|---|---|---|
| **L0 — Bản đồ** | `INDEX.md` | `<= 60 dòng` | Khi bắt đầu `load` hoặc chốt `end`/`archive`. |
| **L1 — Biên bản Ca** | `01-Projects/<TenDuAn>/STATE.md` | Mục tiêu `80–150 dòng` (trần cứng `<= 200 dòng`) | Khi nhận ca (`load`) hoặc giao ca (`end`). Đọc khối **`0. Biên bản Bàn giao Ca`** đầu tiên. |
| **L1.5 — Điểm vào Repo** | Đúng tệp + mục/hàm ghi trong `Ca sau PHẢI đọc trước` | `<= 150 dòng/tệp` qua `rg`/`Select-String` | Chỉ mở khi bắt đầu làm việc; cấm đọc lan sang phân hệ/domain khác (*Zero Cross-Pollination*). |
| **L2 — Lịch sử & Tri thức** | `WorkLog/`, `Brainstorm/`, `Infrastructure/`, `Report/`, `02-Knowledge/`, `03-Archive/` | Chỉ đọc đúng 1 tệp / lát cắt khớp `rg` | **CẤM tự động đọc khi `load`**. Chỉ mở khi người dùng hỏi lịch sử phiên cũ hoặc tra kiến thức dùng chung. |

---

## 2. Lệnh 1 — Nhận Ca (`load [<TenDuAn>]` / `load brain`)

Thực hiện tuần tự đúng **4 bước Nghi thức Nhận Ca** dưới đây:

### Bước 1 — Đọc Biên bản Bàn giao Ca (`L0 → L1`)
1. Đọc `INDEX.md` (**L0**) để xác định `<TenDuAn>`, `workspace` và đường dẫn `STATE.md`.
   - Nếu người dùng chỉ gõ `load` / `load brain` và workspace hiện tại không khớp rõ dự án nào trong `INDEX.md` → liệt kê danh sách dự án đang hoạt động (1 dòng/dự án) và **hỏi xác nhận** trước khi đọc L1.
2. Đọc `01-Projects/<TenDuAn>/STATE.md` (**L1**). Nắm ngay khối **`0. Biên bản Bàn giao Ca (Shift Handoff)`** ở đầu tệp (`Ca trước đã làm & Kiểm chứng`, `Ngõ cụt đã thử`, `Việc đầu tiên + DoD`, `Ca sau PHẢI đọc trước (L1.5)`), sau đó đọc **Bất biến lõi**, **Gotchas** và **Bản đồ Nguồn chân lý**.

### Bước 2 — Đối chiếu Hiện trường (`Shift Check` — Verify, Don't Blindly Trust)
- Nếu workspace cục bộ tồn tại trên máy hiện tại, chạy **đúng 1 lệnh ngắn** trỏ thẳng vào `<workspace>` (tránh check nhầm CWD nếu đang mở thư mục khác):
  - PowerShell / POSIX: `git -C <workspace> status -s; git -C <workspace> log -n 5 --oneline` *(nếu chưa init Git thì liệt kê nhanh thư mục đầu ra của pha hiện hành)*.
- **Mục tiêu:** Đối chiếu `HEAD` thực tế với `HEAD: <short-hash>` ghi trong `STATE.md` + danh sách tệp chưa commit để phát hiện ngay cả tệp sửa mới lẫn commit mới mà ca trước quên chạy `end`. Không chạy test nặng, không quét cả repo.

### Bước 3 — Nạp Điểm vào theo Intent (`L1.5 Scoped Context` — Zero Cross-Pollination)
- Nếu người dùng **chỉ gõ `load <TenDuAn>`** (chưa giao việc ngay): **DỪNG ở L1 + Shift Check**, chưa mở tệp trong repo — nhưng **phải hiển thị sẵn** danh sách `Ca sau PHẢI đọc trước (L1.5)` trong `Shift Brief` để người dùng thấy AI đã biết chính xác cần đọc gì.
- Nếu người dùng **giao ngay tác vụ cụ thể** (hoặc nói *"làm tiếp đi"*):
  1. **Ưu tiên số 1:** Mở đúng các tệp + mục/từ khóa `rg`/tên hàm trong **`Ca sau PHẢI đọc trước (L1.5)`** (`<= 150 dòng/tệp`, KHÔNG đọc nguyên tệp dài). Nếu tác vụ mới nằm ngoài danh sách `L1.5` và repo có `graphify-out/` (hoặc `>= 15` file code), chạy `graphify query "<tác vụ>" --budget 1500` trước khi mở file.
  2. **Dự phòng theo `track`** (chỉ khi danh sách `L1.5` trống hoặc người dùng chuyển sang tác vụ khác):
     - **`track: ooad-sdlc`:** Pha Thiết kế đọc tệp tổng hợp thượng nguồn liên quan + `rg` lát cắt `<= 150 dòng` trong `DAC_TA_USE_CASES.md`, `RDM.mmd`, `CLASS_SPEC.md`; Pha Plan/Code đọc đúng lát cắt gắn `[Refs: UC | SCR | RDM | Seq]` kết hợp `graphify-first.md`.
     - **`track: quick-ship`:** Đọc `docs/MINI_SPEC.md` (`<= 50 dòng`).
     - **`track: ai-eval-lab`:** Đọc `docs/PIPELINE_SPEC.md` + báo cáo eval gần nhất.
     - **`track: general`:** Đọc `README.md` hoặc tệp đầu tiên trong Bản đồ Nguồn chân lý.

### Bước 4 — Trả về `Shift Brief` siêu gọn (6–8 dòng)
**CẤM in lại toàn bộ nội dung `STATE.md` vào khung chat.** Trả lời đúng khung nhận ca sau:
- **Dự án & Track:** `<TenDuAn>` (`<track>`) — Workspace: `<path>`
- **Hiện trường (`Shift Check`):** `<phase>` | `Khớp Git/repo` *(hoặc cảnh báo 1 dòng nếu repo mới hơn `STATE.md`)*
- **Ca trước đã làm & Kiểm chứng:** `<việc xong>` | `Verified: <PASS / CHƯA TEST / FAIL>`
- **Ngõ cụt cần né / Lưu ý lõi:** `<Dead-end nếu có + 1–2 Guardrail/Gotcha nóng>`
- **Việc đầu tiên + DoD:** `<1 mục tiêu ưu tiên số 1>` → **Xong khi:** `<tiêu chí>`
- **Sẽ đọc ngay khi bắt đầu (L1.5):** `<đích danh 1–4 tệp [mục/rg/hàm] — đọc để làm gì>`

---

## 3. Lệnh 2 — Giao Ca & Dọn Trí Nhớ (`end [<TenDuAn>]` / `end the session`)

Dùng vào cuối phiên làm việc **hoặc khi context đạt ~30–40% / trước khi `/clear` hoặc `/compact`** để mở phiên mới sạch tinh mà không mất mạch. Không dùng cho chat hỏi lặt vặt ngoài dự án.

### Bước 1 — Khóa đúng dự án & Đối chiếu Sự thật trên Đĩa
1. Đối chiếu tên dự án đích với `INDEX.md` và cuộc hội thoại. **KHÔNG tự đoán mù theo workspace đang mở** — nếu lệch tên hoặc chưa rõ dự án đích, **hỏi xác nhận** trước khi ghi.
2. **Verify trước khi viết (Chống Context Poisoning):** Chạy **1 lệnh ngắn** `git -C <workspace> status -s; git -C <workspace> log -n 3 --oneline` để lấy `HEAD: <short-hash>` và đối chiếu tệp thực sự đã sửa/commit, tuyệt đối không viết biên bản giao ca theo "trí nhớ miệng".
3. **Auto-Init dự án mới:** Nếu `<TenDuAn>` chưa có trong `01-Projects/`, tạo từ `_Templates/Project-STATE.md` và `_Templates/WorkLog-Daily.md`, chỉ giữ đúng 1 bảng `track` và **xóa sạch bảng của các Track khác**.

### Bước 2 — Cập nhật `01-Projects/<TenDuAn>/STATE.md` (Biên bản Ca + Auto-Dream)
1. **Cập nhật YAML Frontmatter:** `phase`, `updated: YYYY-MM-DD`, `status`, `workspace`.
2. **Ghi đè khối `0. Biên bản Bàn giao Ca (Shift Handoff)` (<= 10 dòng đầu tệp):**
   - `Đang ở:` pha / nhánh / `HEAD: <short-hash>` + tình trạng Git thực tế (`clean` hay số tệp chưa commit).
   - `Ca trước đã làm & Kiểm chứng:` tóm tắt 1–2 dòng đầu việc xong + **`Verified:`** theo luật **Default-FAIL** (chỉ ghi `PASS` kèm lệnh nếu thực sự đã chạy trong ca; nếu chưa test bắt buộc ghi `CHƯA TEST`; nếu còn lỗi ghi rõ `FAIL: ...`).
   - `Ngõ cụt đã thử (Cấm lặp lại):` ghi ngắn hướng/cách sửa đã thử nhưng thất bại + lý do (ghi `Không có` nếu không gặp) để ca sau không lặp vết xe đổ.
   - `Việc đầu tiên ca sau làm + DoD:` chọn đúng **1 việc ưu tiên số 1** + điều kiện xác nhận hoàn thành rõ ràng.
   - `Ca sau PHẢI đọc trước (L1.5):` **BẮT BUỘC ghi 1–4 mục theo cú pháp** `` `<file>` [`<mục/rg/tên hàm>`] — `<đọc để làm gì>` `` (VD: `` `docs/diagrams/usecases/DAC_TA_USE_CASES.md` [rg: `UC2.*`] — lấy tiền/hậu điều kiện để vẽ ERD ``).
   - `Đang chờ / Blocker:` Gate chờ duyệt, lỗi chặn, hoặc danh sách ngắn việc kế tiếp `[ ]`.
3. **Bản đồ Nguồn chân lý (Append-Only — CHỈ CỘNG DỒN, CẤM XÓA):**
   - Chỉ cập nhật trạng thái (`⬜ → 🔄 → ✅`) hoặc cộng dồn tệp đầu ra mới. **TUYỆT ĐỐI không xóa đường dẫn các pha trước.**
4. **Hợp nhất & Dọn mâu thuẫn (`Auto-Dream` / Self-Pruning):**
   - **Xóa sạch câu cũ mâu thuẫn** với quyết định mới (không để 2 dòng đá nhau trong `STATE.md`).
   - Tỉa Gotchas > 30 ngày hoặc lỗi đã sửa xong; nén mỗi ý `<= 1 dòng` (chỉ giữ thông tin *Non-Inferable*).
   - Đếm số dòng `STATE.md`: nếu `> 150 dòng` phải chuyển chi tiết sang `WorkLog/`/`Report/`; **trần cứng tuyệt đối `<= 200 dòng`**.

### Bước 3 — Nối nhật ký `01-Projects/<TenDuAn>/WorkLog/YYYY-MM-DD.md`
- Nếu chưa có tệp hôm nay, tạo mới theo `_Templates/WorkLog-Daily.md` với YAML Properties chuẩn Obsidian (`up`, `index` nằm trong frontmatter).
- Nối thêm mục `## Phiên N` ở cuối tệp, giới hạn **`<= 20 dòng/phiên`**: *Đã làm & Verified*, *Tệp tạo/sửa*, *Quyết định / Ngõ cụt*, *Bàn giao ca sau*. **Cấm dán raw terminal log hoặc diff dài.**

### Bước 4 — Đồng bộ `INDEX.md`, Báo cáo Bàn giao & Hỏi Push Git
- **Tài liệu sâu (nếu có):** Lưu vào `Brainstorm/`, `Infrastructure/`, `Report/` và nối 1 `[[wikilink]]` trong `STATE.md`.
- **`INDEX.md`:** Chỉ sửa khi thêm dự án mới hoặc đổi pha/trạng thái lớn.
- **Graphify:** **KHÔNG** dựng hay chạy `graphify` trong Vault `Raymond_Brain`. Với repo dự án có `graphify-out/`, Global Git Hook (`~/.git-hooks`) tự rebuild AST nền khi commit; chỉ chạy `graphify update .` thủ công nếu có đổi cấu trúc/chữ ký mà giữ lại chưa commit.
- **Báo cáo chốt ca (3–5 dòng) & Hỏi Push Git:** In tóm tắt ngắn cho người dùng thấy ngay **(a)** đã ghi nhận làm xong gì & trạng thái `Verified`, **(b)** ca sau sẽ tự đọc tệp/mục nào (`L1.5`), rồi hỏi 1 câu ngắn có muốn commit/push Git không (repo dự án và/hoặc Vault `Raymond_Brain`); chỉ thực hiện khi đồng ý.

---

## 4. Lệnh 3 — Lưu Tri Thức Dùng Chung (`save note` / `end note`)

- Dùng cho chat hỏi đáp kỹ thuật, pattern, kinh nghiệm debug dùng chung nhiều dự án.
- **Cách ly tuyệt đối:** **KHÔNG chạm `01-Projects/` hay bảng dự án trong `INDEX.md`.**
- Lưu tại `02-Knowledge/<ChuDe>/<ten-ghi-chu-kebab-case>.md` với YAML frontmatter chuẩn Obsidian (`type: knowledge-note`, `topic`, `tags`, `updated`, `index: "[[INDEX]]"`), viết thẳng: **Vấn đề → Giải pháp / Pattern → Bẫy cần tránh**.

---

## 5. Lệnh 4 — Lưu Trữ Dự Án Đã Hoàn Thành (`archive <TenDuAn>`)

1. Cập nhật lần cuối `01-Projects/<TenDuAn>/STATE.md`: đặt `status: archived`, thêm `completed: YYYY-MM-DD`, ghi rõ trạng thái đã đóng trong `Biên bản Bàn giao Ca`.
2. Di chuyển thư mục từ `01-Projects/<TenDuAn>/` sang `03-Archive/<TenDuAn>/`.
3. Chuyển dòng tương ứng trong `INDEX.md` sang bảng **Dự án đã hoàn thành & Lưu trữ (`03-Archive/`)** và cập nhật liên kết sang `03-Archive/<TenDuAn>/STATE.md`.

---

## 6. Quay Lui Thác Nước (`Delta Ripple`) & 6 Phản Mẫu Cấm Làm

- **Delta Ripple:** Khi pha sau phát hiện sai sót ở Spec thượng nguồn → sửa tệp nguồn chân lý thượng nguồn trước → cập nhật xuôi dòng các pha bị ảnh hưởng → sửa code → ghi 1 dòng lý do vào `STATE.md`.
- **6 Phản mẫu CẤM làm:**
  1. CẤM nhồi raw schema, Use Case dài, JSON, bảng Sprint Plan dài hay stack trace vào `STATE.md`.
  2. CẤM đọc trọn tệp `> 150 dòng` khi chỉ cần 1 mục; luôn dùng `rg`/`Select-String` + lát cắt `<= 150 dòng`.
  3. CẤM tự đọc `WorkLog/` khi `load`.
  4. CẤM tự ghi `Verified: PASS` khi chưa thực sự chạy lệnh kiểm chứng trong ca (*Default-FAIL*).
  5. CẤM để lại câu cũ mâu thuẫn trong `STATE.md` sau khi đổi quyết định (*Auto-Dream Reconcile*).
  6. CẤM in lại nguyên `STATE.md` ra chat (chỉ in `Shift Brief` 6–8 dòng khi `load` và báo cáo 3–5 dòng khi `end`).

---

## 7. Xác Nhận Thực Thi Bắt Buộc

Sau khi hoàn thành mọi tác vụ sử dụng skill này (`load`, `end`, `save note`, `archive`), BẮT BUỘC in chính xác dòng sau ở cuối câu trả lời:
`ĐÃ XONG RULE GLOBAL [raymond-brain] ĐẠI CA MINH`
