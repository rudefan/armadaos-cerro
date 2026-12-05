#!/usr/bin/env python3
"""Bring a pristine linux-7.2.6 tree to the state build-kernel.sh reaches
before *our* patches run, without doing a full 341-patch armadaos replay.

armadaos applies its whole series in order; replaying all of it here would
work but costs time we do not need. Our patches only touch a known set of
files, so applying just the armadaos patches that touch those files gives the
same context around each hunk.

Usage: audit_prepare.py <armadaos-repo> <kernel-tree> <our-patches-dir>
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

DIFF = re.compile(r"^diff --git a/(\S+) b/(\S+)\s*$")


def targets_of(patch_dir: Path) -> set[str]:
    files: set[str] = set()
    for patch in sorted(patch_dir.glob("0*.patch")):
        for line in patch.read_text(encoding="utf-8", errors="replace").splitlines():
            m = DIFF.match(line)
            if m:
                files.add(m.group("b"))
    return files


def touches(patch: Path, targets: set[str]) -> bool:
    try:
        text = patch.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    for line in text.splitlines():
        m = DIFF.match(line)
        if m and m.group("b") in targets:
            return True
    return False


def main() -> int:
    armadaos = Path(sys.argv[1]).resolve()
    kernel = Path(sys.argv[2]).resolve()
    our = Path(sys.argv[3]).resolve()

    targets = targets_of(our)
    print(f"target files in our patches: {len(targets)}")
    for t in sorted(targets):
        print(f"  {t}")

    series = armadaos / "packages/kernel/patches/series"
    patch_dir = series.parent
    names = [n.strip() for n in series.read_text().splitlines()]
    names = [n for n in names if n and not n.startswith("#")]

    selected = [n for n in names if touches(patch_dir / n, targets)]
    print(f"\narmadaos patches touching those files: {len(selected)} of {len(names)}\n")

    applied = failed = 0
    for name in selected:
        proc = subprocess.run(
            ["patch", "-p1", "--batch", "--forward", "-F0", "-i", str(patch_dir / name)],
            cwd=kernel,
            capture_output=True,
            text=True,
        )
        if proc.returncode == 0:
            applied += 1
            print(f"  ok    {name}")
        else:
            failed += 1
            print(f"  FAIL  {name}")
            tail = (proc.stdout or "").strip().splitlines()[-6:]
            for line in tail:
                print(f"        {line}")
            for rej in kernel.rglob("*.rej"):
                rej.unlink()

    print(f"\napplied {applied}, failed {failed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
