# QUẢN LÝ GIT, COMMIT & PULL REQUEST (`git-flow`)

> **Mục tiêu:** Giữ nhánh `main` luôn xanh và sẵn sàng demo bất cứ lúc nào theo **GitHub Flow gọn**, chặn tuyệt đối lộ secret/file rác (mọi stack), chuẩn hóa **3 phương án Conventional Commits (tiếng Anh)** và cung cấp **Pull Request Template + Checklist tự review** giúp đồng đội review nhanh, ít conflict.

---

## 1. Bước 1 — Pre-Flight Security & Branch Check (Bắt buộc)

Chạy kiểm tra trạng thái thực tế trước khi stage/commit:
```bash
git branch --show-current
git status -s
git diff --stat
git diff --cached --stat
```

### 1.1. Kiểm tra nhánh đang đứng
- Nếu đang đứng trực tiếp trên `main` (hoặc `master`) khi làm việc nhóm: **CẢNH BÁO NGAY**, không commit/push thẳng lên `main`. Đề xuất tách nhánh mới giữ nguyên toàn bộ thay đổi đang sửa dở:
  - Tính năng mới: `git switch -c feature/<w#-t#-ten-ngan>`
  - Sửa lỗi: `git switch -c fix/<ten-loi-ngan>`
  - Dọn code: `git switch -c refactor/<ten-module>`
  - Kiểm thử / Tài liệu: `git switch -c test/<ten>` hoặc `git switch -c docs/<ten>`

### 1.2. Quét chặn lộ Bí mật & File rác (100% Đa ngôn ngữ)
Rà soát danh sách file chuẩn bị commit và nội dung `git diff`:
- **Tệp nhạy cảm & thông tin đăng nhập:** `.env`, `.env.local`, `.env.production`, `*.pem`, `*.key`, `token.txt`, `account.txt`, `credentials.json`, chuỗi hardcode `API_KEY=`, `JWT_SECRET`, `PRIVATE KEY`, connection string chứa password thật.
- **File rác / Build artifacts theo mọi stack:**
  - *JS/TS:* `node_modules/`, `.next/`, `dist/`, `build/`, `.turbo/`
  - *Python:* `__pycache__/`, `.venv/`, `venv/`, `*.pyc`
  - *C#/.NET:* `bin/`, `obj/`, `*.user`
  - *Java / Go / Rust / PHP:* `target/`, `out/`, `vendor/`
  - *C / C++:* `build/`, `cmake-build-*/`, `*.o`, `*.obj`, `*.exe` biên dịch tạm
  - *Mobile (Flutter/RN):* `.dart_tool/`, `build/`, `ios/Pods/`, `android/.gradle/`
  - *DB, OS, Video & Debug:* `*.sqlite`, `*.db`, `*.dump`, `*.sql` tạm, `*.log`, `.DS_Store`, `Thumbs.db`, `playwright-report/`, `test-results/`, **file video lớn `tests/evidence/videos/*.webm`, `*.mp4`** *(khuyên đưa `tests/evidence/videos/` vào `.gitignore` để tránh phình Git repo; chỉ commit manifest `docs/evidence/VIDEO_INDEX.md` hoặc dùng Git LFS / Release artifact khi cần lưu trữ)*, `console.log` / `print("DEBUG")` sót lại.
- **Lệnh quét nhanh secret trong diff (chạy khi nghi ngờ):**
  - *Bash/Git Bash:* `git diff --cached | grep -iE "(api_key|secret|password|bearer |private_key|postgres://|mongodb\+srv://)"`
  - *PowerShell:* `git diff --cached | Select-String -Pattern "api_key|secret|password|bearer |private_key|postgres://|mongodb\+srv://"`
- **Xử lý khi phát hiện rò rỉ:** **CHẶN LẠI NGAY**, chỉ rõ file/dòng, yêu cầu gỡ khỏi staging (`git restore --staged <file>`), chuyển giá trị sang `.env`, và bổ sung pattern vào `.gitignore`.

### 1.3. Chống Lỗi Xuống Dòng `CRLF vs LF` Giữa Windows & Linux CI/Docker (`.gitattributes`)
Nếu nhóm có người dùng Windows và chạy CI/Docker trên Linux, bắt buộc có `.gitattributes` ở gốc repo (tránh lỗi kinh điển `env: 'bash\r': No such file or directory`):
```gitattributes
* text=auto eol=lf
*.{bat,cmd,ps1} text eol=crlf
*.{sh,mjs,py,yml,yaml,Dockerfile} text eol=lf
```

*(Chế độ Solo làm 1 mình: vẫn nên tạo nhánh ngắn cho tính năng lớn/rủi ro để tận dụng CI, hoặc giữ các Atomic Commit sạch trên nhánh chính kèm `git tag v0.1-sprint1` sau mỗi mốc hoàn thành).*

