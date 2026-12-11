# TÁI CẤU TRÚC CODE AN TOÀN (`refactor`)

> **Mục tiêu:** Dọn code smell, **phá God-file (> 300 dòng) & giải tán file `utils` ôm đồm** về chuẩn **Vertical Slice + Functional Core / Imperative Shell**, bảo toàn **100% hành vi (Zero-Behavior-Change)** và không trộn tính năng mới.

---

## 0. Nguyên Tắc Vàng & Tín Hiệu Cần Refactor

1. **Tách bạch hoàn toàn:** Chạy `git status -s` trước; nếu đang sửa dở tính năng khác thì nhắc commit sạch trước khi mở nhánh `refactor/<ten-module>`.
2. **Chỉ refactor khi có tín hiệu rõ ràng:**
   - **God-file / God-function:** File vượt **> 300 dòng** trộn nhiều trách nhiệm (VD `app.js` 800 dòng trộn DOM + State + Business Logic, `app.css` 1,000 dòng, `utils.js` 250+ dòng ôm đồm), hàm > 40–50 dòng hoặc lồng `if/else`/`for` > 3 tầng.
   - **Trộn I/O vào Logic:** Hàm tính toán/xếp lịch/chuyển trạng thái gọi trực tiếp DB/HTTP/DOM nên không thể viết unit test thuần túy.
   - **Lặp logic theo Rule of Three:** Copy-paste ≥ 3 chỗ có *cùng quy tắc thay đổi*.
   - **Vi phạm ranh giới module / Dead code:** Feature A import nội bộ Feature B; biến/export chết, magic string rải rác.
3. **Thứ tự ưu tiên:** **Xóa code chết > Tách Pure Core khỏi I/O > Tái sử dụng helper sẵn có > Tạo cấu trúc mới.** Cấm tạo `AbstractBaseFactoryManager` hay wrapper 1 dòng thừa.

---

## Bước 1 — Audit Smells, Quét Caller & Chốt Bảng Kế Hoạch

1. Quét caller bằng `rg -n` / `Select-String` (và `graphify affected` nếu repo có `graphify-out/`).
2. Tùy chọn chạy công cụ quét nhanh theo stack: `npx knip` (JS/TS), `vulture` / `ruff check` (Python), `golangci-lint` (Go), `cargo clippy` (Rust), `cppcheck` (C/C++).
3. Lập **Bảng Đề xuất Refactor (tối đa 5–8 điểm giá trị cao nhất):**
   | # | Vị trí (`file:line`) | Code Smell | Kỹ thuật xử lý (tách Core/Slice/Xóa) | Caller bị ảnh hưởng |
   |---|---|---|---|---|
4. **Cổng duyệt:** Refactor ≥ 2 file, tách God-file, hoặc đổi chữ ký công khai → **dừng chờ người dùng duyệt (`Accept`)** bảng trên trước khi sửa. Refactor cục bộ nhỏ trong 1 file → làm thẳng.

---

## Bước 2 — Dựng Lưới An Toàn (Safety Net)

> **Refactor không có test = viết lại bằng niềm tin.**
- Chạy bộ test hiện có xác nhận 100% xanh trước khi sửa dòng đầu tiên.
- Nếu vùng code cũ chưa có test → viết nhanh **1–3 Characterization Tests (Golden Master)** khóa cứng đầu vào tiêu biểu + edge case → đầu ra/HTTP status/error code hiện tại rồi mới refactor.

---

## Bước 3 — 7 Kỹ Thuật Safe Refactoring Thực Chiến

Thực hiện từng bước nhỏ, chạy test sau mỗi bước:
1. **Split God-File by Vertical Slice:** Bẻ file khổng lồ (JS/TS/CSS/PS1/Py) thành `contracts` + `core/` (pure logic) + `shell/` hoặc `features/<slice>` (mỗi file ≤ 250–300 dòng).
2. **Extract Functional Core:** Bóc logic thuần túy ra khỏi handler/DOM/DB bằng cách truyền dữ liệu & `nowUtc` vào làm tham số.
3. **Guard Clauses (Early Return):** Đẩy điều kiện lỗi/biên lên đầu hàm để làm phẳng cây `if/else`.
4. **Extract Intent-Revealing Function:** Đặt tên hàm nói rõ nghiệp vụ (`assertOrderCanTransition`, `detectScheduleConflict`), 1 mức trừu tượng/hàm.
5. **Deduplicate theo Rule of Three:** Chỉ gộp 3+ đoạn cùng quy tắc nghiệp vụ; không thêm cờ boolean `isSpecialMode` gồng 2 nghiệp vụ khác nhau.
6. **Replace Magic Values & Module Boundary Cleanup:** Gom hằng số/enum về module sở hữu; rút hợp đồng dùng chung sang `contracts/`.
7. **Strangler Fig (cho legacy nặng):** Xây luồng mới song song ở rìa, đối chiếu kết quả giống hệt đường cũ rồi mới gỡ dần code cũ (cấm Big-Bang Rewrite).

**Bảo toàn bắt buộc:** Giữ nguyên 100% validation biên, RBAC/IDOR, error code, transaction/locking và comment tiếng Việt nghiệp vụ.

---

## Bước 4 — Kiểm Chứng Zero-Behavior-Change qua `test-code`

Nạp và chạy trực tiếp [`references/test-code.md`](test-code.md):
1. **Self-Review Diff:** Xác nhận 0 đổi HTTP status, JSON shape, side-effect order và không vô tình tạo thêm N+1 query.
2. **Chạy toàn bộ Build + Lint + Characterization/Regression Tests:** 100% xanh.
3. **Video Bằng Chứng (Theo ngưỡng UI):** Bắt buộc quay video khi refactor đụng **state / DOM / luồng tương tác UI** (0 lỗi Console/Network 5xx) → `tests/evidence/videos/refactor/<YYYYMMDD>_refactor_<slug>.<webm|mp4>` (refactor thuần cấu trúc CSS tĩnh nhỏ chỉ cần Build + kiểm tra trực quan / 0 lỗi Console). Thuần BE/CLI → `tests/evidence/reports/`.
4. **Đồng bộ có chọn lọc:** Chạy `graphify update .` (nếu repo dùng graphify) khi đổi tên/di chuyển file hoặc đổi chữ ký công khai.
5. Chốt **1–2 dòng cuối**: phạm vi đã verify, link bằng chứng, phần cố tình không đụng và rủi ro còn lại.
