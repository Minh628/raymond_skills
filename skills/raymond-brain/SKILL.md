---
name: raymond-brain
description: "Bo nho ngoai & ban giao ca v3.1 (Obsidian Raymond_Brain): 4 tang L0-L2, Shift Capsule giau ngu canh (Mach phien truoc, Exact Resume Point, Recent Symbols, Active Queue, In-Flight, Micro-Decisions), multi-repo, checkpoint giua ca & context-pack/end-prep/verify-end qua brain_ops.py. Dung cho: load, checkpoint, end, save note, archive."
---

# /raymond-brain — Bàn Giao Ca & Bộ Nhớ Ngoài v3.1 (Đa Dự Án / Đa Repo / Đa OS)

- **Vault:** `~/Desktop/Raymond_Brain` (Win: `%USERPROFILE%/Desktop/Raymond_Brain`). Cấm hardcode đường dẫn cá nhân.
- **Triết lý:** Context Window là **RAM**, Vault là **Ổ đĩa chuẩn hóa có độ phân giải cao**. Không nén quá tay đến mức ca mới bị "mất mạch" — ghi rõ **mạch tư duy, điểm nối code chính xác, symbol vừa tạo/đổi, quyết định nhỏ, ngõ cụt, lệnh đặc thù và điểm vào `L1.5`**, nhưng **không** dán raw schema/log/diff dài.
- **Script kiểm chứng & đóng gói đa OS (0 dep):** `<skill-dir>/scripts/brain_ops.py` (`shift-check`, `context-pack`, `end-prep`, `verify-end`, `self-test`).
- **Compaction Trigger:** Khi phiên làm việc chạm `~30–40%` context, sửa `≥ 5` file, xong 1 mốc lớn hoặc chuyển phân hệ → chủ động gợi ý chạy `checkpoint <TenDuAn>` (nếu còn làm tiếp) hoặc `end <TenDuAn>` rồi mở phiên mới sạch.

## 1. Ngân Sách 4 Tầng (`Progressive Disclosure`)

| Tầng | Nguồn | Trần | Quy tắc mở |
|---|---|---|---|
| **L0** | `INDEX.md` | `<= 60 dòng` | Mở khi `load`, `checkpoint`, `end`, `archive`. |
| **L1** | `01-Projects/<TenDuAn>/STATE.md` (+ `QUEUE.md` nếu > 10 mục) | `100–200 dòng` (trần cứng `<= 260`) | Đọc khối **`0. Shift Capsule`** (`20–35 dòng`) đầu tiên; đọc tiếp Bất biến & Gotchas. |
| **L1.5** | Đúng file + `symbol/rg/line-range` ở mục `L1.5` + **đúng 1 `Phiên cuối`** trong `WorkLog/` gần nhất | `<= 150 dòng/file` + `<= 30 dòng` WorkLog cuối | `brain_ops.py context-pack` tự trích `Phiên cuối`; mở code `L1.5` ngay khi bắt tay vào việc (*Zero Cross-Pollination*). |
| **L2** | `WorkLog/` cũ, `Brainstorm/`, `Report/`, `02-Knowledge/`, `03-Archive/` | Đúng 1 lát cắt khớp `rg` | **CẤM tự đọc lịch sử cũ khi `load`** (chỉ hiện danh sách `RELATED_KNOWLEDGE_NOTES` gợi ý để mở khi chạm vấn đề tương ứng). |

## 2. Lệnh 1 — Nhận Ca (`load [<TenDuAn>]` / `load brain`)

1. **L0 → Chốt dự án:** Đọc `INDEX.md` chốt `<TenDuAn>` & `workspace` (chưa rõ → liệt kê 1 dòng/dự án và hỏi xác nhận).
2. **Nạp Ngữ Cảnh 1 Lệnh (`context-pack` / `shift-check`):**
   - Chạy `python <skill-dir>/scripts/brain_ops.py context-pack --project <TenDuAn>` *(hoặc `shift-check` nếu đã đọc `STATE.md`)*.
   - Script tự động kiểm tra: `STATE.md`, Git thật của `workspace` chính **và `extra_workspaces`** (`branch`, `HEAD`, `dirty`, `diff --stat`, 3 commit gần nhất), kiểm `L1.5` tồn tại, trạng thái `graphify-out/`, `QUEUE.md` (nếu có), **trích đúng `Phiên cuối` của `WorkLog/` mới nhất**, và gợi ý `RELATED_KNOWLEDGE_NOTES` trong `02-Knowledge/`.
   - *(Fallback nếu thiếu Python/script → đọc trực tiếp `STATE.md`, tự trích block `## Phiên` cuối của file `WorkLog/` mới nhất và chạy `git -C <workspace> status -s; git -C <workspace> diff --stat; git -C <workspace> log -n 3 --oneline`.)*
