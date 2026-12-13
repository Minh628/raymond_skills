# QUẢN LÝ GIT, COMMIT & PULL REQUEST (`git-flow`)

> Giữ `main` xanh theo GitHub Flow, chặn lộ secret/rác/video nặng, đề xuất 3 Conventional Commits (EN).

## Bước 1 — Pre-Flight Security & Branch Check
Chạy `git branch --show-current; git status -s; git diff --stat`:
1. **Nhánh:** Làm nhóm mà đứng trên `main`/`master` → `git switch -c <feature|fix|refactor|test|docs>/<ten-ngan>`.
2. **Chặn Secret & File rác:**
   - **Cấm commit:** `.env*` (trừ `.env.example`), `*.pem`, `*.key`, `token.txt`, `account.txt`, `credentials.json`, `API_KEY=`, `JWT_SECRET`, `PRIVATE KEY`, connection string chứa mật khẩu.
   - **File rác:** `node_modules/`, `.next/`, `dist/`, `build/`, `__pycache__/`, `.venv/`, `bin/`, `obj/`, `target/`, `*.db`, `*.sqlite`, `*.log`, `.DS_Store`, `playwright-report/`, `test-results/`, **video `tests/evidence/videos/*.{webm,mp4}`**, `console.log`/`print("DEBUG")` sót.
   - **Quét diff:** POSIX `git diff --cached | grep -iE "(api_key|secret|password|bearer |private_key|postgres://|mongodb\+srv://)"` | PowerShell `git diff --cached | Select-String -Pattern "api_key|secret|password|bearer |private_key|postgres://|mongodb\+srv://"`.
   - Phát hiện rò rỉ → **CHẶN NGAY** (`git restore --staged <file>`), đưa vào `.env` + `.gitignore`.
3. **Line Endings (`.gitattributes`):** `* text=auto eol=lf`, `*.{bat,cmd,ps1} text eol=crlf`, `*.{sh,py,yml,yaml,Dockerfile} text eol=lf`.

## Bước 2 — Atomic Commit & 3 Phương Án (EN, ≤ 72 ký tự)
Trộn nhiều mục tiêu → tách Atomic Commit. Đề xuất 3 câu `type(scope): subject` (`feat|fix|refactor|test|docs|chore|perf|ci`, nguyên thể, chữ thường, không chấm cuối):
1. **Minimal:** `type: short imperative summary`
2. **Chi tiết (Khuyên dùng):** `type(scope): clear user-facing or module change`
3. **Kỹ thuật:** `type(scope): root cause or architectural impact`

## Bước 3 — Sync `main` & PR Checklist
`git fetch origin; git rebase origin/main` *(hoặc `merge` nếu nhánh chia sẻ)*.
PR gọn 3 mục: **Summary** (kèm Ref) | **Verification** (Build/Lint/Test + Security Smoke + link `tests/evidence/...`) | **Impact** (Migration/`.env.example`, 0 secret/rác/God-file).

## Bước 4 — Xác Nhận & Cứu Hộ Nhanh
- **Dừng chờ user chọn** (`1`/`2`/`3`) → `git add <file>` có chọn lọc (tránh `git add .` bừa) → `git commit`. **Chỉ `git push` khi user đồng ý** (cấm `--force` lên `main`).
- **Cứu hộ:** Lỡ code trên `main` → `git switch -c feature/<ten>` | Lỡ commit `.env` (chưa push) → `git reset --soft HEAD~1` → `git restore --staged .env` → `.gitignore` | Đã push secret → **rotate key ngay lập tức** rồi `git filter-repo`.
