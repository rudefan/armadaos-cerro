#!/usr/bin/env python3
"""Report how each cerro patch fares against a checked-out armadaos tree.

For every patch in patches/ this tries a strict ``patch -p1 --forward -F0``
dry run and, for hunks that fail, prints the region of the *current* file
where the hunk's first context line now lives. That is enough to rebuild the
hunk by hand without a local Linux box.

Usage: patch_audit.py <patch-dir> <armadaos-tree> <output.md>
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

FILE_HEADER = re.compile(r"^diff --git a/(?P<a>\S+) b/(?P<b>\S+)$")
HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+\d+(?:,\d+)? @@")
FAILED = re.compile(r"Hunk #(?P<n>\d+) FAILED at (?P<line>\d+)")


def split_files(text: str) -> list[tuple[str, str]]:
    """Split a patch into (target path, body) sections."""
    sections: list[tuple[str, str]] = []
    cur_path = None
    cur: list[str] = []
    for line in text.splitlines(keepends=True):
        m = FILE_HEADER.match(line)
        if m:
            if cur_path is not None:
                sections.append((cur_path, "".join(cur)))
            cur_path = m.group("b")
            cur = [line]
        elif cur_path is not None:
            cur.append(line)
    if cur_path is not None:
        sections.append((cur_path, "".join(cur)))
    return sections


def hunks(body: str) -> list[list[str]]:
    """Split a file section body into hunk line lists (header included)."""
    out: list[list[str]] = []
    cur: list[str] = []
    for line in body.splitlines(keepends=True):
        if HUNK.match(line):
            if cur:
                out.append(cur)
            cur = [line]
        elif cur:
            cur.append(line)
    if cur:
        out.append(cur)
    return out


def first_context(hunk: list[str]) -> str | None:
    for line in hunk[1:]:
        if line.startswith(" ") and line.strip():
            return line[1:].rstrip("\n")
    return None


def show_region(path: Path, needle: str, radius: int = 14) -> list[str]:
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        return [f"    (cannot read {path}: {exc})"]
    hits = [i for i, line in enumerate(lines) if needle.strip() and needle.strip() in line]
    if not hits:
        return [f"    (context line not present: {needle.strip()[:70]!r})"]
    out: list[str] = []
    for idx in hits[:2]:
        start = max(0, idx - radius)
        end = min(len(lines), idx + radius)
        out.append(f"    --- {path.name} lines {start + 1}-{end} ---")
        for n in range(start, end):
            out.append(f"    {n + 1:6d}  {lines[n]}")
    return out


def main() -> int:
    patch_dir = Path(sys.argv[1]).resolve()
    tree = Path(sys.argv[2]).resolve()
    out_path = Path(sys.argv[3]).resolve()

    series_lines = []
    series_file = patch_dir / "series"
    if series_file.is_file():
        for line in series_file.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                series_lines.append(line)

    report: list[str] = ["# cerro patch audit", ""]
    report.append(f"- armadaos tree: `{tree}`")
    report.append(f"- active in series: {', '.join(series_lines) or '(none)'}")
    report.append("")

    for patch in sorted(patch_dir.glob("0*.patch")):
        name = patch.name
        active = name in series_lines
        report.append(f"## {name}")
        report.append(f"status in series: {'ACTIVE' if active else 'deferred'}")
        text = patch.read_text(encoding="utf-8", errors="replace")
        sections = split_files(text)
        report.append(f"files: {len(sections)}")
        for target, _ in sections:
            report.append(f"- `{target}`")
        report.append("")
        report.append("```")
        proc = subprocess.run(
            ["patch", "-p1", "--dry-run", "--verbose", "--forward", "-F0", "-i", str(patch)],
            cwd=tree,
            capture_output=True,
            text=True,
        )
        report.append(proc.stdout.strip())
        if proc.stderr.strip():
            report.append("stderr: " + proc.stderr.strip())
        report.append("```")
        report.append("")

        failed = {int(m.group("n")) for m in FAILED.finditer(proc.stdout)}
        if failed:
            report.append("### failing hunks, current file context")
            report.append("")
            for target, body in sections:
                path = tree / target
                if not path.is_file():
                    continue
                for i, hunk in enumerate(hunks(body), start=1):
                    if i not in failed:
                        continue
                    needle = first_context(hunk)
                    report.append(f"hunk #{i} in `{target}`:")
                    report.append("```")
                    report.extend(show_region(path, needle or ""))
                    report.append("```")
                    report.append("")
        proc_all = subprocess.run(
            ["patch", "-p1", "--dry-run", "--verbose", "--forward", "-F0", "-i", str(patch)],
            cwd=tree,
            capture_output=True,
            text=True,
        )
        applied = len(re.findall(r"Hunk #\d+ (?:succeeded|merged)", proc_all.stdout))
        skipped = len(re.findall(r"Hunk #\d+ ignored", proc_all.stdout))
        report.append(f"summary: {applied} hunks would apply, {skipped} skipped (already applied/reversed), {len(failed)} failed")
        report.append("")

    out_path.write_text("\n".join(report), encoding="utf-8")
    print("\n".join(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
