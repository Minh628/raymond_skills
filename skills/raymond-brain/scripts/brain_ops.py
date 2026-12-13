#!/usr/bin/env python3
"""Công cụ kiểm chứng & đóng gói ngữ cảnh đa OS cho Raymond_Brain v3.1 (0 dependency, Python 3 stdlib).

Các lệnh chính:
- shift-check : đối chiếu STATE.md với Git hiện trường (hỗ trợ multi-repo extra_workspaces),
                in diff --stat, 3 commit gần nhất + file chạm, kiểm L1.5, QUEUE.md, Graphify,
                trích đúng Phiên cuối từ WorkLog mới nhất và gợi ý note trong 02-Knowledge/.
- context-pack: chạy shift-check + trích gọn Shift Capsule, Bất biến & Gotchas trong 1 lần gọi.
- end-prep    : gom sự thật từ đĩa (Git status/diff --stat/log, số Phiên WorkLog hôm nay) trước khi `end`.
- verify-end  : lint STATE.md trước khi chốt ca (chống PASS ảo, chống quá dòng, chống lệch HEAD/L1.5).
- self-test   : tự kiểm chứng toàn bộ hàm lõi trên thư mục tạm.
"""
import argparse
import datetime
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# Bảo đảm in UTF-8 sạch trên Windows console (tránh lỗi cp1252 khi in tiếng Việt)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

DEFAULT_VAULT = Path.home() / "Desktop" / "Raymond_Brain"
HARD_LINE_LIMIT = 260
WARN_LINE_LIMIT = 210
GIT_TIMEOUT_SEC = 10
MAX_WORKLOG_SESSION_LINES = 30


def expand_path(raw: str) -> Path:
    """Chuyển đường dẫn có `~` hoặc `%USERPROFILE%` về Path tuyệt đối đa OS."""
    cleaned = raw.strip().strip('"').strip("'")
    cleaned = cleaned.replace("%USERPROFILE%", str(Path.home()))
    return Path(cleaned).expanduser()


def parse_frontmatter(text: str) -> Dict[str, str]:
    """Đọc YAML frontmatter đơn giản dạng key: value ở đầu file Markdown."""
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
    if not m:
        return {}
    out: Dict[str, str] = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"^\s*([a-zA-Z0-9_-]+)\s*:\s*(.*?)\s*$", line)
        if kv:
            val = kv.group(2).split(" #")[0].strip().strip('"').strip("'")
            out[kv.group(1)] = val
    return out


def parse_csv_or_list(raw: str) -> List[str]:
    """Tách chuỗi dạng `"a, b"` hoặc `"[a, b]"` thành danh sách phần tử sạch."""
    if not raw:
        return []
    cleaned = raw.strip()
    if cleaned.startswith("[") and cleaned.endswith("]"):
        cleaned = cleaned[1:-1]
    items: List[str] = []
    for part in cleaned.split(","):
        val = part.strip().strip('"').strip("'")
        if val:
            items.append(val)
    return items


def extract_section(text: str, heading_prefix: str) -> str:
    """Trích 1 mục cấp 2 (`## <heading_prefix>...`) cho đến mục `## ` kế tiếp hoặc cuối file."""
    pattern = rf"^##\s*{re.escape(heading_prefix)}.*?(?=^##\s|\Z)"
    m = re.search(pattern, text, re.MULTILINE | re.DOTALL)
    return m.group(0).strip() if m else ""


def extract_capsule(text: str) -> str:
    """Trích khối `## 0.` (Shift Capsule) từ STATE.md."""
    return extract_section(text, "0.")


def extract_recorded_heads(capsule: str) -> List[str]:
    """Lấy tất cả short-hash dạng `HEAD: abc1234` trong Shift Capsule."""
    return re.findall(r"HEAD:\s*`?([0-9a-fA-F]{6,12})`?", capsule)


def extract_l15_paths(capsule: str) -> List[str]:
    """Trích đường dẫn file nằm trong mục `Ca sau PHẢI đọc trước (L1.5)` (chỉ xét phần trước `[` hoặc `—`)."""
    m = re.search(r"Ca sau PHẢI đọc trước.*?(?=^\s*-\s*\*\*|\Z)", capsule, re.MULTILINE | re.DOTALL)
    if not m:
        return []
    paths: List[str] = []
    for line in m.group(0).splitlines():
        # Bỏ phần mô tả sau dấu `—` hoặc `[` để không bắt nhầm ví dụ/symbol trong văn bản giải thích
        head_part = re.split(r"\s+—\s+|\s+\[", line, maxsplit=1)[0]
        for token in re.findall(r"`([^`]+)`", head_part):
            t = token.strip()
            if "/" not in t or t.startswith("rg:") or " " in t or "|" in t:
                continue
            if any(ch in t for ch in ("<", ">", "{", "}", "*")):
                continue
            paths.append(t)
    return list(dict.fromkeys(paths))


