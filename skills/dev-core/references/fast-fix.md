# DEBUG & SỬA LỖI NHANH 4 BƯỚC (`fast-fix`)

> **Mục tiêu:** Diệt bug tận gốc (**Root Cause**) theo kỷ luật kỹ thuật 4 bước thực chiến — **cấm tuyệt đối đoán mò (Shotgun Debugging)**, diff ngắn nhất, kiểm tra hết mọi caller liên quan, không đẻ ra lỗi hồi quy và **không ép sửa `README.md`** cho các bản fix nhỏ.

---

## Nguyên tắc sắt trước khi chạm code
1. **Không tái hiện được = Chưa hiểu lỗi:** Không sửa code theo cảm tính khi chưa thấy bằng chứng cụ thể.
2. **Sửa 1 lần tại gốc, không vá triệu chứng:** Cấm thêm `if (x == null) return;` bịt miệng lỗi mà không biết tại sao `x` lại bị `null`.
3. **Không trộn việc:** Bản `fast-fix` chỉ sửa đúng bug đang xử lý — không nhân tiện refactor lan man hay thêm tính năng mới.

---

## Bước 1 — Tái hiện & Khoanh vùng tối thiểu (Reproduce & Isolate)

1. **Thu thập dữ liệu tái hiện:** Đọc chính xác thông báo lỗi, input/payload, vai trò đang đăng nhập, môi trường (local/staging/prod) và các bước thao tác.
   - Nếu thiếu thông tin sống còn (không biết lỗi ở FE hay BE, thiếu input/bước tái hiện, hoặc có nhiều hướng xử lý ảnh hưởng nghiệp vụ), gọi **`ask_question`** hỏi gọn đúng trọng tâm rồi mới sửa.
   - Nếu gặp thông báo lỗi lạ của framework/SDK/phiên bản mới → gọi **`search_web`** tra cứu nguyên nhân & bản vá chính thức thay vì đoán mò.
2. **Tạo Minimal Reproduction (Tái hiện tối thiểu):**
   - Rút gọn vấn đề về 1 lệnh `curl`, 1 test case nhỏ, hoặc 1 chuỗi click ngắn nhất tái hiện được lỗi **ổn định (deterministic)**.
3. **Nếu là lỗi Regression ("hôm qua còn chạy, hôm nay vỡ") → Dùng `git bisect` (Binary Search lịch sử commit):**
   ```bash
   # Cách thủ công: tìm commit gây vỡ trong O(log N) bước
   git bisect start
   git bisect bad                 # Commit hiện tại đang lỗi
   git bisect good <commit-chay>  # Commit gần nhất biết chắc còn chạy
   # Test ở mỗi bước rồi gõ `git bisect good` hoặc `git bisect bad`
   git bisect reset               # Kết thúc và quay về nhánh ban đầu

   # Cách tự động hóa với 1 lệnh test tái hiện (cực nhanh, mọi stack):
   git bisect start HEAD <commit-chay>
   git bisect run <lenh-test-tai-hien>   # VD: pytest tests/test_bug.py | npm test -- bug.spec.ts | go test ./...
   ```

---

## Bước 2 — Đọc Bằng chứng, Truy vết Xuyên tầng & Kiểm tra Caller

### 2.1. Thu thập bằng chứng thật (Evidence First)
- **Frontend / Trình duyệt:** Kiểm tra DevTools **Console** (lỗi JS/hydration/unhandled promise) + **Network** (Request URL, Method, Payload, Status `4xx/5xx`, Response JSON & Header `X-Request-Id` / `traceId`). Nếu debug live trên trình duyệt, tận dụng `chrome-devtools` MCP.
- **Backend / API / Worker:** Đọc thẳng **Stack Trace** (từ khung trên cùng thuộc code dự án — bỏ qua khung framework bên dưới), query SQL thực thi, và log tại thời điểm request.
- **Correlation xuyên tầng (FE → BE → DB):** Lấy `traceId` / `requestId` từ Network response của FE → `rg` tìm đúng chuỗi đó trong log BE để đối chiếu chính xác request bị lỗi, không đoán nhầm sang request khác.
- **Phân tầng nhanh (Layer Isolation):**
  - Payload gửi đi đã sai ngay từ Network tab → Lỗi ở **Frontend / Form / Serialization**.
  - Payload đúng, BE trả `4xx/5xx` hoặc dữ liệu sai → Lỗi ở **Backend / Validation / Service / Query**.
  - BE trả JSON đúng nhưng UI hiển thị sai/không cập nhật → Lỗi ở **FE State / Cache Invalidation / Rendering**.