3. **Nạp `L1.5` theo Intent:**
   - **Chỉ gõ `load <TenDuAn>`:** DỪNG ở `context-pack` + trả `Shift Brief`, liệt kê sẵn `L1.5` & hỏi xác nhận bước tiếp theo.
   - **Giao việc ngay (`load <TenDuAn> + yêu cầu`):** Mở ngay 1–5 mục liên quan trong `L1.5` (`<= 150 dòng/file`; nếu ngoài `L1.5` và `GRAPHIFY: READY`, chạy `graphify query "<tác vụ>" --budget 1500`) rồi vào việc luôn không cần hỏi lại!
4. **Trả `Shift Brief` (8–11 dòng — CẤM in nguyên `STATE.md`):**
   - **Dự án:** `<TenDuAn>` (`<track>`) — Workspace: `<path>` *(+ `extra_workspaces` nếu có)*
   - **Hiện trường:** `<phase>` | `Khớp Git` *(hoặc cảnh báo `DRIFT` / `dirty` + `diff --stat`)* | `Graphify: <READY/NONE>`
   - **Mạch phiên trước & Verified:** `<tóm tắt 1–2 câu rõ vừa làm gì ở đâu>` | `Verified: <PASS (lệnh + số) / CHƯA TEST / FAIL>`
   - **Exact Resume Point:** `<file [symbol/line] + hành động & lệnh đầu tiên>`
   - **Active Queue:** `<mục [/] đang làm + DoD>` → Kế tiếp: `<1–2 mục [ ]>`
   - **In-Flight & Recent Symbols:** `<file dở / giả thuyết debug + hàm/interface vừa tạo hoặc đổi>`
   - **Micro-Decisions & Ngõ cụt:** `<quyết định nhỏ vừa chốt + bẫy cấm lặp>`
   - **Sẽ đọc ngay (`L1.5`):** `<1–5 mục file [symbol/line]>` *(+ note `02-Knowledge/` liên quan nếu có)*

## 3. Lệnh 2 — Lưu Nhanh Giữa Ca (`checkpoint [<TenDuAn>]`)

Dùng giữa phiên dài khi vừa chốt mốc quan trọng hoặc sắp sửa lớn nhưng **chưa kết thúc phiên**:
1. Chạy `python <skill-dir>/scripts/brain_ops.py end-prep --project <TenDuAn>` lấy `HEAD`, `dirty`, `diff --stat` thật.
2. Cập nhật nhanh khối **`0. Shift Capsule`** trong `STATE.md` (`Đang ở`, `Mạch phiên trước`, `Verified`, `Exact Resume Point`, `Active Queue`, `In-Flight`, `Recent Symbols`, `Micro-Decisions`, `L1.5`) — **không** ghi thêm block `WorkLog/`.
3. Chạy `verify-end` xác nhận `PASS` → báo ngắn 2–3 dòng và tiếp tục làm việc.

## 4. Lệnh 3 — Giao Ca (`end [<TenDuAn>]` / `end the session`)