def run_git(workspace: Path, args: List[str]) -> Tuple[int, str]:
    """Chạy lệnh git an toàn (shell=False, có timeout tường minh)."""
    try:
        proc = subprocess.run(
            ["git", "-C", str(workspace), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=GIT_TIMEOUT_SEC,
            shell=False,
        )
        return proc.returncode, (proc.stdout or proc.stderr).strip()
    except (FileNotFoundError, subprocess.TimeoutExpired) as exc:
        return 1, f"GIT_ERR: {exc}"


def inspect_workspace_git(workspace: Path) -> Dict[str, object]:
    """Thu thập trạng thái Git thật của workspace trong 1 cụm lệnh gọn."""
    if not workspace.exists():
        return {"ok": False, "reason": f"Workspace không tồn tại: {workspace}"}
    rc, head = run_git(workspace, ["rev-parse", "--short", "HEAD"])
    if rc != 0:
        return {"ok": False, "reason": "Không phải Git repo hoặc chưa có commit"}
    _, branch = run_git(workspace, ["branch", "--show-current"])
    _, status = run_git(workspace, ["status", "-s"])
    _, log = run_git(workspace, ["log", "-n", "3", "--oneline"])
    _, recent_files_raw = run_git(workspace, ["log", "-n", "3", "--name-status", "--pretty=format:COMMIT:%h %s"])
    dirty_lines = [ln for ln in status.splitlines() if ln.strip()]
    diff_stat = ""
    if dirty_lines:
        _, diff_stat = run_git(workspace, ["diff", "--stat"])
    return {
        "ok": True,
        "head": head,
        "branch": branch or "DETACHED",
        "dirty_count": len(dirty_lines),
        "dirty_preview": dirty_lines[:15],
        "log": log.splitlines(),
        "recent_files": recent_files_raw.splitlines()[:18],
        "diff_stat": diff_stat,
    }


def check_l15_existence(paths: List[str], workspace: Optional[Path]) -> List[str]:
    """Kiểm tra file trong L1.5 có tồn tại trên đĩa không (hỗ trợ `~/` và đường dẫn tương đối)."""
    missing: List[str] = []
    for raw in paths:
        if raw.startswith("~") or raw.startswith("%USERPROFILE%"):
            p = expand_path(raw)
        elif workspace is not None:
            p = workspace / raw
        else:
            continue
        if not p.exists():
            missing.append(raw)
    return missing


def extract_last_worklog_session(project_dir: Path) -> Tuple[Optional[str], List[str]]:
    """Tìm file WorkLog mới nhất của dự án và trích đúng 1 block `## Phiên <cuối>` để giữ mạch tươi."""
    worklog_dir = project_dir / "WorkLog"
    if not worklog_dir.exists():
        return None, []
    md_files = sorted(worklog_dir.glob("*.md"), key=lambda p: p.name, reverse=True)
    for wf in md_files:
        text = wf.read_text(encoding="utf-8", errors="replace")
        # Tách các block bắt đầu bằng `## Phiên` hoặc `## ` bất kỳ trong nhật ký
        matches = list(re.finditer(r"^##\s+.*?(?=^##\s|\Z)", text, re.MULTILINE | re.DOTALL))
        if matches:
            last_block = matches[-1].group(0).strip().splitlines()
            return wf.name, last_block[:MAX_WORKLOG_SESSION_LINES]
    return None, []


def extract_active_queue_file(project_dir: Path) -> List[str]:
    """Nếu dự án tách riêng `QUEUE.md`, trích tối đa 6 mục đang làm / sắp làm (`[/]` hoặc `[ ]`)."""
    qpath = project_dir / "QUEUE.md"
    if not qpath.exists():
        return []
    lines = qpath.read_text(encoding="utf-8", errors="replace").splitlines()
    active = [ln.strip() for ln in lines if re.search(r"\[[/ ]\]", ln)]
    return active[:6]


def find_related_knowledge_notes(vault: Path, keywords: List[str]) -> List[str]:
    """Quét nhanh `02-Knowledge/` tìm tối đa 5 note khớp `knowledge_tags`/`track` (chỉ trả đường dẫn)."""
    kdir = vault / "02-Knowledge"
    if not kdir.exists() or not keywords:
        return []
    norm_keys = [k.lower() for k in keywords if len(k) >= 2]
    if not norm_keys:
        return []
    hits: List[str] = []
    for note in sorted(kdir.rglob("*.md")):
        rel = note.relative_to(vault).as_posix()
        name_lower = rel.lower()
        # Ưu tiên khớp tên đường dẫn; chỉ đọc 20 dòng đầu (frontmatter) nếu chưa khớp tên
        matched = any(k in name_lower for k in norm_keys)
        if not matched:
            try:
                head_text = "\n".join(note.read_text(encoding="utf-8", errors="replace").splitlines()[:20]).lower()
                matched = any(k in head_text for k in norm_keys)
            except OSError:
                matched = False
        if matched:
            hits.append(rel)
            if len(hits) >= 5:
                break
    return hits


def print_git_summary(label: str, ws: Path, recorded_heads: List[str], verbose_diff: bool = True) -> None:
    """In trạng thái Git gọn và hữu ích cho 1 workspace."""
    g = inspect_workspace_git(ws)
    if not g["ok"]:
        print(f"GIT[{label}]: SKIP ({g['reason']})")
        return
    head = str(g["head"])
    drift = "MATCH" if (recorded_heads and head in recorded_heads) else f"DRIFT (STATE={recorded_heads or ['NONE']} vs GIT={head})"
    print(f"GIT[{label}]: branch={g['branch']} | HEAD={head} | dirty={g['dirty_count']} | {drift}")
    if g["dirty_preview"]:
        print(f"  DIRTY_FILES: " + ", ".join(g["dirty_preview"]))
    if verbose_diff and g["diff_stat"]:
        stat_lines = str(g["diff_stat"]).splitlines()
        preview = stat_lines[-1] if len(stat_lines) > 6 else " | ".join(ln.strip() for ln in stat_lines)
        print(f"  DIFF_STAT: {preview}")
    if g["log"]:
        print("  RECENT_COMMITS:")
        for ln in g["log"][:3]:
            print(f"    - {ln}")


def _gather_workspaces(fm: Dict[str, str]) -> List[Tuple[str, Path]]:
    """Thu thập workspace chính và các extra_workspaces (nếu dự án trải nhiều repo)."""
    workspaces: List[Tuple[str, Path]] = []
    if fm.get("workspace"):
        workspaces.append(("main", expand_path(fm["workspace"])))
    for idx, raw in enumerate(parse_csv_or_list(fm.get("extra_workspaces", "")), start=1):
        p = expand_path(raw)
        label = p.name or f"extra-{idx}"
        workspaces.append((label, p))
    return workspaces


def cmd_shift_check(project: str, vault: Path, include_pack: bool = False) -> int:
    """Chạy kiểm tra hiện trường sâu cho lệnh `load` (hoặc `context-pack` khi include_pack=True)."""
    project_dir = vault / "01-Projects" / project
    state_path = project_dir / "STATE.md"
    if not state_path.exists():
        print(f"FAIL: Không thấy {state_path}")
        return 1

    text = state_path.read_text(encoding="utf-8")
    lines = len(text.splitlines())
    fm = parse_frontmatter(text)
    capsule = extract_capsule(text)
    recorded_heads = extract_recorded_heads(capsule)
    workspaces = _gather_workspaces(fm)
    main_ws = workspaces[0][1] if workspaces else None

    line_status = "OK" if lines <= WARN_LINE_LIMIT else ("WARN" if lines <= HARD_LINE_LIMIT else "OVER_LIMIT")
    print(f"PROJECT: {project} | phase: {fm.get('phase', '?')} | updated: {fm.get('updated', '?')} | STATE lines: {lines}/{HARD_LINE_LIMIT} ({line_status})")

    for label, ws in workspaces:
        print_git_summary(label, ws, recorded_heads, verbose_diff=True)

    # Kiểm tra trạng thái Graphify AST để ca mới biết gọi `graphify query` ngay
    if main_ws is not None:
        graph_dir = main_ws / "graphify-out"
        graph_state = "READY (graphify-out/ có sẵn)" if graph_dir.exists() else "NONE"
        print(f"GRAPHIFY: {graph_state}")

    # Kiểm tra đường dẫn L1.5
    l15_paths = extract_l15_paths(capsule)
    missing = check_l15_existence(l15_paths, main_ws)
    if missing:
        print("L1.5_MISSING: " + ", ".join(missing))
    else:
        print(f"L1.5_CHECK: OK ({len(l15_paths)} paths verified)")

    # Kiểm tra QUEUE.md (nếu có)
    q_items = extract_active_queue_file(project_dir)
    if q_items:
        print("QUEUE_FILE (top active):")
        for item in q_items:
            print(f"  {item}")

    # Gợi ý note liên quan từ 02-Knowledge/
    tags = parse_csv_or_list(fm.get("knowledge_tags", ""))
    if fm.get("track") and fm["track"] != "general":
        tags.append(fm["track"])
    related = find_related_knowledge_notes(vault, tags)
    if related:
        print("RELATED_KNOWLEDGE_NOTES: " + ", ".join(related))

    # Trích đúng 1 phiên cuối từ WorkLog mới nhất để ca mới giữ mạch suy nghĩ
    wf_name, last_session = extract_last_worklog_session(project_dir)
    if wf_name and last_session:
        print(f"LAST_WORKLOG ({wf_name}):")
        for ln in last_session:
            print(f"  {ln}")

    if include_pack:
        print("\n=== PACK: 0. SHIFT CAPSULE ===")
        print(capsule or "(Trống)")
        inv = extract_section(text, "3.")
        if inv:
            print("\n=== PACK: 3. BẤT BIẾN ===")
            print(inv)
        gotchas = extract_section(text, "5.")
        if gotchas:
            print("\n=== PACK: 5. GOTCHAS ===")
            print(gotchas)
    return 0


def cmd_end_prep(project: str, vault: Path) -> int:
    """Thu thập dữ liệu đĩa thật để hỗ trợ viết `STATE.md` & `WorkLog` chính xác 100% khi gọi `end`."""
    project_dir = vault / "01-Projects" / project
    state_path = project_dir / "STATE.md"
    if not state_path.exists():
        print(f"FAIL: Không thấy {state_path}")
        return 1

    text = state_path.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)
    capsule = extract_capsule(text)
    recorded_heads = extract_recorded_heads(capsule)
    workspaces = _gather_workspaces(fm)

    today = datetime.date.today().isoformat()
    wf = project_dir / "WorkLog" / f"{today}.md"
    next_session_num = 1
    if wf.exists():
        wtext = wf.read_text(encoding="utf-8", errors="replace")
        nums = [int(n) for n in re.findall(r"^##\s+Phiên\s+(\d+)", wtext, re.MULTILINE)]
        next_session_num = (max(nums) + 1) if nums else 1

    print(f"END_PREP: project={project} | today={today} | next_worklog={wf.name} (## Phiên {next_session_num}) | current_state_lines={len(text.splitlines())}/{HARD_LINE_LIMIT}")
    for label, ws in workspaces:
        print_git_summary(label, ws, recorded_heads, verbose_diff=True)
    return 0


