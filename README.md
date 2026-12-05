# Nubia Z60 Ultra（cerro / NX721J）适配 ArmadaOS Freedom

> 目标：把 Z60 Ultra 做成一台能跑 Steam 游戏模式的 ArmadaOS Freedom 设备（内核 + 设备配置 + 启动链）。
> 仓库：https://github.com/ArmadaOS-Freedom/armadaos-freedom
> 本文档 = 可行性与落地方案；同目录附可直接使用的文件（配置、DTS、device-env 补丁、9 段内核补丁），见文末「产物」。

---

## 状态：内核已构建通过（2026-12-05）

- CI：[build-kernel #21](https://github.com/rudefan/armadaos-cerro/actions/runs/47378397449) ✅ 全绿，47.8 分钟
- 产物：`armada-kernel-7.2.6.tar.zst`（46.3 MB，sha256 `ada01de39699e1dae7aa1b92e66e511511a37dc1dfdd51799762f9924c7a6709`）
- 内容：`lib/modules/7.2.6/{vmlinuz, dtb/qcom/sm8650-nubia-cerro.dtb, kernel/..., extra/aw882xx/...}`
- 341 条补丁 0 失败；`CONFIG_DRM_PANEL_RAYDIUM_RM692H0=y`、`CONFIG_DRM_MSM=y`，ath12k / aw86927 / qcom_battmgr / ipa / aw882xx 均为模块
- DTB 抽查：含 `raydium,rm692h0`、`zte,bf068-rm692h0`、`nubia,cerro`、`goodix,gt9916`、`SM8650-CERRO`、`qcom,te-source = "mdp_vsync_p"`、`rotation`
- armadaos 已 pin 在 `06d4485ca6470c15eedc0becd9bb14fb3a7e7062`（2026-12-01），构建可复现

## 状态：补丁 rebase + 音频 + 启动介质（2026-12-05 晚）

- **补丁**：`patches/series` 现在 5 段生效（0800 面板、0803 WCN7850、0804 pmic_glink、
  0805 battmgr、0807 IPA），真实构建里 `341 → 346` 条补丁 0 失败。
  - 0801 删除：8/8 hunk 都是 already-applied（armadaos 自己有等价 DPU 清扫）
  - 0802 删除：armadaos 的 `msm_dp_bridge_mode_valid()` 已实现 `is_yuv_420` 逻辑，
    只剩「YUV420 独立 link clock」这一 DP-only 微调，已记录待上游
  - 0806 待重写：armadaos 把 `aw86927.c` 改成 aw8693x 通用驱动（`play_sine(level)`），
    我们的自定义波形要按新 API 重写；触觉不影响 M0–M3
  - 0808 已 rebase 到 24/25（剩 `csiphy_init` 一段），相机 P3，暂不启用
  - 审计在 CI 里做：`.github/workflows/patch-audit.yml`，报告写 `ci/last-audit.md`
- **音频**：拓扑 `SM8650-CERRO-tplg.bin`（14,908 B，SD1 + AMIC1）与 UCM2
  （`SM8650-CERRO.conf` / `HiFi.conf` / `VoiceCall.conf`）打包进镜像，
  见 [`audio/README.md`](audio/README.md)；来源是 param0 的 Arch 移植
- **启动介质**：`.github/workflows/boot-media.yml` 从镜像抽出内核/DTB/initramfs +
  systemd-boot，产出 `cerro-boot-media` artifact（`cerro-esp.tar.gz` 45 MB，含
  `EFI/linux/{Image,sm8650-nubia-cerro.dtb,initramfs.img,bootaa64.efi}` 与
  `loader/entries/{cerro.conf,cerro-root.conf}`）；Windows 侧用
  [`tools/push-boot-media.ps1`](tools/push-boot-media.ps1) 推进 ESP，
  步骤见 [`boot-chain.md`](boot-chain.md) 第 2 节
- **kShimC 预研**：[`docs/kshimc-cerro.md`](docs/kshimc-cerro.md) 列出加一块板子要改的
  6 处（枚举/判定、名称表、settings 落点、defconfig、打包、系统注册）与 3 个必须实物
  才能验的未知

## 状态：镜像已构建并推送（2026-12-05）

- CI：[build-image #4](https://github.com/rudefan/armadaos-cerro/actions/runs/47457877151) ✅ 全绿（约 7 分钟）
- 产物：`ghcr.io/rudefan/armadaos-cerro:testing`，当前 digest `sha256:961de9899c858df2607031a309021046988b08e720e72a7e0f3ebb02c88741b6`（[build-image #10](https://github.com/rudefan/armadaos-cerro/actions/runs/47467177689)，含 5 段补丁内核 + cerro 音频；历史 digest `sha256:bf2d292f…` 是 4 段补丁版）
- 做法：`ci/Containerfile.cerro` 以官方 `ghcr.io/armadaos-freedom/armadaos-freedom:testing` 为基座（不用 fork），整体替换 `/usr/lib/modules/7.2.6`、`depmod`、装 `nubia-cerro.conf`、追加 `supported-dtbs`，再按上游参数重跑 dracut，最后 `bootc container lint`
- 镜像内实测：`vmlinuz` 78,612,992 B、`initramfs.img` 24,369,428 B、`dtb/qcom/sm8650-nubia-cerro.dtb` 141,302 B；`device-env` 解析出 `ARMADA_DEVICE_ID=nubia-cerro`、`SM8650`
- 注意：容器里跑 `modinfo aw86927` 会报 not found，这是假警报——容器共享宿主机内核，`modinfo` 去 `/lib/modules/$(uname -r)` 找；模块本身在 `kernel/drivers/input/misc/aw86927.ko`
当时生效的是 4 段补丁；后续 rebase 后变为 5 段（补上 battmgr），详见上面的状态段。

---
## 0. 结论先说

**可行，而且比想象中省事。**

理由：

1. Z60 Ultra 已有两份成熟的上游移植，不用从零写驱动：
   - `ycrrongos/SM8650-mainline_linux-cerro`：mainline 7.2-rc5 的完整 delta，33 个文件、DTS 38 KB、新的 `panel-raydium-rm692h0` 驱动；
   - `param0/Nubia-Z60-Ultra-ArchLinuxARM` + `Nubia-Z60-Ultra-UEFI`：同一台机器上已经跑通 Fedora/Arch 用户空间（120 Hz、触摸、WiFi7、扬声器、电池、USB-C、LTE）。
2. ArmadaOS 不是通用发行版裁剪，它的「机型」本来就是一条数据 + 一份 DTS + 一段内核补丁；而且它的统一内核已经支持 SM8650 手持设备（`sm8650-ayaneo-ps2.dts`、`sm8650-konkr-pf.dts`、`sm8650-lenovo-tb710fu.dts`），**包括竖屏面板 `rotation = <90>` 的先例**（Pocket S2）。
3. 主要工作量集中在「把 cerro 的 151 KB 补丁 rebase 到 armadaos 的 linux-7.2.6」，而不是架构设计。

**但不建议一步到位做「官方安装器 + EDL 包」**。先走 `bootc install` + 现成 EDK2 UEFI 把系统跑起来，再补 kShimC 板级支持产品化（见第 5 节）。

粗估（1 人、有真机）：

| 阶段 | 内容 | 估时 |
|---|---|---|
| A | 内核 delta rebase + 首次亮屏 | 3–5 天 |
| B | 用户空间配置 + Steam 会话跑起来 | 2–3 天 |
| C | WiFi/BT/音频/电池/合盖休眠 | 3–5 天 |
| D | 产品化（kShimC 板级 + EDL 包 + 安装器） | 2–3 周 |

---

## 1. 目标机事实（已核实部分）

| 项 | 值 | 来源 |
|---|---|---|
| SoC | SM8650（骁龙 8 Gen 3） | DTS `compatible = "nubia,cerro", "qcom,sm8650"` |
| CPU | cpu0-1 A520 / cpu2-6 A720 / cpu7 X4 | `sm8650.dtsi` 已核实 |
| GPU | Adreno 750（mainline msm/adreno 已支持） | — |
| 面板 | 6.8" 1116×2480 @120 Hz，Raydium RM692H0（`zte,bf068-rm692h0`），单 DSI 4 lane，CMD 模式 + DSC，TE 走 GPIO86 | cerro DTS |
| 触摸 | Goodix GT9916（`goodix,brl-d`，SPI4，reset GPIO161 / irq GPIO162） | cerro DTS |
| WiFi/BT | WCN7850（PCIe `17cb:1107` + `qcom,wcn7850-bt`） | cerro DTS |
| 音频 | 2× AW88261（I2S0）+ WCD9395 codec + USBSS | cerro DTS |
| 电池/充电 | ADSP `charger_pd` + `qcom_battmgr` | cerro DTS 注释 |
| 触觉 | AW86927 | 补丁 33 |
| 解锁 | 官方不支持；有泄露工程 abl + EDL 工具链可解锁 | 社区资料 |
| 现有系统 | mainline + UEFI(EDK2) 三启动，可作 bring-up 载体 | param0 仓库 |

**关键差异（相对 ArmadaOS 现有三款联想平板）**：竖屏手机、无内置手柄、无风扇、无加速度计（LSM6DSO 在 ADSP，mainline 无驱动）、有 LTE。

---

## 2. ArmadaOS 的「机型」到底由什么组成

一个机型 = 下面 6 处，缺一处就只是「能启动」，不是「被支持」：

| # | 位置 | 作用 | 本次是否要改 |
|---|---|---|---|
| 1 | `packages/kernel/dts/<board>.dts` | 板级设备树，构建脚本自动拷入内核树并登记 Makefile | ✅ 新增 |
| 2 | `packages/kernel/patches/*.patch` + `patches/series` | 内核 delta（驱动/子系统修复） | ✅ 新增一段 |
| 3 | `system_files/usr/lib/armada/devices/<profile>.conf` | 机型参数（核心分配、触摸名、旋转策略…） | ✅ 新增 |
| 4 | `system_files/usr/libexec/armada/device-env` | 按 DT `model` / `compatible` 选 profile | ✅ 加一条 |
| 5 | `system_files/usr/lib/armada/supported-dtbs` | 允许安装/更新的 DTB 白名单（安装器用） | ✅ 加一行 |
| 6 | `build_files/edl-devices.json` + kShimC 板级 + Windows 安装器 | EDL 首装 / OTA / 双启动菜单 | ⏳ 第二阶段 |

第 6 项里 kShimC 需要：`enum device_board` 新成员、名称表、`known_board()`、settings 区、UFS 读写分支、runtime defconfig、`pack_boot.py` 机型化、`armada_boot_install.py` 的 `_MODELS`。这是「产品化」成本，不是「能跑」成本。

---

## 3. 内核移植（核心工作）

### 3.1 目标树

`linux-7.2.6` + `packages/kernel/patches/series`（390 条）+ `config/armada-kernel.config.overrides`。

cerro 的补丁基线是 `v7.2-rc5`，中间隔了 rc6/rc7/7.2 正式版，drm/msm 与 pcie-qcom 是冲突高发区。

### 3.2 33 个文件的处置

| 优先级 | 文件（相对内核树） | 作用 | 处置 |
|---|---|---|---|
| P0 | `arch/arm64/boot/dts/qcom/sm8650-nubia-cerro.dts` | 板级 DTS | 落到 `packages/kernel/dts/`（不写成 patch） |
| P0 | `drivers/gpu/drm/panel/panel-raydium-rm692h0.c` (+Kconfig/Makefile) | 面板驱动（新） | 带进，Kconfig 合并 |
| P0 | `include/drm/drm_mipi_dsi.h` | 新增 `MIPI_DSI_MODE_DSC_ALL_SLICES_IN_PKT` | 带进 |
| P0 | `drivers/gpu/drm/msm/dsi/dsi_host.c`、`dsi.h` | DSC / TE / 时钟 | 带进（冲突中） |
| P0 | `drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c`、`dpu_encoder.c` | CMD 模式 + DSC split-pipe | 带进（冲突高） |
| P1 | `drivers/gpu/drm/msm/dp/dp_display.c` | USB-C DP altmode | 带进（可后置） |
| P1 | `drivers/pci/controller/dwc/pcie-qcom.c`、`drivers/pci/pwrctrl/Kconfig` | WCN7850 PCIe 枚举（CRM/CESTA/PHY 序列） | 带进（**冲突最高、量最大**） |
| P1 | `drivers/net/wireless/ath/ath12k/Kconfig` | WCN7850 | 带进 |
| P1 | `drivers/power/supply/qcom_battmgr.c` | 充电单位/电流上限 | 带进 |
| P1 | `drivers/soc/qcom/pmic_glink.c` | 去 charger_pd PDR 等待（否则永远 `-ENOENT`） | 带进 |
| P2 | `drivers/input/misc/aw86927.c` | 触觉自定义波形 | 带进（可选） |
| P3 | `drivers/media/platform/qcom/camss/*`（9 个） | 相机 C-PHY | 后置 |
| P3 | `drivers/net/ipa/*`（5 个） | LTE 数据 | 后置 |
| ❌ | `arch/arm64/kernel/sm8650-nubia-cerro-dtb-wrap.S` + `kernel/Makefile` | 把 DTB 编进 Image（`prefer_builtin_dtb`） | **不要**：那是为了绕开「原厂 ABL 只给 Android DT」。kShimC/UEFI 都自带 DTB |
| ❌ | `arch/arm64/boot/dts/qcom/Makefile` | 登记 DTB | 构建脚本自动追加 |

> 那个 `dtb-wrap.S` 还牵出 `cerro_dtb=disp-on-oldsetup` 这个调试后门（依赖 Android 遗留的 display setup）。走干净启动链后整条都不需要，能省不少麻烦。

### 3.3 落地形式（符合仓库约定）

1. `packages/kernel/dts/sm8650-nubia-cerro.dts` —— 整份 DTS。**已生成**：
   [sm8650-nubia-cerro.dts](sm8650-nubia-cerro.dts)（删掉 bootargs、`panel@0` 加
   `rotation = <90>`、`chosen` 只剩 `stdout-path`）。
2. 内核 delta **已按子系统拆成 9 段**，在 [patches/](patches/)：`0800`–`0808`，
   带 `apply-cerro-series.sh`。**注意：尚未 rebase 到 7.2.6**，0801/0803 需要手工解冲突；
   0800 已逐符号核对过 7.2.6 源码，可干净应用。细节见 [patches/README.md](patches/README.md)。
3. `config/armada-kernel.config.overrides` 追加：
   `CONFIG_DRM_PANEL_RAYDIUM_RM692H0=y`、`CONFIG_ATH12K=m`、`CONFIG_SND_SOC_AW88261=m`（确认写法）、`CONFIG_INPUT_AW86927=m`、`CONFIG_QCOM_BATTManager` 相关、`CONFIG_DRM_MSM_DSI=y`。
4. `series` 末尾追加（P0 优先，其余按子系统拆开便于单独回退）：

```
# Nubia Z60 Ultra (cerro, SM8650)
0800-drm-panel-raydium-rm692h0.patch
0801-drm-msm-dpu-cmd-teardown.patch
0802-drm-msm-dp-display.patch
0803-pci-qcom-wcn7850-enumeration.patch
0804-soc-qcom-pmic-glink-pdr.patch
0805-power-supply-qcom-battmgr.patch
# 之后（可选）：0806 aw86927（触觉）、0807 ipa（LTE）、0808 camss（相机）
```

5. `system_files/usr/lib/armada/supported-dtbs` 加一行 `sm8650-nubia-cerro`。
6. 补丁头保留原作者信息：`From: ycrrongos …`、`Co-developed-by:`，GPL-2.0 兼容，注明来源仓库与 commit。

### 3.4 DTS 相对 cerro 原文件改了哪些（`sm8650-nubia-cerro.dts` 已按此改完）

| 改动 | 原因 |
|---|---|
| 删 `chosen/bootargs` 里的 `cerro_dtb=disp-on-oldsetup`、`plymouth.enable=0` 等调试项 | ArmadaOS 用统一 kargs（`system_files/usr/lib/bootc/kargs.d/10-armada.toml`） |
| `panel@0` 加 `rotation = <90>` | 竖屏面板转横屏，与 `sm8650-ayaneo-ps2.dts` 同款写法 |
| 确认 `backlight` 属性 | 驱动自带 DCS backlight（`devm_backlight_device_register(dev_name(dev))`），单背光时 `ARMADA_PRIMARY_BACKLIGHT` 可留空 |
| 触摸节点补 `input-device-name` | ArmadaOS 的 `0054b-input-goodix-allow-overriding-input-device-name.patch` 支持；用来固定 `ARMADA_PRIMARY_TOUCHSCREEN` |
| 删 `qcom,te-source = "mdp_vsync_p"`? | 先保留；若 dsi 补丁不合入再删 |
**对 7.2.6 的兼容性核对（已做）**：DTS 里 125 个 `&label` 引用，除 `&pm8550_gpios`、
`&pm8550b_eusb2_repeater`、`&pon_pwrkey`、`&pon_resin` 这 4 个来自 PMIC include（`pm8550.dtsi`
/ `pmk8550.dtsi`）之外，全部能在 7.2.6 的 `sm8650.dtsi` 里找到定义；`#include` 列表与 7.2.6 的
`sm8650-qrd.dts` 完全一致。也就是说这块 DTS 换到 7.2.6 是「能编」的，剩下的风险在驱动侧不在设备树。

### 3.5 验证顺序（每步都能单独回退）

```
KERNEL_HOST_CHECKS_ONLY=1 bash packages/kernel/scripts/build-kernel.sh     # 只跑源码检查
python3 -m unittest discover -s tests -p 'test_dpu_rotation.py' -v
# 真机：串口或 pstore 看 dmesg，检查点
#   msm_dsi / panel probe / drm: [drm] Initialized msm
#   goodix_berlin_spi probe
#   ath12k: device 17cb:1107 枚举成功
#   qcom_battmgr probe
```

### 3.6 已知会咬人的点

- **`pcie-qcom.c`**：cerro 的 WCN7850 依赖一大段 CRM/CESTA/PARF/PHY 微码序列，且带硬编码物理地址。7.2.6 上如果上游重构过，需要重写而不是简单 rebase。**这是最大风险项**，建议第一步就用「WiFi 能不能起来」作为内核移植的验收门槛。
- **`dpu_encoder_phys_cmd.c`**：CMD + DSC 的 split-pipe 计算，7.2 期间改动频繁。
- **`pmic_glink` 去掉 PDR 等待**：cerro 的 ADSP servreg 没有 `charger_pd` 服务，保留等待会永远 probe 失败 → 没有电池、没有充电策略。
- **IPA 补丁**（LTE）与 7.2.6 的 `ipa_data-v5.5.c` 结构可能已变，LTE 放最后做。

---

## 4. 用户空间：设备配置

### 4.1 `nubia-cerro.conf`（已附）

要点：

- `ARMADA_SOC_CLASS=SM8650` → `device-env` 会自动给 `LITTLE=0-1 / BIG=2-7 / PRIME=7 / IRQ=0-1`，**不用手写**（平板 TB710FU 的 3-7 是六核特例，别照抄）。
- `ARMADA_PRIMARY_TOUCHSCREEN` 先留空，实机 `libinput list-devices` 拿到名字后填。
- 旋转：先试 **DPU inline rotation**（`GAMESCOPE_USE_ROTATION_SHADER=0`）。ArmadaOS 内核已有 `0066-drm-msm-dpu-enable-inline-rotation.patch` 与 `0224-…-sm8850-inline-rotation.patch`，Pocket S2 就是 DT `rotation=<90>` 直接扫出。若 atomic commit 返回 `-E2BIG`/黑屏（TB710FU 的先例），再改 `1` 走 gamescope 合成旋转。
- `ARMADA_BUILTIN_GAMEPAD=0`：没有内置手柄，InputPlumber 不等待 CompositeDevice。
- `ARMADA_GAMEMODE_AUTOROTATE=0`：没有 mainline 加速度计驱动。
- `ARMADA_HDR_NITS=0`：OLED 亮度/色彩未校准前不开 HDR。

### 4.2 `device-env` 两处（已附 patch）

- `case "$model"` 加 `"Nubia Z60 Ultra") profile=nubia-cerro ;;`
- `compatible` 兜底加 `nubia,cerro`（模型串被改也能认出来）

### 4.3 触摸

`goodix_berlin_spi` 上游已有；ArmadaOS 的 `0054-input-goodix-override-resolution-from-dt.patch` 正好解决 cerro 的 `touchscreen-size = 17856×39680`。SPI4 需要 GPI DMA（DTS 里 geni spi 节点别漏），否则 probe deferred。

### 4.4 音频

- 固件：`SM8650-CERRO-tplg.bin` → `/usr/lib/firmware/updates/qcom/sm8650/`
- UCM：`/usr/share/alsa/ucm2/Qualcomm/sm8650/CERRO/`（HiFi 配置，麦克风走 TX AMIC，需 `MultiMedia2 Mixer TX_CODEC_DMA_TX_3`）
- 内核：`CONFIG_SND_SOC_AW88261`，I2S0 两个 PA；`qcom,sm8650-sndcard`

### 4.5 电源与散热

- 无风扇：Steam 的 TDP 上限不要照搬平板；建议先在 Armada Control 里限到 8–10 W 试。
- 电池：`qcom_battmgr` + `pmic_glink` 补丁；充电上限策略（TB710FU 有 80% 限制）在 cerro 上待确认。
- 休眠：先 `s2idle`，不稳就退回 `fake`（`ARMADA_SUSPEND_MODE=fake`）。

### 4.6 Steam 游戏模式体验

- 逻辑分辨率 2480×1116（20:9），像素量是 Deck 的 2.8 倍 → 3A 游戏建议 gamescope 内部分辨率降到 1280×576/1600×720。
- 无手柄：触屏 + Steam Input 可用，但「Deck Verified」体验依赖外接手柄；`ARMADA_IP_TARGETS` 保持默认即可。
- 触摸：`0035-wlserver-associate-spi-touchscreens-with-internal-display.patch` 已按 SPI 屏内触摸关联，cerro 正好是 SPI4，预期开箱可用。

### 4.7 实机确认清单（拿到机器先跑这 6 条）

```bash
cat /sys/firmware/devicetree/base/model            # 必须是 "Nubia Z60 Ultra"
libinput list-devices | grep -iA4 goodix           # 触摸名 -> ARMADA_PRIMARY_TOUCHSCREEN
ls /sys/class/backlight/                           # 背光名（预期 ae94000.dsi.0）
cat /sys/class/drm/card0-DSI-1/modes               # 预期 1116x2480
cat /sys/power/mem_sleep                           # 只有 s2idle 才用真休眠
ls /sys/class/power_supply/                        # 有 battery 说明 battmgr 起来了
```

结果直接决定 §4.1 里两个留空的字段，以及休眠模式选 `s2idle` 还是 `fake`。

---

## 5. 启动链：两条路

### 路线 A（推荐先做）：复用现成 EDK2 UEFI + bootc

> 逐步操作、备份清单、验收 dmesg 见 [boot-chain.md](boot-chain.md)。

```
解锁 BL → 刷 param0 的 UEFI → 分区（ESP 512M + btrfs root ≥10G）
  → 从设备上的临时 Linux（Arch）执行：
     bootc install to-filesystem --image ghcr.io/armadaos-freedom/armadaos-freedom:testing \
        --target-imgref … /dev/mapper/root
  → systemd-boot 菜单里与 Android / Arch 共存
```

- 优点：不碰 kShimC；`bootc upgrade` 原生 OTA；几天内能看到 Steam 界面。
- 风险：
  1. ArmadaOS 的离线更新/回退（`ARMADA_BOOT` 验签、双槽）**不参与**，只是普通 bootc；
  2. 镜像是否自带 systemd-boot/bootupd 需确认；
  3. UEFI 侧要把 cerro DTB 传给内核（ESP 放 dtb 或用 UKI 内嵌）——param0 的 UEFI 已有 DTB 加载路径，需对齐。

### 路线 B（产品化）：kShimC + ARMADA_BOOT

需要动的地方（按文件）：

| 文件 | 改动 |
|---|---|
| `src/core/platform.c` | `enum device_board` 加 `NUBIA_CERRO`、名称表、`known_board`、`settings_board_name/code` |
| `src/core/main.c` | `device_board_has_disk_boot()` 让它走 ARMADA_BOOT |
| `configs/cerro_android_defconfig` | 新 runtime 配置（屏幕 1116×2480、按键、UFS 原生 IO） |
| `devices/nubia-cerro/boot/pack_boot.py` | 机型化打包（bootargs、DTB、initramfs 入口） |
| `build_files/edl-devices.json` | 新 profile（含 firmware 清单） |
| `build_files/armada_boot_install.py` | `_MODELS` 加 `CERRO`，binding 结构 |
| Windows 安装器（另仓库） | 机型注册 + EDL 分区脚本 |

前置条件：cerro 的 firehose programmer（EDL 刷写需要）与分区表；kShimC 的 SM8650 UFS 原生 IO 参数（TB710FU 已踩过的坑：忽略 `CAP.LSDBS`、关 MCQ）。

- 工期 2–3 周，且必须真机在环。
- 收益：安装器、OTA 回退、与 Android 双启动菜单全部打通。

---

## 6. 里程碑与验收

| 里程碑 | 验收标准 |
|---|---|
| M0 内核启动 | dmesg 到 userspace；`drm` 初始化成功；fbcon 或 splash 可见 |
| M1 显示+触摸+GPU | 120 Hz；`modetest` 出 1116×2480；触摸坐标正确；`glmark2-es2` 有分 |
| M2 无线+音频+电源 | WiFi 关联（ath12k 17cb:1107）；BT 可配对；扬声器出声、麦克风可录；电量/充电正常 |
| M3 Steam | 游戏模式 2480×1116 横屏；触摸可点；能启动一款 Proton 游戏 |
| M4 产品化 | kShimC 菜单可选 Linux/Android；OTA 升级 + 失败回退 |

---

## 7. 风险清单

| 风险 | 影响 | 缓解 |
|---|---|---|
| 解锁 BL（保修/变砖） | 前置阻塞 | 用社区已验证的工程 abl + EDL 流程；先备份全分区 |
| `pcie-qcom` 补丁 rebase 失败 | 无 WiFi/BT，Steam 不可用 | 优先验证；必要时单独维护一个 pcie 补丁变体 |
| 面板只有 BF068 一个 SKU 被覆盖 | 其它批次黑屏 | DTS 里加 panel fallback / 用 `panel-max` 探测 |
| 竖屏 DPU 旋转 `-E2BIG` | 游戏模式黑屏 | 回退 `GAMESCOPE_USE_ROTATION_SHADER=1` |
| IPA/LTE 补丁冲突 | 无 4G | 后置；不影响 Steam |
| 无风扇散热 | 降频/烫手 | TDP 限制 + 温度监控 |
| UEFI 冷启动黑屏（已有报告） | 开机要热重启 | 保留 Android 槽可回；后续走 kShimC |
| 无内置手柄 | 体验打折 | 外接 BT/USB 手柄；触屏 + Steam Input |

---

## 8. 建议的第一步（可执行）

机器已是**解锁 BL + HyperOS 4**（Android 15/16 底包），起点比预想好：9008/EDL 和 fastboot 都在手边。

1. **不用准备 Linux 机器**：把本目录推到 GitHub，跑 `.github/workflows/build-kernel.yml` 交叉编译（详见 [`BUILD.md`](BUILD.md)；`mode=checks` 先验证补丁，`full` 才编）。本机 Windows 无 git/docker/WSL，VPS 只有 2 核 1 GB，都走不通。
2. **拉仓库**由 CI 完成（`git clone --depth 1`，国内 runner 在境外不受限）。
3. **先做最小内核 delta**（P0）：`patches/0800`–`0808` 由 `apply-delta.sh` 装进检出（幂等），DTS 拷 `packages/kernel/dts/`。
4. `mode=checks` 绿 → `mode=full` 出 `armada-kernel-*.tar.zst`。
5. **借用 param0 的 UEFI + Arch 引导**，把新内核 + DTB 塞进去，验证 M0/M1（此时还没装 ArmadaOS，最快看到结果）。
6. M1 过了再上 `bootc install` 装 ArmadaOS 根，跑 M3。
7. 最后再决定要不要投入 kShimC/EDL 产品化。

---

## 9. 产物

| 文件 | 说明 |
|---|---|
| `nubia-cerro.conf` | 直接放到 `system_files/usr/lib/armada/devices/` |
| `0001-device-env-add-nubia-cerro.patch` | `git apply` 到仓库根 |
| `sm8650-nubia-cerro.dts` | **已适配好的 DTS**，放 `packages/kernel/dts/`；`prepare-dts.sh` 是同一变换的脚本版（便于上游更新后重跑） |
| `patches/0800…0808` | **已拆好的 9 段内核 delta**（未 rebase 到 7.2.6），含 `series`、`apply-cerro-series.sh`、说明 `patches/README.md` |
| `bringup.sh` | **一条命令**把上面这些装进 armadaos 检出并跑内核 host checks（`--check-only` 只看不动；内部调用 `apply-delta.sh`） |
| `apply-delta.sh` | 只做「把 delta 装进检出」这一步，幂等；CI 与 `bringup.sh` 共用 |
| `.github/workflows/build-kernel.yml` | GitHub Actions：x86 runner 交叉编译 arm64 内核，产出 `armada-kernel-*.tar.zst` + 日志 |
| `BUILD.md` | 没有 Linux 机器的三条构建路线（Actions / WSL2 / 借机），含建仓上传、跑 CI、取产物的分步说明 |
| `boot-chain.md` | 启动链落地手册：备份分区 → 刷 UEFI → ESP 放内核/DTB → 验收 dmesg → bootc 装根 → 回退 |
| `edl-devices.cerro.fragment.json` | 第二阶段用，字段已对齐 `build_files/edl-devices.json` 的 schema，firmware 清单待真机 dump 后补 |

---

## 10. 参考

- ArmadaOS Freedom：https://github.com/ArmadaOS-Freedom/armadaos-freedom
- cerro 内核 port：https://github.com/ycrrongos/SM8650-mainline_linux-cerro
- cerro Arch/UEFI：https://github.com/param0/Nubia-Z60-Ultra-ArchLinuxARM 、https://github.com/param0/Nubia-Z60-Ultra-UEFI
- 面板驱动与 DTS 的原始出处见上两仓的 commit 记录（GPL-2.0）
