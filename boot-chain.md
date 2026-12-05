# 启动链落地：HyperOS → ArmadaOS Freedom

机器状态：**BL 已解锁 + HyperOS 4**。这是好起点 —— 既不用碰社区那套泄露 `abl.img`，
也还留着原厂 Android 可以回退。

两条路，先后关系是「A 验证、B 产品化」：

- **A. EDK2 UEFI + bootc**：拿现成的 [param0/Nubia-Z60-Ultra-UEFI](https://github.com/param0/Nubia-Z60-Ultra-UEFI)
  当 boot 载荷，ESP 上放我们的内核/DTB/initramfs，先证明「这块屏能亮、触摸能用、WiFi 能连」。
  不改分区表，随时能刷回 Android。
- **B. kShimC + ARMADA_BOOT**：ArmadaOS 自己的双启动方案（菜单画在 boot_a，内核/DTB/initramfs
  放独立分区，按机型验签更新）。要改 kShimC 源码，是后面的事。

先做 A。A 不通，B 没有任何意义。

> 你手上没有 Linux 机器（Windows + 一台 2 核 1 GB 的 VPS）。内核在 GitHub Actions 上交叉编译，
> 步骤见 [`BUILD.md`](BUILD.md)。下面第 2 节用到的 `vmlinuz` / `dtb` 就来自那里的 artifact。

---

## 0. 先备份（一次，别省）

要留住的东西，按重要性：

| 分区 | 为什么 |
| --- | --- |
| `abl_a` / `abl_b` | 引导加载器。砖了只能靠它 |
| `boot_a` / `boot_b` | 当前 HyperOS 内核 + ramdisk，回退用 |
| `vbmeta` / `vbmeta_system` | AVB 元数据，BL 已解锁时是 orange 状态，但刷回时要一致 |
| `dtbo_a` / `dtbo_b` | 覆盖层，cerro 的显示参数可能在里面 |
| `persist` | 传感器校准、WiFi MAC、触摸校准。**丢了不可恢复** |

```bash
# 有 root（HyperOS 上装 KernelSU/Magisk）时最省事：
adb shell su -c 'dd if=/dev/block/by-name/persist of=/sdcard/persist.img'
adb pull /sdcard/persist.img
# 没有 root：走 EDL（9008），edl 工具在 param0 仓库的说明里有用法
edl r persist persist.img      # 分区名按机型，先 edl printgpt 确认
```

> `persist` 和 `abl` 各留两份，一份放电脑、一份放网盘。这两个是「刷坏了还有救」的全部底气。

## 1. 刷 UEFI（路线 A 的第一步）

1. 到 param0/Nubia-Z60-Ultra-UEFI 的 Release 拿 cerro 的 UEFI 镜像（`uefi.img` / `boot.img`，
   文件名以仓库为准）。
2. 刷之前确认能进 9008：关机 → 按住**音量上+音量下**插 USB，设备管理器出现 `QUSB_BULK`。
   进得去再动手。
3. 刷入（两种都行，优先按仓库文档来）：
   ```bash
   fastboot flash boot uefi.img        # BL 已解锁，boot 槽可写
   # 或按仓库说明走 EDL
   ```
4. 重启进 UEFI 菜单。**验收点**：菜单能显示、音量键能选、能识别出内部存储。
   此时 Android 还在（UEFI 只是替换了 boot 分区的载荷），从菜单能回 Android。

如果这一步屏幕就是黑的，先停下 —— 说明 UEFI 的显示路径没跑通，后面的内核工作无从验证。

## 2. 准备启动介质（ESP）

### 2.1 ESP 分区本身

Z60 Ultra 出厂没有 ESP（全盘给 Android）。param0 的 UEFI 流程是在 AERA Recovery 里
**缩小 userdata** 后新建一个 512 MiB 的 `esp`（`sda13`，GPT 类型 `EF00`）。

> ⚠️ 缩小 userdata 会格式化 Android 的 data 分区，**先备份**。

```bash
# AERA Recovery（root，adb 可达）
adb shell "sgdisk --print /dev/block/sda"        # 确认 userdata 是 sda12
# 缩小 userdata 后新建 sda13：512M，type EF00，name esp
adb shell "mkfs.vfat -F 32 -n ESP /dev/block/by-name/esp"
```

顺手把 Android 的 boot/recovery 备份进 ESP（UEFI 菜单能直接切回 Android）：

```bash
adb shell "mkdir -p /tmp/esp && mount /dev/block/by-name/esp /tmp/esp"
adb shell "mkdir -p /tmp/esp/EFI/android /tmp/esp/EFI/recovery"
adb shell "dd if=/dev/block/by-name/boot_a     of=/tmp/esp/EFI/android/boot.img     bs=4M"
adb shell "dd if=/dev/block/by-name/recovery_a of=/tmp/esp/EFI/recovery/recovery.img bs=4M"
adb shell "sync; umount /tmp/esp"
```

### 2.2 启动文件（CI 已经做好了）

`.github/workflows/boot-media.yml` 直接从我们推的镜像里抽出内核、DTB、initramfs 和
systemd-boot，装成一棵 ESP 树：

```
EFI/BOOT/BOOTAA64.EFI                       # systemd-boot
EFI/linux/bootaa64.efi                      # UEFI 的 BootMenu 链式加载这个
EFI/linux/Image                             # armadaos 内核（raw Image，78 MB）
EFI/linux/sm8650-nubia-cerro.dtb
EFI/linux/initramfs.img                     # dracut 产物（24 MB）
loader/loader.conf
loader/entries/cerro.conf                   # rd.break=pre-mount，进 initramfs shell
loader/entries/cerro-root.conf              # 装好根之后用
```

下载 artifact `cerro-boot-media`（含 `cerro-esp.tar.gz` 与 `SHA256SUMS`）后，在 Windows 上：

```powershell
.\tools\push-boot-media.ps1 -Media .\cerro-boot-media
```

脚本只往已存在的 ESP 里拷文件，**不分区、不刷 anything**；ESP 不存在时会停下并给出分区步骤。

`cerro.conf` 用 `rd.break=pre-mount` 是故意的：现在还没有 ArmadaOS 根，先停在 initramfs
里拿 shell 看 dmesg —— M0 要的证据就在里面。`cerro-root.conf` 是给第 4 步之后用的。

> 没用 armadaos 自带的 `kargs.d/10-armada.toml`（`quiet loglevel=3`）：它会把要看的 probe
> 失败全吞掉。屏亮了以后再用正式 cmdline。

## 3. 第一次启动要看什么

串口（如果 UEFI 暴露了）或者 `pstore`/屏幕上的 kernel log，按这个顺序对：

```bash
dmesg | grep -Ei 'rm692h0|msm_dsi|drm.*Initialized|panel'
#   期望：panel-raydium-rm692h0 ... probed；[drm] Initialized msm 1.12.0
dmesg | grep -Ei 'goodix|berlin'
#   期望：goodix_berlin_spi ... probe；input device 出现
dmesg | grep -Ei 'ath12k|wcn7850'
#   期望：ath12k_pci 0000:01:00.0: ... device 17cb:1107
dmesg | grep -Ei 'battmgr|pmic_glink'
#   期望：没有 -ENOENT / PDR timeout
```

前两条过 = 屏和触摸在 Linux 下是活的，M0/M1 达成。第三条（WiFi）是内核移植里最脆的一环
（`pcie-qcom.c` 那 415 行硬编码微码序列），第四条决定能不能正常充电/看电量。

## 4. 装上 ArmadaOS 根系统

内核能起来、能进 initramfs 之后，再考虑装根：

```bash
# 在 UEFI 引导的 Linux 环境里（Arch live 或 Fedora live，arm64）
bootc install to-disk /dev/sdX
```

细节（`--filesystem btrfs`、`--wipe`、目标盘选择）按 bootc 版本文档来 —— 这一步会**抹掉
你选中的整块盘**，先确认盘符不是 `sda`（UFS 是 `sda`，microSD/USB 才是 `sdb`）。

> ArmadaOS 官方镜像没有 cerro 的 EDL 包（`edl-devices.json` 里没有这个机型），所以走不了
> 「Windows 安装器一键装」。路线 A 的意义就是在没有官方包的情况下，用通用 bootc 把根装上去。

## 5. 路线 B 要动的地方（产品化，后面再做）

| 位置 | 改动 |
| --- | --- |
| `devices/lenovo-tb323fu/boot/kshim-success-source/src/core/platform.c` | `enum device_board` 加 `CERRO`，名称表/`known_board`/`settings_board_name` 各加一条 |
| 同目录 `configs/` | 新增 `cerro_android_defconfig`（面板旋转、按键、UFS 参数） |
| `build_files/edl-devices.json` | 加 `CERRO` profile，`compatible.device` 用 DTS 里的 `nubia,cerro` |
| `build_files/armada_boot_install.py` | `_MODELS` 加 `"CERRO"` |
| Windows 安装器仓库 | 机型注册 + 固件打包（不在本仓库） |
| `docs/edl-package.zh-CN.md` 的约定 | 新机型初期只能出「首次安装包」，不能声明 offline-upgrade |

kShimC 的 board 号是**设置区里写死的**（`boot_settings_effective_board`），不是扫硬件识别的 ——
所以新增机型必须同时给 `settings/info` 的板号、`edl-devices.json`、`_MODELS` 三处，
漏一处就是「刷进去但菜单认不出这台机」。

## 6. 回退

- 任何阶段想回 Android：`fastboot flash boot <备份的 boot_a.img>`（UEFI 只占了 boot 分区）。
- 分区表没动过，所以不用重刷 super。
- 真进不去 bootloader：9008 + 备份的 `abl_a` / `persist` 恢复。
