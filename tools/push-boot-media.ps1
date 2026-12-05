# push-boot-media.ps1 -- copy the cerro boot media onto the phone's ESP
#
# Run this from Windows with the phone booted into AERA Recovery (adb reachable,
# root shell). It does NOT partition and does NOT flash anything: it only copies
# files into the existing `esp` partition and reboots nothing.
#
#   .\tools\push-boot-media.ps1 -Media .\build\cerro-boot-media
#
# `-Media` must point at a directory containing either
#   cerro-esp.tar.gz            (from the boot-media CI artifact), or
#   EFI/ loader/                (an already extracted tree)
#
# Partitioning is deliberately out of scope: shrinking userdata wipes Android.
# If the `esp` partition does not exist yet, this script stops and tells you
# what to do (see boot-chain.md step 1).

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$Media,
    [string]$Serial = "",
    [string]$MountPoint = "/tmp/esp",
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

function Say($m) { Write-Host "[cerro] $m" }

function Adb {
    param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Args)
    $base = @()
    if ($Serial) { $base += @("-s", $Serial) }
    $out = & adb @base @Args 2>&1
    if ($LASTEXITCODE -ne 0) { throw "adb $($Args -join ' ') failed: $out" }
    return $out
}

# --- sanity ---------------------------------------------------------------
if (-not (Get-Command adb -ErrorAction SilentlyContinue)) {
    throw "adb not found in PATH. Install platform-tools first."
}

$Media = (Resolve-Path $Media).Path
$tarball = Join-Path $Media "cerro-esp.tar.gz"
$tree = Join-Path $Media "EFI"
if (-not (Test-Path $tarball) -and -not (Test-Path $tree)) {
    throw "$Media contains neither cerro-esp.tar.gz nor EFI/. Point -Media at the unpacked CI artifact."
}

Say "device: $(Adb shell 'getprop ro.product.device' | Out-String).Trim()"
$uid = (Adb shell 'id -u' | Out-String).Trim()
if ($uid -ne "0") { throw "adb shell is not root (uid=$uid). AERA Recovery should be rooted." }

# --- does the ESP exist? ---------------------------------------------------
$espDev = "/dev/block/by-name/esp"
$hasEsp = ((Adb shell "test -e $espDev && echo yes || echo no") | Out-String).Trim()
if ($hasEsp -ne "yes") {
    Write-Host @"
[cerro] The 'esp' partition does not exist yet.

Creating it means shrinking userdata, which formats Android's data partition.
That is a one-way, data-destroying step, so this script will not do it for you.

Follow boot-chain.md step 1 (AERA Recovery):
  sgdisk --print /dev/block/sda            # confirm userdata is sda12
  # shrink userdata, then:
  #   sda13 -> 512 MiB, type EF00, label esp
  mkfs.vfat -F 32 -n ESP $espDev

Then re-run this script.
"@
    exit 2
}

# --- mount ----------------------------------------------------------------
Say "mounting $espDev at $MountPoint"
Adb shell "mkdir -p $MountPoint"
$mounted = ((Adb shell "mountpoint -q $MountPoint && echo yes || echo no") | Out-String).Trim()
if ($mounted -ne "yes") { Adb shell "mount $espDev $MountPoint" }

# --- copy -----------------------------------------------------------------
if (Test-Path $tarball) {
    $size = (Get-Item $tarball).Length
    Say ("pushing cerro-esp.tar.gz ({0:N1} MB)" -f ($size / 1MB))
    if ($DryRun) { Say "dry run: would adb push + tar -xzf"; exit 0 }
    Adb push $tarball "/tmp/cerro-esp.tar.gz"
    # --no-same-owner: the tarball was made on the runner, owners are irrelevant
    Adb shell "tar -xzf /tmp/cerro-esp.tar.gz -C $MountPoint --no-same-owner && sync"
    Adb shell "rm -f /tmp/cerro-esp.tar.gz"
} else {
    Say "pushing extracted tree from $tree"
    if ($DryRun) { Say "dry run: would adb push <tree>"; exit 0 }
    # one push per directory keeps adb from re-walking the whole tree each call
    foreach ($d in @("EFI/BOOT", "EFI/linux", "loader/entries")) {
        Adb shell "mkdir -p $MountPoint/$d"
        Adb push (Join-Path $Media $d) "$MountPoint/$(Split-Path $d -Parent)" | Out-Null
    }
    Adb push (Join-Path $Media "loader/loader.conf") "$MountPoint/loader/loader.conf" | Out-Null
    Adb shell "sync"
}

# --- verify ---------------------------------------------------------------
Say "on-device listing:"
Adb shell "find $MountPoint -maxdepth 3 -type f -exec ls -l {} +" | ForEach-Object { "    $_" }

$want = "EFI/linux/Image", "EFI/linux/sm8650-nubia-cerro.dtb", "EFI/linux/initramfs.img", "EFI/linux/bootaa64.efi", "loader/loader.conf", "loader/entries/cerro.conf"
$missing = @()
foreach ($w in $want) {
    $r = ((Adb shell "test -s $MountPoint/$w && echo yes || echo no") | Out-String).Trim()
    if ($r -ne "yes") { $missing += $w }
}
if ($missing.Count) { throw "missing on ESP: $($missing -join ', ')" }

Say "syncing and unmounting"
Adb shell "sync; umount $MountPoint"

Write-Host @"
[cerro] done.

Next:
  1. flash the UEFI boot image to boot_a (only the first time):
       fastboot flash boot_a boot-uefi-cerro.img
  2. reboot; the BootMenu should offer Linux -> systemd-boot -> cerro entry
  3. it stops in the initramfs shell (rd.break=pre-mount). Collect:
       dmesg | grep -iE 'rm692|dsi|drm|panel|goodix|ath12k'
       cat /sys/class/drm/card0-*/modes | head
     and send the output back.
"@
