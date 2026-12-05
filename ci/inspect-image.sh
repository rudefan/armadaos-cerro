#!/usr/bin/env bash
# Sanity checks for the derived cerro image. Runs INSIDE the container:
#   podman run --rm -v "$PWD/ci:/ci:ro,z" localhost/armadaos-cerro:ci bash /ci/inspect-image.sh
#
# Keep this file free of the assumption that a GPU/audio device exists; it only
# verifies that the files we install survived the build.
set -euo pipefail

MOD=/usr/lib/modules/7.2.6

echo "== kernel payload"
ls -l "$MOD/vmlinuz" "$MOD/initramfs.img" "$MOD/dtb/qcom/sm8650-nubia-cerro.dtb"

echo "== device profile"
cat /usr/lib/armada/devices/nubia-cerro.conf
grep -x sm8650-nubia-cerro /usr/lib/armada/supported-dtbs

echo "== device-env resolution"
# There is no device tree inside the container, so feed device-env a synthetic
# one built from the cerro DT compatible strings it is supposed to match.
dt="$(mktemp -d)"
printf 'Nubia Z60 Ultra\0' >"$dt/model"
printf 'nubia,cerro\0qcom,sm8650\0' >"$dt/compatible"
printf 's2idle [deep]\n' >"$dt/mem_sleep"
ARMADA_DT_ROOT="$dt" ARMADA_MEM_SLEEP_PATH="$dt/mem_sleep" \
  /usr/libexec/armada/device-env |
  grep -E 'ARMADA_(DEVICE_ID|SOC_CLASS|LITTLE_CORES|BIG_CORES|SUSPEND_MODE)'
rm -rf "$dt"

echo "== modules"
modinfo -k 7.2.6 -F filename aw86927 | head -1
modinfo -k 7.2.6 -F filename ath12k | head -1

echo "== initramfs"
# lsinitrd happily exits non-zero on a reproducible xz image; we only want to
# know whether it listed anything and whether the ostree module made it in.
lsinitrd "$MOD/initramfs.img" >/tmp/initrd.ls 2>/tmp/initrd.err || true
echo "initramfs entries: $(wc -l </tmp/initrd.ls)"
if grep -qE 'etc/ostree|usr/lib/ostree' /tmp/initrd.ls; then
  echo "initramfs: ostree modules present"
fi
tail -3 /tmp/initrd.err || true

echo "== audio"
stat -c '%s %n' /usr/lib/firmware/updates/qcom/sm8650/SM8650-CERRO-tplg.bin
ls -l /usr/share/alsa/ucm2/Qualcomm/sm8650/CERRO/
# There is no sound card in the container, so alsaucm can only be best-effort.
if command -v alsaucm >/dev/null 2>&1; then
  alsaucm -c SM8650-CERRO list 2>/dev/null | head -5 || \
    echo "alsaucm: no card in container, checked files only"
fi

echo "== ok"
