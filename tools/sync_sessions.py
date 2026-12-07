"""Turn every Claude Code session on this PC into a readable, redacted Markdown file under sessions/<project>/.

Sources: ~/.claude/projects/<project>/*.jsonl (live sessions of every project) and this repo's own raw exports
(conversation-log/backup, session-export-*). Only what the user and Claude wrote is kept (no tool output); anything that
looks like a key, token, password or e-mail address is replaced by [REDACTED-...]. Re-running rewrites the files, so the
newest state of each session wins. Standard library only.

    python tools/sync_sessions.py            # run from the repo root (the 15:50 scheduled task does this)
"""
from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "sessions"
LIVE = Path.home() / ".claude" / "projects"
# Only the user's own project folders go public: R:\PersonalProject\*, R:\R&D, R:\ollama. Never F: (office/shared
# repos), C: temp or scratch folders, or the automated teacher calls.
INCLUDE = re.compile(r"^R--(PersonalProject|R-D|ollama)(?!.*(scratch|teacher-workdir))", re.I)
REMINDER = re.compile(r"<(system-reminder|browser_instruction|ide_opened_file|ide_selection|ide_diagnostics)>.*?</\1>", re.S)
# machine calls (teacher grading, smoke tests), not conversations
AUTOMATED = ("Answer the task given on standard input", "You are a strict code reviewer", "Reply with exactly")
SECRETS = [
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(?:-----END [A-Z ]*PRIVATE KEY-----|$)", re.S)),
    ("github-token", re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}")),
    ("anthropic-key", re.compile(r"sk-ant-[A-Za-z0-9_-]{20,}")),
    ("api-key", re.compile(r"\bsk-[A-Za-z0-9]{32,}|AIza[0-9A-Za-z_-]{35}|\bhf_[A-Za-z0-9]{30,}|xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("aws-key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("jwt", re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("url-password", re.compile(r"(?<=://)[^\s:/@\"']+:[^\s@/\"']{3,}(?=@)")),
    ("secret", re.compile(r"(?i)((?:api[_-]?key|secret|token|password|passwd)[\"']?\s?[=:]\s?[\"']?)(?![<{$*]|your|REDACTED)[A-Za-z0-9_\-./+]{16,}")),
    ("short-password", re.compile(r"(?i)(\b(?:password|passwd|pwd|pgpassword)\b[\"']?\s*[:=]\s*[\"']?)(?![<{$*]|your|REDACTED)[^\s\"`,;]{4,}")),
    ("email", re.compile(r"\b[A-Za-z0-9._%+-]+@(?!example\.(?:com|org)\b|anthropic\.com\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
]


LITERALS_FILE = Path(__file__).with_name("redact_literals.local.txt")   # one known secret per line; gitignored, never pushed


def _literals() -> list[str]:
    if not LITERALS_FILE.exists():
        return []
    return sorted({x.strip() for x in LITERALS_FILE.read_text(encoding="utf-8").splitlines() if len(x.strip()) >= 4}, key=len, reverse=True)


def redact(text: str) -> str:
    for lit in _literals():
        text = text.replace(lit, "[REDACTED-known-secret]")
    for kind, rx in SECRETS:
        if rx.groups:                                   # keep the name before the value ("token=" stays)
            text = rx.sub(lambda m, k=kind: m.group(1) + f"[REDACTED-{k}]", text)
        else:
            text = rx.sub(f"[REDACTED-{kind}]", text)
    return text


def title_of(jsonl: Path, first_user: str) -> str:
    t = jsonl.parent / jsonl.stem / "custom-title.json"
    if t.exists():
        try:
            return json.loads(t.read_text(encoding="utf-8")).get("customTitle") or first_user
        except (OSError, ValueError):
            pass
    return first_user


def condense(jsonl: Path) -> tuple[str, str, str, int] | None:
    lines, first, last, first_user = [], "", "", ""
    for raw in jsonl.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            e = json.loads(raw)
        except ValueError:
            continue
        if e.get("type") not in ("user", "assistant") or e.get("isMeta") or e.get("isSidechain"):
            continue
        c = (e.get("message") or {}).get("content")
        parts = [c] if isinstance(c, str) else [b.get("text", "") for b in c or [] if isinstance(b, dict) and b.get("type") == "text"]
        txt = REMINDER.sub("", "\n".join(parts)).strip()
        if not txt or txt.startswith(("<command-", "<local-command", "<task-notification")):
            continue
        ts = (e.get("timestamp") or "")[:16]
        first, last = first or ts, ts or last
        who = "USER" if e["type"] == "user" else "CLAUDE"
        if who == "USER" and not first_user:
            first_user = txt.splitlines()[0][:60]
        lines.append(f"### {who} {ts}\n{redact(txt)}\n")
    if not lines or first_user.startswith(AUTOMATED):
        return None
    title = title_of(jsonl, first_user or jsonl.stem)
    body = (f"# {redact(title)}\n\nsession `{jsonl.stem}` | {first} -> {last} (UTC) | {len(lines)} messages\n\n"
            + "\n".join(lines))
    return title, first, body, len(lines)


def sources() -> dict[str, tuple[str, Path]]:
    """session id -> (project, file); a live session wins over an older exported copy of it."""
    found: dict[str, tuple[str, Path]] = {}
    for p in REPO.rglob("*.jsonl"):
        if "subagents" in p.parts or p.name == "transcript.jsonl" or OUT in p.parents or "tools" in p.parts:
            continue
        found.setdefault(p.stem, ("exported", p))
    if LIVE.exists():
        for proj in LIVE.iterdir():
            if proj.is_dir() and INCLUDE.match(proj.name):
                for p in proj.glob("*.jsonl"):
                    found[p.stem] = (proj.name, p)
    return found


def main() -> None:
    index = []
    for sid, (project, path) in sorted(sources().items()):
        try:
            r = condense(path)
        except OSError:
            continue
        if not r:
            continue
        title, first, body, n = r
        safe = re.sub(r"[^\w\- ]+", "", title, flags=re.U)[:60].strip().replace(" ", "_") or sid[:8]
        dest = OUT / project / f"{(first or '0000-00-00')[:10]}_{safe}_{sid[:8]}.md"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(body, encoding="utf-8")
        index.append((first, project, title, n, dest.relative_to(REPO).as_posix()))
    index.sort(reverse=True)
    rows = "\n".join(f"| {f[:10]} | {p} | [{redact(t)[:70]}]({d}) | {n} |" for f, p, t, n, d in index)
    (OUT / "INDEX.md").write_text(
        f"# All sessions ({len(index)})\n\nUpdated {datetime.now():%Y-%m-%d %H:%M} by tools/sync_sessions.py. Newest first.\n\n"
        f"| started (UTC) | project | session | messages |\n|---|---|---|---|\n{rows}\n", encoding="utf-8")
    print(f"{len(index)} sessions written to {OUT}")


if __name__ == "__main__":
    main()