def validate_state_text(text: str, workspace: Optional[Path], extra_workspaces: Optional[List[Path]] = None) -> Tuple[List[str], List[str]]:
    """Kiểm tra toàn vẹn STATE.md theo chuẩn v3.1 (tương thích ngược v3.0; trả về errors, warnings)."""
    errors: List[str] = []
    warnings: List[str] = []
    lines = len(text.splitlines())
    fm = parse_frontmatter(text)
    capsule = extract_capsule(text)

    if lines > HARD_LINE_LIMIT:
        errors.append(f"STATE.md vượt trần cứng: {lines} > {HARD_LINE_LIMIT} dòng")
    elif lines > WARN_LINE_LIMIT:
        warnings.append(f"STATE.md gần trần ({lines}/{HARD_LINE_LIMIT} dòng) — nên tỉa sang WorkLog/")

    if not fm.get("updated") or not re.match(r"^\d{4}-\d{2}-\d{2}$", fm["updated"]):
        errors.append("Frontmatter thiếu ngày `updated: YYYY-MM-DD` hợp lệ")
    if not fm.get("workspace"):
        errors.append("Frontmatter thiếu `workspace`")

    if not capsule:
        errors.append("Thiếu khối `## 0.` (Shift Capsule)")
    else:
        # 6 mục bắt buộc cốt lõi (giữ tương thích ngược v3.0)
        required_markers = ["Đang ở", "Verified", "Active Queue", "In-Flight", "Micro-Decisions", "Ca sau PHẢI đọc trước"]
        for marker in required_markers:
            if marker not in capsule:
                errors.append(f"Shift Capsule thiếu mục bắt buộc: `{marker}`")

        # 3 mục khuyến nghị v3.1 giúp ca mới nối mạch tức thì (cảnh báo nhẹ nếu chưa có)
        for v31_marker in ("Mạch phiên trước", "Exact Resume Point", "Recent Symbols"):
            if v31_marker not in capsule:
                warnings.append(f"Khuyến nghị v3.1: cân nhắc thêm `{v31_marker}` trong Shift Capsule để ca mới nối mạch sâu hơn")

        # Luật Default-FAIL: cấm ghi Verified: PASS trơn không kèm lệnh/bằng chứng
        for vm in re.finditer(r"\*{0,2}Verified:\*{0,2}\s*([^\n|]+)", capsule):
            vline = vm.group(1).strip().strip("`").strip()
            if re.match(r"^PASS\.?$", vline, re.IGNORECASE):
                errors.append("Vi phạm Default-FAIL: `Verified: PASS` phải kèm lệnh/kết quả kiểm chứng thật")
                break

        # Chống hardcode đường dẫn cá nhân (Windows backslash/slash & macOS /Users/)
        if re.search(r"(C:[\\/]Users[\\/]|/Users/[A-Za-z0-9_]+/)", text):
            errors.append("Phát hiện đường dẫn máy cá nhân bị hardcode (dùng `~/...`)")

        # Đối chiếu HEAD thật của workspace chính
        recorded = extract_recorded_heads(capsule)
        if workspace is not None and workspace.exists():
            g = inspect_workspace_git(workspace)
            if g["ok"] and str(g["head"]) not in recorded:
                errors.append(f"HEAD trong STATE.md ({recorded}) lệch Git thật của workspace chính ({g['head']})")
            missing = check_l15_existence(extract_l15_paths(capsule), workspace)
            for mpath in missing:
                errors.append(f"Đường dẫn L1.5 không tồn tại: {mpath}")

        # Cảnh báo nếu extra_workspaces bị lệch HEAD
        for ex in extra_workspaces or []:
            if ex.exists():
                eg = inspect_workspace_git(ex)
                if eg["ok"] and str(eg["head"]) not in recorded:
                    warnings.append(f"Extra repo `{ex.name}` có HEAD={eg['head']} chưa được ghi trong Shift Capsule")

    return errors, warnings


