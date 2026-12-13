# DEBUG & SỬA LỖI 4 BƯỚC (`fast-fix`)

> Diệt bug tại **Root Cause** — cấm Shotgun Debugging, cấm vá triệu chứng (`if (x==null) return;`), không trộn feature/refactor.

## Bước 1 — Tái Hiện & Khoanh Vùng (Reproduce & Isolate)
> **Pre-Flight (`deep-clarify` `light`):** Ưu tiên kích hoạt skill `/deep-clarify` chế độ **`light`** tập trung làm rõ: triệu chứng lỗi, payload/role tái hiện, môi trường OS & hành vi kỳ vọng (hoặc lỗi SDK/framework mới). *(Fallback: nếu môi trường không có skill `/deep-clarify`, tự chạy `search_web` khi chạm sản phẩm/công nghệ/AI/CVE mới + hỏi đa vòng bằng `ask_question` kèm `(Recommended)` tới khi 0 điểm mù → khóa Decision Lock inline; chỉ bỏ qua khi user nói rõ `fast mode / tự quyết`.)*

1. Thu thập lỗi, payload, role, môi trường, bước thao tác từ ngữ cảnh có sẵn hoặc Pre-Flight trên.
2. Rút về **Minimal Reproduction** deterministic (1 test case / `curl` / chuỗi thao tác ngắn).
3. Regression ("hôm qua chạy, hôm nay vỡ") → `git bisect start HEAD <good>` → `git bisect run <cmd>` → `git bisect reset`.

## Bước 2 — Truy Vết, Quét Caller & Chốt Root Cause
1. **Cô lập tầng:** FE/Browser (Console + Network + `traceId`) | BE/Worker (khung trên cùng của Stack Trace + `rg` `traceId` + SQL) | JSON đúng mà UI sai (FE State/Cache/Render).
2. **Quét caller:** `rg -n "<symbol>"` (+ `graphify affected "<symbol>"` nếu có `graphify-out/`).
3. **8 lớp bug kinh điển:** Race/Lost Update (thiếu `FOR UPDATE`/atomic `UPDATE`/`UNIQUE`) | Deadlock (khóa không sort ID, giữ tx lâu) | Lệch `UTC` / off-by-one | `float` tiền tệ | N+1 / gọi HTTP trong DB tx | CORS/Cookie `SameSite` (`401/403` ảo) | UTF-8 BOM/CRLF/OS path | Stale cache / double-submit.
4. **Chốt Root Cause (1–2 câu rõ)** trước khi sửa.

## Bước 3 — Sửa Tối Thiểu Tại Gốc
- Sửa **1 chỗ duy nhất** tại nguồn chia sẻ (ưu tiên Pure Core). Bảo toàn validation biên, RBAC/IDOR, error code, lock và comment tiếng Việt nghiệp vụ.
- Self-Review Diff: không vượt phạm vi bug, không gãy caller.

## Bước 4 — Kiểm Chứng (`references/test-code.md`) & Báo Cáo (6 Dòng)
1. Chạy lại Minimal Reproduction xác nhận Đỏ → Xanh.
2. Thêm **≥ 1 Regression Test** khóa vĩnh viễn cho bug logic/tiền/quyền/state/race/parser.
3. **Video Evidence (theo ngưỡng UI):** Bug hành vi/tương tác UI → quay video vào `tests/evidence/videos/fix/<YYYYMMDD>_fix_<slug>.<webm|mp4>` (sửa copy/CSS tĩnh nhỏ miễn video); BE/CLI → `tests/evidence/reports/`.
4. **Báo cáo 6 dòng:** Root Cause | Thay đổi (link + diff ngắn) | Caller đã kiểm | Kiểm chứng (`test-code` + regression test) | Bằng chứng (`tests/evidence/...`) | Chưa kiểm / Rủi ro (1–2 dòng).
