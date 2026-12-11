# QUẢN LÝ GIT, COMMIT & PULL REQUEST (`git-flow`)

> **Mục tiêu:** Giữ `main` luôn xanh theo **GitHub Flow gọn**, chặn tuyệt đối lộ secret/file rác/video nặng (100% Polyglot), đề xuất **3 Conventional Commits (EN)** và PR checklist sạch.

---

## Bước 1 — Pre-Flight Security & Branch Check (Bắt Buộc)

Chạy kiểm tra thực tế trước khi stage/commit:
```bash
git branch --show-current
git status -s
git diff --stat
```

1. **Nhánh đang đứng:** Nếu làm nhóm và đang đứng trên `main`/`master` → cảnh báo ngay, tách nhánh giữ nguyên thay đổi: `git switch -c <feature|fix|refactor|test|docs>/<ten-ngan>`.
2. **Quét chặn lộ Bí mật & File rác:**
   - **Cấm commit:** `.env*` (trừ `.env.example`), `*.pem`, `*.key`, `token.txt`, `account.txt`, `credentials.json`, chuỗi `API_KEY=`, `JWT_SECRET`, `PRIVATE KEY`, connection string chứa mật khẩu thật.
   - **File rác mọi stack:** `node_modules/`, `.next/`, `dist/`, `build/`, `__pycache__/`, `.venv/`, `bin/`, `obj/`, `target/`, `*.sqlite`, `*.db`, `*.log`, `.DS_Store`, `playwright-report/`, `test-results/`, **video nặng `tests/evidence/videos/*.{webm,mp4}`** *(chỉ commit chỉ mục/manifest, video ignore hoặc dùng artifact/LFS)*, `console.log`/`print("DEBUG")` sót.
   - **Lệnh quét nhanh diff:**
     - POSIX: `git diff --cached | grep -iE "(api_key|secret|password|bearer |private_key|postgres://|mongodb\+srv://)"`
     - PowerShell: `git diff --cached | Select-String -Pattern "api_key|secret|password|bearer |private_key|postgres://|mongodb\+srv://"`
   - Phát hiện rò rỉ → **CHẶN NGAY**, gỡ khỏi staging (`git restore --staged <file>`), chuyển sang `.env` + cập nhật `.gitignore`.
3. **Chống lỗi xuống dòng `CRLF vs LF` (Windows ↔ Linux CI):** Đảm bảo `.gitattributes` có `* text=auto eol=lf`, `*.{bat,cmd,ps1} text eol=crlf`, `*.{sh,py,yml,yaml,Dockerfile} text eol=lf`.

---

## Bước 2 — Atomic Commit & 3 Conventional Commits (EN)

- Nếu working tree trộn nhiều mục tiêu (`feat` + `refactor` + `docs`), nhắc tách thành các Atomic Commit riêng.
- Đề xuất đúng **3 phương án** theo chuẩn `type(scope): subject` (`feat|fix|refactor|test|docs|chore|perf|ci`, động từ nguyên thể, chữ thường, không dấu chấm cuối, ≤ 72 ký tự):
  1. **Minimal:** `type: short imperative summary`
  2. **Chi tiết (Khuyên dùng):** `type(scope): clear summary of user-facing or module change`
  3. **Kỹ thuật:** `type(scope): root cause or architectural impact`

---

## Bước 3 — Đồng Bộ `main` & PR Template (Khi Mở PR)

```bash
git fetch origin
git rebase origin/main   # Hoặc `git merge origin/main` nếu nhánh có nhiều người cùng push
```

```markdown
## Summary
- <Thay đổi chính 1 & 2> (Task/Spec Ref nếu có)

## Verification (`test-code`)
- Build / Lint / Unit / Int: <Pass + lệnh>
- Security Smoke Check: <IDOR/RBAC/Mass Assignment hoặc N/A>
- Video / Report Evidence: <đường dẫn `tests/evidence/...`>

## Impact & Self-Review
- Migration / `.env.example`: <Không | Mô tả>
- [ ] 0 secret/file rác/debug log; 0 God-file ngoài phạm vi; đã sync `main` & test xanh.
```

---

## Bước 4 — Xác Nhận Thực Thi & Cứu Hộ Nhanh

- **Dừng chờ người dùng chọn** phương án commit (`1`/`2`/`3`), sau đó `git add <file1> <file2>` **có chọn lọc** (tránh `git add .` bừa) và `git commit`. **Chỉ `git push` khi người dùng xác nhận rõ** (cấm `push --force` lên `main`).
- **Cứu hộ nhanh:**
  - Lỡ code trên `main` chưa commit → `git switch -c feature/<ten>`.
  - Lỡ commit `.env` (CHƯA push) → `git reset --soft HEAD~1` → `git restore --staged .env` → thêm `.gitignore` → commit lại.
  - ĐÃ push secret lên remote → **rotate/thu hồi key ngay lập tức** trước, sau đó dọn lịch sử bằng `git filter-repo`.