def cmd_verify_end(project: str, vault: Path) -> int:
    """Kiểm tra STATE.md trước khi hoàn tất lệnh `end` hoặc `checkpoint`."""
    state_path = vault / "01-Projects" / project / "STATE.md"
    if not state_path.exists():
        print(f"FAIL: Không thấy {state_path}")
        return 1
    text = state_path.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)
    workspaces = _gather_workspaces(fm)
    main_ws = workspaces[0][1] if workspaces else None
    extras = [p for _, p in workspaces[1:]]
    errors, warnings = validate_state_text(text, main_ws, extras)
    for w in warnings:
        print(f"WARN: {w}")
    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        return 1
    print(f"PASS: STATE.md hợp lệ ({len(text.splitlines())}/{HARD_LINE_LIMIT} dòng, 0 lỗi)")
    return 0


def run_self_test() -> int:
    """Bộ unit test tự kiểm (bắt buộc theo kỷ luật kiểm chứng)."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        ws = root / "repo"
        ws.mkdir()
        (ws / "src").mkdir()
        (ws / "src" / "app.py").write_text("print('ok')\n", encoding="utf-8")

        good_state = """---
type: project-state
project: "demo"
workspace: "~/demo-repo"
extra_workspaces: "~/repo-b, ~/repo-c"
knowledge_tags: "python, security"
updated: 2026-12-13
---
## 0. Shift Capsule
- **Đang ở:** `main` | `HEAD: abc1234`
- **Mạch phiên trước:** Đã xong parser và nối CLI argument.
- **Verified:** `PASS (pytest -q: 3/3)`
- **Exact Resume Point:** `src/app.py` [`main`] — viết thêm cờ `--json`.
- **Active Queue:** `[x]` Parser | `[/]` CLI -> DoD: chạy mượt | `[ ]` Docs
- **In-Flight:** Không có
- **Recent Symbols:** `parse_args`, `run_cli`
- **Micro-Decisions:** Chọn JSON thay YAML
- **Ngõ cụt:** Không có
- **Ca sau PHẢI đọc trước (L1.5):**
  - `src/app.py` [`main`] — đọc điểm vào CLI (không bắt nhầm `core/adapters/ui`)
