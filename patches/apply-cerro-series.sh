#!/usr/bin/env bash
# Apply the Nubia Z60 Ultra (cerro, NX721J) kernel delta to an armadaos-freedom
# kernel tree that already has packages/kernel/patches applied.
#
#   usage: ./apply-cerro-series.sh /path/to/linux-7.2.6 [--only 08xx] [--dry-run]
#
# Behaviour: every patch is first tried at -F0 (the strictness armadaos'
# build-kernel.sh enforces), then with `git apply -3` (three-way, needs a git
# work tree). Anything that still fails is reported, not forced: a fuzzed hunk
# in a display patch is how you get a black screen you cannot debug from EDL.
set -uo pipefail

tree=${1:?usage: $0 <linux tree> [--only PREFIX] [--dry-run]}
shift || true
only=""
dry=""
while [ $# -gt 0 ]; do
	case "$1" in
	--only) only=${2:?}; shift 2 ;;
	--dry-run) dry=1; shift ;;
	*) echo "unknown argument: $1" >&2; exit 2 ;;
	esac
done

here=$(cd "$(dirname "$0")" && pwd)
[ -f "$tree/Makefile" ] || { echo "not a kernel tree: $tree" >&2; exit 2; }

ok=""
need=""
bad=""

for p in $(sed -e 's/#.*//' -e '/^[[:space:]]*$/d' "$here/series"); do
	[ -n "$only" ] && case "$p" in "$only"*) : ;; *) continue ;; esac
	echo "== $p"
	if patch -d "$tree" -p1 --batch --forward -F0 --dry-run <"$here/$p" >/dev/null 2>&1; then
		if [ -z "$dry" ]; then
			patch -d "$tree" -p1 --batch --forward -F0 <"$here/$p" >/dev/null
		fi
		echo "   ok (-F0)"
		ok="$ok $p"
	elif git -C "$tree" rev-parse --git-dir >/dev/null 2>&1 &&
		git -C "$tree" apply -3 --whitespace=nowarn --check "$here/$p" >/dev/null 2>&1; then
		if [ -z "$dry" ]; then
			git -C "$tree" apply -3 --whitespace=nowarn "$here/$p"
		fi
		echo "   ok (3-way, still needs a -F0 rebase before shipping)"
		need="$need $p"
	else
		echo "   FAILED - rebase by hand (see README.md 'Rebase recipe')"
		bad="$bad $p"
	fi
done

echo
echo "clean -F0 :${ok:- none}"
echo "3-way only:${need:- none}"
echo "failed    :${bad:- none}"
[ -z "$bad" ] || exit 1