### 2.2. Quét toàn bộ Caller (`graphify-first.md`)
- Lỗi nằm gọn trong 1–2 file → dùng `rg -n "<ten_ham>"` hoặc `Select-String` để tìm **mọi caller** gọi hàm/biến sắp sửa.
- Lỗi xuyên nhiều module/event/contract → dùng `graphify query "<câu hỏi về caller/luồng>" --budget 1500`.
- Hiểu rõ xem sửa chỗ này có làm vỡ hành vi kỳ vọng của caller khác không.

### 2.3. Chốt giả thuyết Root Cause (Bắt buộc 1–2 câu)
Viết rõ nguyên nhân gốc rễ trong **1–2 câu** trước khi sửa (VD: *"Hàm `calculateDiscount()` chia trực tiếp cho `itemCount` khi giỏ trống nên sinh `Infinity` / `ZeroDivisionError`; ngoài màn Checkout còn được gọi bởi `PreviewOrderService`."*).

### 2.4. Bảng Chẩn đoán Nhanh 8 Lớp Bug Kinh điển (Đa Ngôn Ngữ)
| Lớp Bug | Triệu chứng nhận diện | Điểm soi đầu tiên |
|---|---|---|
| **1. Race Condition / Lost Update** | Âm kho, trùng mã, ghi đè số dư khi 2 người bấm cùng lúc | Thiếu `FOR UPDATE` / atomic `UPDATE ... WHERE` / `UNIQUE` index |
| **2. Deadlock DB** | Request treo 5–30s rồi nổ `deadlock detected` dưới tải | Khóa nhiều row chưa sort ID tăng dần, hoặc giữ DB tx quá lâu |
| **3. Lệch Múi giờ / Off-by-one** | Lệch 7 giờ, đơn vừa tạo đã hết hạn, tính sai 1 ngày | Trộn `local time` của server với `UTC` trong DB/client |
| **4. Sai số Tiền tệ** | Lệch `0.01` hoặc `1đ` khi cộng/nhân tỷ lệ | Dùng `float`/`double` hoặc 2 chỗ làm tròn khác quy tắc |
| **5. N+1 Query / Nghẽn Pool** | Danh sách 50 dòng chậm vài giây, `Timeout` DB pool | Query DB trong vòng lặp `for`, hoặc gọi HTTP ngoài bên trong tx |
| **6. CORS / Cookie / Auth 401-403 ảo** | Postman chạy ngon nhưng trình duyệt báo lỗi mạng/CORS | Header `Access-Control-Allow-Origin`, Preflight `OPTIONS`, `SameSite`/`Secure` |
| **7. UTF-8 / CRLF / OS Path** | Vỡ dấu tiếng Việt trên Windows, `\r` gãy script Linux, sai `\` vs `/` | Chuẩn UTF-8 (no BOM), `path.join`, `.gitattributes` |
| **8. Stale Cache / Double Submit** | Sửa xong phải F5 mới thấy, bấm nhanh sinh 2 bản ghi | Thiếu `invalidateQueries` sau mutation, thiếu disable nút + `Idempotency-Key` |

*(Công cụ soi sâu theo stack khi cần: `EXPLAIN (ANALYZE, BUFFERS)` SQL; `go test -race` / `pprof` Go; `py-spy` Python; `-fsanitize=address,undefined` C/C++; `RUST_BACKTRACE=1` Rust; `dotnet-counters` .NET; `jstack` Java).*

---

## Bước 3 — Sửa tối thiểu tại gốc (Minimal Root-Cause Fix)

- **Sửa 1 chỗ duy nhất tại nguồn gốc chia sẻ** (tránh copy-paste bản vá ở 3–4 caller khác nhau).
- **Bảo toàn nguyên vẹn:** Giữ đúng validation, kiểm tra quyền (RBAC/IDOR), error handling, transaction/lock và comment tiếng Việt hiện có quanh vùng sửa.
- **Tối giản diff:**
  - Sửa file trực tiếp bằng tool; trong chat chỉ trả về **diff ngắn gọn** các dòng thay đổi (tuyệt đối không in lại cả file).
  - **Không sửa `README.md`** và không chạy `graphify update .` trừ khi bản fix buộc phải thêm/xóa file hoặc đổi chữ ký hàm công khai.

---

## Bước 4 — Gọi `test-code`, Khóa Lỗi & Xuất Video Bằng Chứng (Verify, Lock-In & Video Proof)

> **Bắt buộc:** Sau khi sửa xong nguyên nhân gốc, **nạp và chạy quy trình [`references/test-code.md`](test-code.md)** để kiểm chứng toàn diện và xuất bằng chứng thật.

1. **Chứng minh Đỏ → Xanh:** Chạy lại chính xác **Minimal Reproduction** ở Bước 1 để xác nhận lỗi đã biến mất hoàn toàn.
2. **Kiểm tra hồi quy cục bộ:** Chạy build/type-check/lint và bộ test gần nhất của mọi caller đã quét ở Bước 2 để chắc chắn không làm gãy tính năng lân cận.
3. **Khóa lỗi bằng Regression Test (theo `ponytail.md`):**
   - Nếu bug thuộc dạng **logic phức tạp, tính tiền, phân quyền/IDOR, state machine, race condition, parser, hoặc edge case dễ tái phát** → bắt buộc để lại **1 unit/integration/E2E test** (fail trước fix, pass sau fix) đúng quy ước thư mục để Pha 7 gom lại.
   - Nếu là lỗi bảo mật (từ `security-hunt` / `UAT_BUG_LOG.md`) → chạy lại đúng PoC/Security Smoke Check để xác nhận đã vá triệt để.
4. **Xuất Video Bằng Chứng (Smart Video Evidence — Bắt buộc):**
   - **Bug có UI / Fullstack Web:** Bắt buộc quay video thật bằng **Playwright** (`recordVideo`) hoặc **Chrome DevTools MCP** (`screencast_start`/`stop`) thể hiện luồng thao tác tái hiện trước đây giờ đã chạy trơn tru (0 lỗi Console/Network 5xx), lưu tại `tests/evidence/videos/fix/<YYYYMMDD>_fix_<slug>.<webm|mp4>`.
   - **Bug thuần Backend API / CLI / Pipeline:** Xuất kết quả test tự động Pass + trace/log vào `tests/evidence/reports/<YYYYMMDD>_fix_<slug>.log` (hoặc `.html`).

---

## Mẫu báo cáo `fast-fix` gọn (6 dòng)

```markdown
- **Root Cause:** <1–2 câu nêu đúng nguyên nhân gốc & bằng chứng từ log/stack trace>
- **Thay đổi:** <link file + diff ngắn gọn>
- **Caller đã kiểm tra:** <danh sách caller liên quan đã rà soát>
- **Kiểm chứng (`test-code`):** <lệnh build/test đã chạy và kết quả Pass thực tế; regression test đã thêm>
- **Video / Bằng chứng:** <link file trong tests/evidence/videos/fix/... hoặc tests/evidence/reports/...>
- **Chưa kiểm tra / Rủi ro:** <1–2 dòng trung thực theo ponytail.md>
```