## 1. Mục tiêu
Demo
"""
        errs, warns = validate_state_text(good_state, ws)
        assert not errs, f"Good state failed: {errs}"
        assert not warns, f"Good v3.1 state should have 0 warnings: {warns}"

        # Test 1: Default-FAIL bắt PASS ảo
        bad_pass = good_state.replace("`PASS (pytest -q: 3/3)`", "`PASS`")
        errs, _ = validate_state_text(bad_pass, ws)
        assert any("Default-FAIL" in e for e in errs), f"Missed Default-FAIL: {errs}"

        # Test 2: Bắt file L1.5 không tồn tại
        bad_l15 = good_state.replace("src/app.py", "src/ghost.py")
        errs, _ = validate_state_text(bad_l15, ws)
        assert any("L1.5" in e for e in errs), f"Missed L1.5 error: {errs}"

        # Test 3: Bắt đường dẫn cá nhân hardcode
        bad_path = good_state + "\nC:\\Users\\Alice\\secret.txt\n"
        errs, _ = validate_state_text(bad_path, ws)
        assert any("hardcode" in e for e in errs), f"Missed hardcoded path: {errs}"

        # Test 4: Bắt vượt trần 260 dòng
        over_limit = good_state + ("\nline" * 265)
        errs, _ = validate_state_text(over_limit, ws)
        assert any("vượt trần cứng" in e for e in errs), f"Missed line limit: {errs}"

        # Test 5: Parse multi-repo extra_workspaces & tags
        parsed = parse_csv_or_list("[~/repo-b, ~/repo-c]")
        assert parsed == ["~/repo-b", "~/repo-c"], f"Bad list parse: {parsed}"

        # Test 6: Trích đúng 1 phiên cuối WorkLog mới nhất
        pdir = root / "vault" / "01-Projects" / "demo"
        (pdir / "WorkLog").mkdir(parents=True)
        (pdir / "WorkLog" / "2026-12-12.md").write_text("# Old\n## Phiên 1\n- Cũ\n", encoding="utf-8")
        (pdir / "WorkLog" / "2026-12-13.md").write_text("# New\n## Phiên 1\n- Một\n## Phiên 2\n- Hai mới nhất\n", encoding="utf-8")
        wname, wlines = extract_last_worklog_session(pdir)
        assert wname == "2026-12-13.md" and any("Hai mới nhất" in ln for ln in wlines), f"Bad worklog extract: {wname}, {wlines}"

        # Test 7: Tìm note liên quan trong 02-Knowledge/
        kdir = root / "vault" / "02-Knowledge" / "Security"
        kdir.mkdir(parents=True)
        (kdir / "owasp-checklist.md").write_text("---\ntags: [security]\n---\n# Note\n", encoding="utf-8")
        notes = find_related_knowledge_notes(root / "vault", ["security"])
        assert notes == ["02-Knowledge/Security/owasp-checklist.md"], f"Bad knowledge match: {notes}"

    print("SELF-TEST PASS: 8/8 assertions ok")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Raymond_Brain v3.1 deterministic verifier & context packer")
    sub = parser.add_subparsers(dest="cmd", required=True)

    for name in ("shift-check", "context-pack", "end-prep", "verify-end"):
        p = sub.add_parser(name)
        p.add_argument("--project", required=True, help="Tên thư mục dự án trong 01-Projects/")
        p.add_argument("--vault", default=str(DEFAULT_VAULT), help="Đường dẫn Vault Raymond_Brain")

    sub.add_parser("self-test")
    args = parser.parse_args()

    if args.cmd == "self-test":
        return run_self_test()
    vault = expand_path(args.vault)
    if args.cmd == "shift-check":
        return cmd_shift_check(args.project, vault, include_pack=False)
    if args.cmd == "context-pack":
        return cmd_shift_check(args.project, vault, include_pack=True)
    if args.cmd == "end-prep":
        return cmd_end_prep(args.project, vault)
    if args.cmd == "verify-end":
        return cmd_verify_end(args.project, vault)
    return 1


if __name__ == "__main__":
    sys.exit(main())
