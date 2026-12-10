# TÁI CẤU TRÚC CODE AN TOÀN (`refactor`)

> **Mục tiêu:** Dọn dẹp mã nguồn cuối mỗi Sprint (hoặc trên nhánh riêng) để code sạch, dễ đọc, giảm lặp và đúng ranh giới kiến trúc, nhưng **bảo toàn 100% hành vi nghiệp vụ (Zero-Behavior-Change)** và **tuyệt đối không trộn lẫn với tính năng mới**.

---

## 0. Nguyên tắc vàng trước khi Refactor

1. **Tách bạch hoàn toàn với Feature/Bugfix:**
   - Chạy `git status -s` trước tiên. Nếu working tree còn dang dở tính năng khác → nhắc commit bản đang chạy xanh trước rồi mới tách nhánh riêng `refactor/<ten-module>`.
2. **Chỉ refactor khi có tín hiệu rõ ràng (Code Smells — không dọn vì sở thích cá nhân):**
   - Hàm/component dài quá **~40–50 dòng** hoặc lồng `if/else`/`try`/`for` quá **3 tầng** (*Arrow Anti-pattern*).
   - Logic bị **copy-paste từ 3 chỗ trở lên** có *cùng quy tắc thay đổi* (**Rule of Three** — không gộp sớm khi mới lặp 2 chỗ nếu hai nghiệp vụ có thể rẽ nhánh sau này).
   - Tên biến/hàm mơ hồ (`data1`, `temp`, `handleStuff`), magic string/number rải rác, dead code, import thừa, hoặc biến/hàm không còn caller.
   - **Vi phạm ranh giới module:** Feature A import thẳng file nội bộ hoặc chọc thẳng bảng DB của Feature B thay vì đi qua `contracts/` / shared kernel.
3. **Không đẻ thêm lớp thừa (`ponytail.md`):** Thứ tự ưu tiên tuyệt đối là **Xóa code chết > Tách/tái sử dụng helper sẵn có > Viết cấu trúc mới**. Cấm nhân danh refactor để tự tạo `AbstractBaseFactoryManager`, wrapper 1 dòng hay lớp trừu tượng chỉ có 1 implementation.

---

## 1. Bước 1 — Audit Smells & Khoanh vùng Ảnh hưởng (`ponytail-review`)

1. **Quét code & caller theo `graphify-first.md`:**
   - Đọc file/module mục tiêu và tìm toàn bộ caller bằng `rg -n` / `Select-String` (hoặc `graphify query "<module/symbol>" --budget 1500` nếu trải rộng nhiều file).
   - Nếu phạm vi là cả PR hoặc toàn repo, kết hợp phương pháp kiểm tra của skill **`ponytail-review`** / **`ponytail-audit`**.

### 1.1. Công cụ Quét Dead Code & Độ phức tạp Tự động theo Ngôn ngữ (tùy chọn chạy nhanh)
- **JS/TS:** `npx knip` (file/export/dependency chết), ESLint `complexity`.
- **Python:** `vulture` (dead code), `ruff check` (rule `C901` McCabe complexity).
- **Go:** `deadcode`, `gocyclo` / `gocognit` trong `golangci-lint`.
- **Rust:** `cargo clippy` (`dead_code`, `cognitive_complexity`), `cargo udeps`.
- **Java/Kotlin:** `PMD` / `SpotBugs` / `detekt`. | **C#/.NET:** Roslyn Analyzers (`IDE0051`/`CA1812`). | **C/C++:** `cppcheck --enable=unusedFunction,style`, `clang-tidy`.

2. **Lập Bảng Đề xuất Dọn dẹp** (tối đa **5–8 điểm** giá trị cao nhất — ưu tiên điểm giảm độ phức tạp/rủi ro lớn nhất):

   | # | Vị trí (`file:line`) | Vấn đề (Code Smell) | Kỹ thuật xử lý | Caller bị ảnh hưởng |
   |---|---|---|---|---|
   | 1 | `...` | Hàm 95 dòng, lồng 4 tầng `if` | Guard Clauses + Extract helper | `CallerA`, `CallerB` |
   | 2 | `...` | 3 chỗ lặp logic kiểm tra quyền | Gộp vào policy/guard dùng chung | 3 handler/service |

3. **Cổng duyệt & Làm rõ (Gate):**
   - **Refactor vừa/lớn** (từ 2 file trở lên, đổi chữ ký hàm công khai, có nhiều phương án kiến trúc, hoặc thay đổi cấu trúc thư mục) → Gọi **`ask_question`** khi có đánh đổi cấu trúc và **Dừng chờ người dùng duyệt (`Accept`)** bảng trên trước khi động code.
   - **Refactor nhỏ** (dọn vài dòng cục bộ trong 1 file, không đổi chữ ký) → Thực thi luôn.

---

## 2. Bước 2 — Dựng Lưới An toàn (Safety Net) trước khi Sửa

> **Quy tắc:** Refactor mã không có test = viết lại bằng niềm tin.

