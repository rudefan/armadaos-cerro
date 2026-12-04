#!/usr/bin/env bash
# Turn the upstream cerro DTS (ycrrongos/SM8650-mainline_linux-cerro) into the
# ArmadaOS variant that belongs at packages/kernel/dts/sm8650-nubia-cerro.dts.
#
#   ./prepare-dts.sh <upstream-sm8650-nubia-cerro.dts> [output.dts]
#
# What it changes (and why):
#   1. drops chosen/bootargs   -- ArmadaOS supplies the command line from the
#      boot chain (kShimC pack_boot fdtput, or bootc/systemd-boot), and the
#      upstream line carries cerro_dtb=disp-on-oldsetup, a debug hook that
#      depends on the Android display setup left by the stock ABL.
#   2. adds rotation = <90> on the panel -- the OLED is native portrait
#      (1116x2480); the DPU scans it out landscape, same as sm8650-ayaneo-ps2.
#      Flip to <270> if the image comes up upside down on hardware.
#
# It deliberately does NOT touch anything else: display, touch, PCIe, audio,
# IPA and charger nodes stay byte-identical to the upstream port so the kernel
# patch set keeps matching.
set -euo pipefail

src=${1:?usage: prepare-dts.sh <upstream dts> [output dts]}
dst=${2:-sm8650-nubia-cerro.dts}

[[ -r $src ]] || { echo "cannot read $src" >&2; exit 1; }

work=$(mktemp)
trap 'rm -f "$work" "$work.new"' EXIT
cp -- "$src" "$work"

# 1. remove the upstream bootargs line (chosen node itself stays)
sed -i '/^[[:space:]]*bootargs[[:space:]]*=/d' "$work"

# 2. panel rotation, inserted right after the TE GPIO line of panel@0
if ! grep -q 'rotation[[:space:]]*=' "$work"; then
	awk '
		{ print }
		/te-gpios[[:space:]]*=[[:space:]]*<&tlmm 86/ && !done {
			print ""
			print "\t\t/* Native portrait OLED; DPU scans out landscape. */"
			print "\t\trotation = <90>;"
			done = 1
		}
	' "$work" >"$work.new"
	mv -- "$work.new" "$work"
fi

mv -- "$work" "$dst"
trap - EXIT

# sanity checks
grep -q 'model = "Nubia Z60 Ultra"' "$dst" || { echo "FAIL: model string changed" >&2; exit 1; }
grep -q 'rotation = <90>' "$dst" || { echo "FAIL: rotation not inserted" >&2; exit 1; }
! grep -q 'cerro_dtb=disp-on-oldsetup' "$dst" || { echo "FAIL: debug cmdline still present" >&2; exit 1; }

echo "wrote $dst"
echo
echo "diff against upstream:"
diff -u -- "$src" "$dst" || true