---

## 2. Bước 2 — Atomic Commit & 3 Phương án Conventional Commits (Tiếng Anh)

- **Quy tắc Atomic Commit:** Nếu `git status` lẫn nhiều mục tiêu (VD: vừa `refactor`, vừa `feat`, vừa `docs`), nhắc tách thành các commit nhỏ độc lập theo nhóm file để dễ review và dễ `git revert` / `git bisect`.
- Dựa vào nội dung `git diff` thực tế, luôn đề xuất đúng **3 phương án** commit message bằng **tiếng Anh**, tuân thủ chuẩn `type(scope): subject` (`type` thuộc `feat | fix | refactor | test | docs | chore | perf | ci`, động từ nguyên thể, chữ thường, không dấu chấm cuối, ≤ 72 ký tự):
  1. **Ngắn gọn (Minimal):** `type: short imperative summary`
  2. **Chi tiết (Khuyên dùng):** `type(scope): clear summary of user-facing or module change`
  3. **Tập trung tác động kỹ thuật:** `type(scope): technical root cause or architectural impact`

---

## 3. Bước 3 — Đồng bộ `main` & Mẫu Pull Request (Khi chuẩn bị mở PR)

### 3.1. Cập nhật mới nhất từ `main` trước khi mở PR
```bash
git fetch origin
git rebase origin/main   # Giữ lịch sử gọn (dùng `git merge origin/main` nếu nhánh có nhiều người cùng push)
```
*(Nếu gặp conflict: giải quyết thận trọng từng file, tuyệt đối không ghi đè code đồng đội theo kiểu mù quáng, chạy lại build/test trước khi push).*

### 3.2. Pull Request Template (Copy dán thẳng lên GitHub/GitLab)
```markdown
## Task / Use Case
- Task: `W#-Tn` — Use Case: `UCx.y`

## Summary of Changes
- <Thay đổi chính 1>
- <Thay đổi chính 2>

## Type of Change
- [ ] `feat` (Tính năng mới)  [ ] `fix` (Sửa lỗi)  [ ] `refactor`  [ ] `test`  [ ] `docs`

## Verification Evidence (`test-code`)
- Build / Lint / Type-check: <Pass + lệnh đã chạy>
- Tests / Security Smoke Check: <Pass + số test Unit/Int/E2E & kết quả IDOR/RBAC>
- Video / Trace / Report Evidence: <Đường dẫn `tests/evidence/...` hoặc đính kèm clip trên PR>

## DB Migration / Env Impact
- Migration mới: <Không | Tên file migration>
- Biến môi trường mới (`.env.example` đã cập nhật): <Không | Tên biến>

## Self-Review Checklist
- [ ] Không chứa secret, `.env`, dữ liệu nhạy cảm hay log debug thừa.
- [ ] Khớp 100% với `docs/diagrams/rdm/RDM.mmd` (`docs/diagrams/erd/GIAI_THICH_ENTITIES.md`) & `docs/API_CONTRACT.md` (không sửa file phân hệ người khác ngoài phạm vi).
- [ ] Đã kiểm tra RBAC / IDOR / trạng thái tài khoản & các lỗi biên cơ bản.
- [ ] Đã sync mới nhất từ `main`, không còn conflict và CI/test local đều xanh.
```

---

## 4. Bước 4 — Xác nhận & Thực thi (An toàn)

- **Dừng chờ người dùng chọn** phương án commit (`1` / `2` / `3` hoặc tự chỉnh).
- Thực thi `git add <file1> <file2> ...` **có chọn lọc theo đúng file thuộc task** (tránh `git add .` mù quáng khi trong working tree còn file rác).
- Chạy `git commit -m "<message đã duyệt>"`.
- **Chỉ chạy `git push -u origin <branch>` khi người dùng xác nhận rõ** (tuyệt đối không `git push --force` lên `main`).

---

## 5. Cứu hộ nhanh sự cố Git (Quick Rescue)

- **Lỡ sửa code trên `main` nhưng chưa commit:** `git switch -c feature/<ten>` (toàn bộ thay đổi được mang nguyên vẹn sang nhánh mới).
- **Lỡ commit nhầm file `.env` / secret (CHƯA push):**
  1. `git reset --soft HEAD~1` (hoàn tác commit, giữ nguyên code).
  2. `git restore --staged .env` + thêm `.env` vào `.gitignore`.
  3. Commit lại sạch sẽ.
- **Lỡ push secret lên remote (ĐÃ push):** Coi như secret **đã bị lộ** → **bắt buộc đổi/thu hồi (rotate) key/mật khẩu ngay lập tức** trước, sau đó mới dọn lịch sử bằng `git filter-repo` hoặc BFG.