1. **Khóa dự án & Gom sự thật đĩa (`end-prep`):** Đối chiếu `INDEX.md` (cấm đoán mù theo CWD). Chạy `python <skill-dir>/scripts/brain_ops.py end-prep --project <TenDuAn>` lấy đúng `HEAD`, `dirty`, `diff --stat` (kể cả `extra_workspaces`) và số `## Phiên N` kế tiếp của `WorkLog/YYYY-MM-DD.md`. Dự án mới → khởi tạo từ `_Templates/`.
2. **Cập nhật `STATE.md` + `Auto-Dream`:**
   - Cập nhật frontmatter (`phase`, `updated: YYYY-MM-DD`, `status`, `workspace`, tùy chọn `extra_workspaces`, `knowledge_tags`).
   - Ghi đè **`0. Shift Capsule`** (`20–35 dòng`, giàu ngữ cảnh nối phiên) đủ 10 trường:
     - `Đang ở`: `<phase | branch | HEAD: <hash> | Git sạch/dirty>` *(ghi đủ `HEAD` cho cả `extra_workspaces`)*
     - `Mạch phiên trước`: 2–4 câu/gạch rõ vừa sửa gì ở file/hàm nào, vì sao chọn cách đó, tránh nói chung chung.
     - `Verified`: luật **Default-FAIL** — chỉ ghi `PASS (<lệnh thật + kết quả>)`, chưa chạy ghi `CHƯA TEST`, lỗi ghi `FAIL (<lỗi cụ thể>)`.
     - `Exact Resume Point`: đúng `<file>` [`<symbol/Lxx>`] + hành động đầu tiên + lệnh chạy/test đầu tiên ca sau cần gõ ngay.
     - `Active Queue`: 3–8 bước (`[x]`/`[/]`/`[ ]`, kèm **DoD** cho bước đang/sắp làm; chuyển `[x]` cũ sang `WorkLog/` khi > 8 dòng; dự án > 10 bước tách `QUEUE.md`).
     - `In-Flight`: file đang sửa dở (uncommitted), giả thuyết debug hiện tại, test nào đang fail (hoặc `Không có`).
     - `Recent Symbols / Interfaces`: hàm/class/endpoint/config vừa tạo hoặc vừa đổi chữ ký trong ca để ca mới dùng lại chuẩn xác.
     - `Micro-Decisions`: 2–6 quyết định nhỏ / sở thích người dùng vừa chốt trong ca để ca sau không hỏi lại hay đi ngược ý.
     - `Ngõ cụt (Cấm lặp)` & `Blocker`: hướng đã thử nhưng thất bại kèm lý do + vướng mắc hiện tại.
     - `Ca sau PHẢI đọc trước (L1.5)`: 1–5 mục `` `<file>` [`<symbol/rg/Lxx-Lyy>`] — `<mục đích>` ``.
   - **Nguồn chân lý:** Append-Only (`⬜→🔄→✅`, cấm xóa link cũ).
   - **Auto-Dream:** Xóa câu cũ mâu thuẫn; tỉa Gotchas > 30 ngày/đã fix; giữ `<= 200 dòng` (trần cứng `<= 260`).
3. **Nối `WorkLog/YYYY-MM-DD.md`:** Nối `## Phiên N` (`<= 25 dòng`: Xong & Verified, Tệp & Symbol chạm, Quyết định / Vì sao, Ngõ cụt, Bàn giao `Exact Resume Point` & `L1.5`; cấm dán raw log/diff dài).
4. **Verify & Báo cáo (3–5 dòng):** Cập nhật `INDEX.md` nếu đổi pha; chạy `python <skill-dir>/scripts/brain_ops.py verify-end --project <TenDuAn>` (phải `PASS`) *(fallback nếu thiếu Python/script → tự kiểm trần ≤ 260 dòng, đủ các trường bắt buộc của `Shift Capsule`, không ghi `Verified: PASS` trơn, không hardcode đường dẫn cá nhân & xác nhận mọi đường dẫn `L1.5` đều tồn tại)*; báo tóm tắt + hỏi có muốn commit/push Git không.

## 5. `save note`, `archive` & Kỷ Luật Bắt Buộc

- **`save note` / `end note`:** Ghi vào `02-Knowledge/<ChuDe>/<ten-kebab-case>.md` (`type: knowledge-note`, `topic`, `tags`, `updated`, `index: "[[INDEX]]"`, cấu trúc **Vấn đề → Giải pháp → Bẫy**). **KHÔNG chạm `01-Projects/` hay bảng dự án trong `INDEX.md`.**
- **`archive <TenDuAn>`:** Đặt `status: archived` + `completed: YYYY-MM-DD` → chuyển sang `03-Archive/<TenDuAn>/` → cập nhật `INDEX.md`.
- **Delta Ripple:** Sửa lỗi Spec thượng nguồn trước → cập nhật xuôi dòng → sửa code → ghi 1 dòng vào `STATE.md`.
- **6 Cấm:** (1) Nhồi raw schema/log/diff dài vào `STATE.md`; (2) Đọc file `> 150 dòng` thay vì `rg`/lát cắt; (3) Tự đọc hàng loạt `WorkLog/` cũ khi `load` (chỉ trích đúng 1 `Phiên cuối`); (4) Ghi `PASS` ảo thiếu lệnh kiểm chứng; (5) Để câu cũ mâu thuẫn; (6) In nguyên `STATE.md` ra chat.
