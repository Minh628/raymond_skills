# DEBUG & SỬA LỖI NHANH 4 BƯỚC (`fast-fix`)

> **Mục tiêu:** Diệt bug tận gốc (**Root Cause**) theo kỷ luật 4 bước thực chiến — **cấm đoán mò (Shotgun Debugging)**, diff ngắn nhất tại nguồn chia sẻ, kiểm tra hết caller, không trộn refactor/tính năng mới, và chứng minh bằng test + Video Evidence (nếu có UI).

---

## Nguyên tắc sắt trước khi chạm code
1. **Không tái hiện được = Chưa hiểu lỗi:** Không sửa mù khi chưa có bằng chứng tái hiện cụ thể.
2. **Sửa 1 lần tại gốc, không vá triệu chứng:** Cấm thêm `if (x == null) return;` che giấu lỗi mà không biết tại sao `x` bị `null`.
3. **Không trộn việc:** Chỉ sửa đúng bug hiện tại; không nhân tiện thêm tính năng hay sửa `README.md` cho bản fix nhỏ.

---

## Bước 1 — Tái Hiện & Khoanh Vùng Tối Thiểu (Reproduce & Isolate)

1. **Thu thập dữ liệu tái hiện:** Thông báo lỗi, input/payload, vai trò đăng nhập, môi trường và bước thao tác. Thiếu thông tin sống còn → hỏi gọn người dùng (Soft Hook `deep-clarify` nhẹ hoặc `ask_question`); gặp lỗi lạ của framework/SDK mới → gọi `search_web` kiểm tra bản vá chính thức.
2. **Tạo Minimal Reproduction:** Rút về 1 test case nhỏ, 1 lệnh `curl` hoặc chuỗi thao tác ngắn nhất tái hiện lỗi **100% deterministic**.
3. **Nếu là lỗi Regression ("hôm qua chạy, hôm nay vỡ") → `git bisect`:**
   ```bash
   git bisect start HEAD <commit-chay>
   git bisect run <lenh-test-tai-hien>   # Tìm đúng commit gây vỡ trong O(log N) bước
   git bisect reset
   ```

---

## Bước 2 — Truy Vết Bằng Chứng, Kiểm Tra Caller & Chốt Root Cause

1. **Phân tầng nhanh (Layer Isolation):**
   - *FE / Browser:* Soi Console + Network (URL, Payload, Status, Response, `X-Request-Id`/`traceId`). Payload sai ngay từ đầu → lỗi FE/Serialization.
   - *BE / API / Worker:* Đọc Stack Trace từ khung trên cùng thuộc code dự án + `rg` theo `traceId` trong log + truy vấn SQL thực thi.
   - *UI hiển thị sai dù JSON đúng:* Lỗi FE State / Cache Invalidation / Rendering.
2. **Quét toàn bộ Caller:** Dùng `rg -n "<symbol>"` / `Select-String` (và `graphify affected "<symbol>"` nếu repo có `graphify-out/`) để biết mọi nơi đang gọi vùng code sắp sửa.
3. **Bảng chẩn đoán nhanh 8 lớp bug kinh điển:**
   - *Race Condition / Lost Update:* Thiếu `FOR UPDATE` / atomic `UPDATE ... WHERE` / `UNIQUE`.
   - *Deadlock DB:* Khóa nhiều row không sort ID tăng dần, hoặc giữ DB tx quá lâu.
   - *Lệch Múi giờ / Off-by-one:* Trộn server local time với `UTC`.
   - *Sai số Tiền tệ:* Dùng `float`/`double` thay vì `Decimal`/minor-units.
   - *N+1 Query / Nghẽn Pool:* Query trong vòng `for`, hoặc gọi HTTP ngoài bên trong DB tx.
   - *CORS / Cookie / Auth 401-403 ảo:* Preflight `OPTIONS`, `Access-Control-Allow-Origin`, `SameSite`/`Secure`.
   - *UTF-8 / CRLF / OS Path:* BOM trên Windows PowerShell, `\r` trên Linux, hardcode `\`.
   - *Stale Cache / Double Submit:* Thiếu invalidate cache sau mutation, thiếu disable nút + `Idempotency-Key`.
4. **Chốt Root Cause (Bắt buộc 1–2 câu rõ ràng)** trước khi sửa code.

---

## Bước 3 — Sửa Tối Thiểu Tại Gốc (Minimal Root-Cause Fix)

- **Sửa 1 chỗ duy nhất tại nguồn chia sẻ** (nếu lỗi nằm trong Pure Core thì sửa tại Core; nếu Core bị trộn I/O gây bug thì chỉ bóc tách tối thiểu để khóa được test).
- **Bảo toàn nguyên vẹn:** Giữ đúng validation biên, RBAC/IDOR, error code, transaction/lock và comment tiếng Việt nghiệp vụ.
- **Self-Review Diff:** Kiểm tra diff không vượt phạm vi bug và không làm gãy bất kỳ caller nào đã quét.

---

## Bước 4 — Kiểm Chứng qua `test-code`, Khóa Lỗi & Video Bằng Chứng

Nạp và chạy trực tiếp [`references/test-code.md`](test-code.md):
1. **Chứng minh Đỏ → Xanh:** Chạy lại chính xác Minimal Reproduction ở Bước 1 xác nhận lỗi biến mất hoàn toàn.
2. **Regression Test khóa vĩnh viễn:** Với mọi bug logic, tiền tệ, quyền/IDOR, state machine, race condition, parser hay edge case → bắt buộc thêm **1 test tự động** (fail trước fix, pass sau fix).
3. **Video Bằng Chứng (Theo ngưỡng UI):** Bắt buộc quay video thật (Playwright / Chrome DevTools MCP) cho **bug hành vi / luồng tương tác UI**, lưu tại `tests/evidence/videos/fix/<YYYYMMDD>_fix_<slug>.<webm|mp4>` (sửa lỗi copy/CSS tĩnh nhỏ chỉ cần Build + 0 lỗi Console + screenshot nếu cần). Bug thuần BE/CLI → lưu report tại `tests/evidence/reports/`.

### Mẫu báo cáo `fast-fix` gọn (6 dòng)
```markdown
- **Root Cause:** <1–2 câu nguyên nhân gốc + bằng chứng>
- **Thay đổi:** <link file + diff ngắn>
- **Caller đã kiểm tra:** <danh sách caller liên quan>
- **Kiểm chứng (`test-code`):** <lệnh build/test + regression test đã thêm>
- **Video / Bằng chứng:** <link file trong tests/evidence/...>
- **Chưa kiểm tra / Rủi ro:** <1–2 dòng trung thực>
```