- **Nếu module đã có bộ test tự động:** Chạy trước 1 lượt để xác nhận **mọi test đều đang xanh** trước khi sửa dòng đầu tiên.
- **Nếu vùng code cũ (legacy/hot path) chưa có test:** Viết nhanh **1–3 Characterization Tests (Golden Master Tests)** khóa cứng hành vi *hiện tại* (với bộ Input tiêu biểu + edge case → khẳng định Output / HTTP Status / Error Code chính xác như cũ) rồi mới bắt đầu refactor.

---

## 3. Bước 3 — 6 Kỹ thuật Safe Refactoring Thực chiến (Đa ngôn ngữ)

Thực hiện từng bước nhỏ, gọn, kiểm chứng liên tục giữa các bước:

1. **Guard Clauses (Early Return):** Đẩy toàn bộ điều kiện lỗi/biên lên đầu hàm để return/throw sớm → làm phẳng cây `if/else` nhiều tầng, giữ luồng chính thẳng hàng dễ đọc.
2. **Extract Function / Query / Hook:** Tách khối logic dài thành hàm nhỏ có **1 mức trừu tượng duy nhất** và đặt tên nói rõ ý định nghiệp vụ (VD: `assertOrderCanTransition()`, `computeProratedFee()`).
3. **Deduplicate theo Rule of Three:** Chỉ gộp 3+ đoạn lặp khi chúng phản ánh *cùng 1 quy tắc nghiệp vụ*. Đảm bảo helper mới không phải nhận thêm cờ boolean kiểu `isSpecialCaseMode` để gồng cho 2 nghiệp vụ khác nhau.
4. **Replace Magic Values:** Gom các chuỗi/số trạng thái, role, mã lỗi lặp lại về hằng số/enum tập trung sẵn có của module.
5. **Module Boundary Cleanup:** Gỡ import chéo trái phép giữa các phân hệ; trích kiểu/hợp đồng dùng chung ra `contracts/` hoặc `shared/`.
6. **Strangler Fig (Khi tháo gỡ module phình to/legacy nặng):** Tuyệt đối không "đập đi xây lại 1 lần" (*Big-Bang Rewrite*). Xây luồng xử lý mới song song ở rìa, chuyển dần từng endpoint/route sang đường mới, đối chiếu kết quả giống hệt đường cũ rồi mới xóa dần code cũ.

**Ràng buộc bảo toàn bắt buộc khi sửa:**
- Giữ nguyên 100% validation đầu vào, kiểm tra quyền (RBAC/IDOR), error code, transaction/locking và **comment tiếng Việt** cho các quy tắc nghiệp vụ quan trọng.
- Trong chat chỉ báo tóm tắt + **diff ngắn gọn** (không in lại toàn bộ file).

---

## 4. Bước 4 — Gọi `test-code`, Kiểm Chứng Zero-Behavior-Change & Video Bằng Chứng

> **Bắt buộc:** Sau khi hoàn tất refactor, **nạp và chạy quy trình [`references/test-code.md`](test-code.md)** để khóa chặt **0% thay đổi hành vi** và xuất bằng chứng thật.

1. **Soát lại Diff:** Chạy `git diff --stat` và đọc nhanh diff để đảm bảo không vô tình làm đổi:
   - HTTP Status Code / Error Code / JSON Payload shape.
   - Side effects (thứ tự ghi DB, gửi event, invalidate cache).
   - Hiệu năng truy vấn (đặc biệt: kiểm tra xem tách hàm có vô tình tạo vòng lặp gọi DB **N+1** mới không).
2. **Chạy lại toàn bộ Build + Lint + Test qua `test-code`:** Chạy đủ Characterization tests, unit/integration, Security Smoke Check (nếu chạm vùng quyền/tiền) và Playwright/Chrome E2E cho các luồng liên quan. 100% test phải xanh nguyên vẹn.
3. **Xuất Video Bằng Chứng (Smart Video Evidence — Bắt buộc):**
   - **Refactor chạm UI / Fullstack Web:** Bắt buộc quay video thật bằng **Playwright** (`recordVideo`) hoặc **Chrome DevTools MCP** (`screencast_start`/`stop`) chạy xuyên suốt luồng chính của màn hình liên quan (0 lỗi Console/Network 5xx), lưu tại `tests/evidence/videos/refactor/<YYYYMMDD>_refactor_<slug>.<webm|mp4>`.
   - **Refactor thuần Backend / Core / CLI:** Xuất kết quả test xanh toàn bộ Characterization & Regression Tests vào `tests/evidence/reports/<YYYYMMDD>_refactor_<slug>.log` (hoặc `.html`).
4. **Đồng bộ có chọn lọc:**
   - Chỉ chạy `graphify update .` nếu có đổi tên/di chuyển file, đổi cấu trúc thư mục, hoặc đổi chữ ký hàm/class công khai.
   - Chỉ cập nhật `README.md` / `docs/API_CONTRACT.md` nếu cấu trúc thư mục hoặc đường dẫn công khai bị thay đổi.
5. **Chốt 1–2 dòng cuối theo `ponytail.md`:** Nêu rõ phạm vi đã verify, link file video/report bằng chứng, những phần cố tình không đụng tới và rủi ro còn lại (nếu có).
