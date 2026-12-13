# TÁI CẤU TRÚC AN TOÀN (`refactor`)

> Phá God-file (`> 300 dòng`), giải tán `utils` ôm đồm về **Vertical Slice + Pure Core/Shell**, đảm bảo **Zero-Behavior-Change**, không trộn feature mới.

## 0. Tín Hiệu & Thứ Tự Ưu Tiên
- Chạy `git status -s` trước; nếu đang làm dở feature khác → nhắc commit sạch rồi tách nhánh `refactor/<module>`.
- **Tín hiệu:** File `> 300 dòng` (trộn DOM/State/Logic hoặc `app.css` 1,000 dòng), hàm `> 40–50 dòng`, lồng `> 3` tầng, trộn I/O vào logic thuần, lặp `≥ 3` chỗ cùng quy tắc (Rule of Three), vi phạm ranh giới module, dead code.
- **Ưu tiên:** Xóa code chết > Tách Pure Core khỏi I/O > Tái dùng helper sẵn > Cấu trúc mới. Cấm wrapper 1 dòng / `AbstractBaseFactoryManager` thừa.

## Bước 1 — Audit Smells, Quét Caller & Cổng Duyệt
1. Quét caller bằng `rg -n` / `Select-String` (+ `graphify affected` nếu có `graphify-out/`); tùy chọn chạy `npx knip`/`vulture`/`ruff check`/`golangci-lint`/`cargo clippy`/`cppcheck`.
2. Lập **Bảng Đề xuất Refactor (5–8 điểm giá trị cao nhất)** theo Markdown Table:
   `| # | Vị trí (file:line) | Code Smell | Kỹ thuật xử lý (tách Core/Slice/Xóa) | Caller bị ảnh hưởng |`
3. **Gate:** Refactor `≥ 2` file, tách God-file, hoặc đổi chữ ký công khai → **dừng chờ `Accept`**. Cục bộ 1 file → làm thẳng.

## Bước 2 — Lưới An Toàn (Safety Net)
- Chạy test hiện có xác nhận 100% xanh. Thiếu test → viết **1–3 Characterization Tests (Golden Master)** khóa input/edge-case → output/HTTP status/error code hiện tại trước khi sửa.

## Bước 3 — 7 Kỹ Thuật Safe Refactoring (Từng Bước + Test Liên Tục)
1. **Split God-File by Vertical Slice:** `contracts` + `core/` + `shell/` (`≤ 250–300 dòng/file`).
2. **Extract Functional Core:** Truyền dữ liệu & `nowUtc` vào hàm thuần, bỏ I/O trực tiếp.
3. **Guard Clauses:** Early return làm phẳng `if/else`.
4. **Extract Intent-Revealing Function:** 1 mức trừu tượng/hàm, tên nói rõ nghiệp vụ (`assertOrderCanTransition`, `detectScheduleConflict`).
5. **Deduplicate (Rule of Three):** Không nhét cờ boolean `isSpecialMode` gồng 2 nghiệp vụ khác nhau.
6. **Magic Values & Boundary Cleanup:** Gom enum/hằng số về module sở hữu, rút contract chung ra `contracts/`.
7. **Strangler Fig (legacy nặng):** Dựng luồng mới song song, đối chiếu kết quả rồi mới gỡ cũ (cấm Big-Bang Rewrite).

*(Bảo toàn 100% validation biên, RBAC/IDOR, error code, locking và comment tiếng Việt nghiệp vụ.)*

## Bước 4 — Kiểm Chứng (`references/test-code.md`)
- Self-Review Diff: 0 đổi HTTP status, JSON shape, thứ tự side-effect, 0 phát sinh N+1.
- Chạy Build + Lint + Characterization/Regression Tests 100% xanh.
- **Video UI (theo ngưỡng):** Đụng state/DOM/tương tác UI → lưu `tests/evidence/videos/refactor/<YYYYMMDD>_refactor_<slug>.<webm|mp4>` (CSS tĩnh nhỏ miễn video); BE/CLI → `tests/evidence/reports/`.
- Chạy `graphify update .` (nếu repo dùng) khi đổi tên/di chuyển file hoặc đổi chữ ký công khai. Chốt 1–2 dòng phạm vi đã verify, phần bỏ qua & rủi ro.
