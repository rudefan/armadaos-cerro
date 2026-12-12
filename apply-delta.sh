#!/usr/bin/env bash
# Install the Nubia Z60 Ultra (cerro) delta into an armadaos-freedom checkout.
#
#   ./apply-delta.sh /path/to/armadaos-freedom
#
# Idempotent: re-running only adds what is missing. Used by bringup.sh and by
# .github/workflows/build-kernel.yml, so CI and a local tree get the same edits.
set -euo pipefail

TREE=${1:?usage: $0 <armadaos checkout>}
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$TREE"
[ -f Justfile ] && [ -d packages/kernel ] || { echo "not an armadaos checkout: $TREE" >&2; exit 2; }

install -Dm644 "$HERE/nubia-cerro.conf" system_files/usr/lib/armada/devices/nubia-cerro.conf
echo "   + system_files/usr/lib/armada/devices/nubia-cerro.conf"

install -Dm644 "$HERE/sm8650-nubia-cerro.dts" packages/kernel/dts/sm8650-nubia-cerro.dts
echo "   + packages/kernel/dts/sm8650-nubia-cerro.dts"

if [ -f system_files/usr/lib/armada/supported-dtbs ] &&
	! grep -qx 'sm8650-nubia-cerro' system_files/usr/lib/armada/supported-dtbs; then
	printf 'sm8650-nubia-cerro\n' >>system_files/usr/lib/armada/supported-dtbs
	echo "   + supported-dtbs entry"
fi

if ! grep -q 'nubia-cerro' system_files/usr/libexec/armada/device-env; then
	if git apply --check "$HERE/0001-device-env-add-nubia-cerro.patch" 2>/dev/null; then
		git apply "$HERE/0001-device-env-add-nubia-cerro.patch"
		echo "   + device-env profile dispatch (git apply)"
	elif patch -p1 --batch --forward -F0 --silent <"$HERE/0001-device-env-add-nubia-cerro.patch" 2>/dev/null; then
		echo "   + device-env profile dispatch (patch -p1)"
	else
		echo "   ! device-env patch does not apply - rebase 0001 by hand" >&2
	fi
else
	echo "   = device-env already patched"
fi

# Fallback: the upstream device-env dispatches on the DT model string. If the
# 0001 patch did not apply (layout drift), insert the arm right after the
# TB710FU case so the cerro profile actually loads.
if ! grep -q 'nubia-cerro' system_files/usr/libexec/armada/device-env; then
	sed -i '/TB710FU)") profile=lenovo-tb710fu/a\    "Nubia Z60 Ultra") profile=nubia-cerro ;;' \
		system_files/usr/libexec/armada/device-env &&
		grep -q 'nubia-cerro' system_files/usr/libexec/armada/device-env &&
		echo "   + device-env profile dispatch (sed fallback)"
fi

for p in "$HERE"/patches/*.patch; do
	install -m644 "$p" "packages/kernel/patches/$(basename "$p")"
done
echo "   + $(ls "$HERE"/patches/*.patch | wc -l) kernel patches"

series=packages/kernel/patches/series
if ! grep -q 'Nubia Z60 Ultra (cerro, SM8650)' "$series"; then
	printf '\n# Nubia Z60 Ultra (cerro, SM8650)\n' >>"$series"
fi
while IFS= read -r line; do
	[ -n "$line" ] || continue
	case "$line" in \#*) continue ;; esac
	grep -qxF "$line" "$series" || printf '%s\n' "$line" >>"$series"
done <"$HERE/patches/series"
echo "   = series synced"

overrides=packages/kernel/config/armada-kernel.config.overrides
if ! grep -q 'DRM_PANEL_RAYDIUM_RM692H0' "$overrides"; then
	cat >>"$overrides" <<'EOF'

# Nubia Z60 Ultra (cerro, SM8650)
CONFIG_DRM_PANEL_RAYDIUM_RM692H0=y
CONFIG_ATH12K=m
CONFIG_INPUT_AW86927=m
CONFIG_BTRFS_FS=y
CONFIG_BTRFS_FS_POSIX_ACL=y
EOF
	echo "   + kernel config overrides"
fi
if ! grep -q 'USB_CONFIGFS_ACM' "$overrides"; then
	cat >>"$overrides" <<'EOF'
CONFIG_USB_CONFIGFS_ACM=y
CONFIG_USB_CONFIGFS_SERIAL=y
CONFIG_USB_CONFIGFS_RNDIS=y
CONFIG_USB_CONFIGFS_F_FS=y
CONFIG_USB_LIBCOMPOSITE=y
EOF
	echo "   + usb gadget overrides"
fi
if ! grep -q 'USB_DWC3_QCOM' "$overrides" || ! grep -q 'PHY_QCOM_SNPS_FEMTO_V2=y' "$overrides"; then
	cat >>"$overrides" <<'EOF'
CONFIG_USB_DWC3=y
CONFIG_USB_DWC3_QCOM=y
CONFIG_USB_DWC3_DUAL_ROLE=y
CONFIG_USB_GADGET=y
CONFIG_PHY_QCOM_USB_SNPS_FEMTO_V2=y
CONFIG_PHY_QCOM_QMP_USB=y
CONFIG_TYPEC=y
CONFIG_EXTCON=y
CONFIG_PHY_QCOM_EUSB2_REPEATER=y
EOF
	echo "   + dwc3/phy builtin overrides"
fi
if ! grep -q 'SPI_QCOM_GENI' "$overrides"; then
	cat >>"$overrides" <<'EOF'
CONFIG_QCOM_GENI_SE=y
CONFIG_SPI_QCOM_GENI=y
CONFIG_TOUCHSCREEN_GOODIX_BERLIN_CORE=y
CONFIG_TOUCHSCREEN_GOODIX_BERLIN_SPI=y
EOF
	echo "   + geni spi / goodix berlin overrides"
fi
if ! grep -q 'cerro: module BTF must be off' "$overrides"; then
	cat >>"$overrides" <<'EOF'
# cerro: module BTF must be off
# Module BTF from this tree fails validation ("BPF: Invalid name") and makes
# every modprobe fail with EINVAL, so no module ever loads.  Keep it off.
CONFIG_DEBUG_INFO_BTF=n
CONFIG_DEBUG_INFO_BTF_MODULES=n
EOF
	echo "   + disable module BTF"
fi

# build-kernel.sh merges overlays AFTER config/armada-kernel.config.overrides,
# so anything armadaos sets (BTF=y, goodix=m, ...) wins over us.  Make our
# fragment the last one: it is the only way to force =y / =n.
kb=packages/kernel/scripts/build-kernel.sh
if [ -f "$kb" ] && grep -q 'cat "${KCONFIG_OVERRIDES}" "${overlay_frags\[@\]}"' "$kb"; then
	sed -i 's|cat "${KCONFIG_OVERRIDES}" "${overlay_frags\[@\]}"|cat "${overlay_frags[@]}" "${KCONFIG_OVERRIDES}"|' "$kb"
	echo "   + config fragment order: ours last"
fi

echo "   done: $TREE"
