#!/usr/bin/env bash
# Prepare an armadaos-freedom checkout for the Nubia Z60 Ultra (cerro / NX721J).
#
#   ./bringup.sh [--dir ~/src/armadaos-freedom] [--check-only]
#
# Does: clone (via gh-proxy), install the device profile, drop the DTS, append the
# 0800-0808 series, then run the kernel host checks. Does NOT touch a phone and does
# NOT build an image - it stops right before the expensive/irreversible parts.
set -euo pipefail

REPO_URL=${REPO_URL:-https://gh-proxy.com/https://github.com/ArmadaOS-Freedom/armadaos-freedom}
DIR=${DIR:-$HOME/src/armadaos-freedom}
HERE=$(cd "$(dirname "$0")" && pwd)
CHECK_ONLY=""

while [ $# -gt 0 ]; do
	case "$1" in
	--dir) DIR=${2:?}; shift 2 ;;
	--check-only) CHECK_ONLY=1; shift ;;
	*) echo "unknown argument: $1" >&2; exit 2 ;;
	esac
done

say() { printf '\n\033[1m== %s\033[0m\n' "$*"; }
have() { command -v "$1" >/dev/null 2>&1; }

say "1/5 preflight"
missing=""
for t in git patch xz python3 tar make; do
	have "$t" || missing="$missing $t"
done
[ -z "$missing" ] || { echo "missing tools:$missing" >&2; exit 1; }
for t in just podman btrfs dtc fdtput skopeo; do
	have "$t" || echo "   warn: $t not found (only needed for the image/EDL step)"
done
df -BG --output=avail "$HOME" 2>/dev/null | tail -1 | awk '{print "   free: "$1}' || true

say "2/5 checkout"
if [ -d "$DIR/.git" ]; then
	echo "   reusing $DIR"
else
	mkdir -p "$(dirname "$DIR")"
	git clone --depth 1 "$REPO_URL" "$DIR"
fi
cd "$DIR"
git rev-parse --short HEAD | sed 's/^/   HEAD /'

say "3/5 device integration"
"$HERE/apply-delta.sh" "$DIR"

say "4/5 patch applicability"
if [ -n "${KERNEL_TREE:-}" ] && [ -f "$KERNEL_TREE/Makefile" ]; then
	for p in "$HERE"/patches/*.patch; do
		name=$(basename "$p")
		if patch -d "$KERNEL_TREE" -p1 --batch --forward -F0 --dry-run --silent <"$p" >/dev/null 2>&1; then
			printf '   %-44s %s\n' "$name" "ok at -F0"
		else
			printf '   %-44s %s\n' "$name" "needs rebase"
		fi
	done
else
	echo "   KERNEL_TREE not set - skipping (point it at a 7.2.6 tree to check)"
fi

if [ -n "$CHECK_ONLY" ]; then
	say "done (check-only)"; exit 0
fi

say "5/5 kernel host checks"
echo "   build-kernel.sh downloads linux-7.2.6 and applies the whole series;"
echo "   the first failure tells you which 08xx hunk needs a rebase."
echo
echo "   cd $DIR && KERNEL_HOST_CHECKS_ONLY=1 bash packages/kernel/scripts/build-kernel.sh"
