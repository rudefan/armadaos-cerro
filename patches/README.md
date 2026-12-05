# Nubia Z60 Ultra（cerro / NX721J，SM8650）内核 delta

从 [ycrrongos/SM8650-mainline_linux-cerro](https://github.com/ycrrongos/SM8650-mainline_linux-cerro)
的 `kernel/cerro.patch`（基线 linux **v7.2-rc5**）按子系统拆出来的 9 段，目标是
armadaos-freedom 的 **linux-7.2.6**。

**当前状态（2026-12-05）：已对真实 armadaos 树做过 `-F0` 审计。**
审计在 CI 里做（`.github/workflows/patch-audit.yml`）：pristine linux-7.2.6 上只重放
armadaos 那批**碰到本目录文件**的补丁，然后逐段 `patch -p1 --forward -F0` dry-run。
结果见 `ci/last-audit.md`（每段都有失败 hunk 的原文 + 当前树里的上下文）。

```
0800  drm/panel   RM692H0 (ZTE BF068) 面板驱动 + DSI 标志位   P0  4/4 干净，已启用
0801  drm/msm     DPU cmd-mode 收尾                           --  **已删除**：8/8 都是 already applied
0802  drm/msm     DP display                                  --  **已删除**：armadaos 已含等价修复
0803  pci         pcie-qcom WCN7850 枚举 + ath12k Kconfig      P1  5/5 干净，已启用
0804  soc         pmic_glink 去掉 PDR 等待                     P1  2/2 干净，已启用
0805  power       qcom_battmgr 单位/限流修正                   P1  删掉 hunk 6 后 6/6 干净，已启用
0806  input       aw86927 自定义波形                           P2  需按 aw8693x 新 API 重写，未启用
0807  net/ipa     cerro LTE 数据通路                           P2  7/7 干净，已启用
0808  media       camss C-PHY                                  P3  24/25 干净，未启用
```

启用的是前 5 段：`patches/series` 里只列 0800/0803/0804/0805/0807，构建时 341 → 346 条补丁。

**0801 删除**：8 个 hunk 全部报 "reversed or previously applied"，armadaos 自己的 DPU 补丁
已经包含同样的清扫逻辑，留着只会让 `build-kernel.sh` 的强校验失败。

**0802 删除**：armadaos 的 `msm_dp_bridge_mode_valid()` 已经实现了我们要做的事
（`is_yuv_420`、`MODE_NO_420`、`wide_bus_supported` 对半分频）。唯一剩下的差异是
"YUV420 用独立的 link clock"，属于 DP 输出的正确性微调，M0–M3 用不到，记在这里：
```c
u32 link_pclk_khz = mode->clock;
/* ... */
if (is_yuv_420)
	link_pclk_khz /= 2;
mode_bpp = msm_dp_panel_get_mode_bpp(panel, mode_bpp, link_pclk_khz);
mode_rate_khz = link_pclk_khz * mode_bpp;
```
将来做 USB-C DP 输出时，作为单 hunk 补丁往上提。

**0805 的 hunk 6 删除**：它只是给 `qcom_battmgr_of_variants[]` 加一条
`qcom,sm8650-pmic-glink`，而 cerro 的 DTS 里该节点同时列了 `qcom,sm8550-pmic-glink`
作为 fallback，驱动表本来就有 sm8550 条目 —— 不是必需的。其余 6 个 hunk（单位、限流、
SET 分支）全部干净。

**0806 未启用**：armadaos 把 `aw86927.c` 重构成了 aw8693x 通用驱动
（`aw86927_play_sine(haptics, level)` 多了 level、新增 `aw86927_play_mode`），
我们的自定义波形（`FF_CUSTOM`、720 样本、`write_wave/load_wave/play_ram` 约 150 行）
是基于 v7.2.6 原版写的，需要按新 API 重写，不是挪行号能解决的。

**0808 未启用**：删掉了只加一行注释的 hunk（纯噪音）；`camss-csiphy-3ph-1-0.c` 现在
9 个 hunk 里 8 个干净（剩 `csiphy_init` 那段 53→16 行的大改，armadaos 树里该函数已被
别的补丁动过），其余文件全中 → 24/25。相机还要 DTS 的 camss 节点与实测，M0–M3 不碰，
等真正做相机时再对齐那一个 hunk。

## 0800 为什么是自包含的（核对记录）

对 linux-7.2.6 的实际源码逐符号查过，面板驱动用到的外部符号**全部存在**：

| 符号 | 7.2.6 |
| --- | --- |
| `devm_drm_panel_alloc` | `include/drm/drm_panel.h` ✓ |
| `mipi_dsi_compression_mode_ext_multi`、`mipi_dsi_picture_parameter_set_multi`、`mipi_dsi_msleep`、`mipi_dsi_dcs_set_display_{on,off}_multi` | `include/drm/drm_mipi_dsi.h` ✓ |
| `mipi_dsi_dcs_set_display_brightness_large` | 同上 ✓（驱动 3515 级背光靠它） |
| `drm_dsc_set_const_params` / `set_rc_buf_thresh` / `setup_rc_params` / `compute_rc_parameters` / `pps_payload_pack` / `initial_scale_value` | `include/drm/display/drm_dsc_helper.h` ✓ |
| `DRM_DISPLAY_DSC_HELPER`（Kconfig select） | `drivers/gpu/drm/panel/Kconfig` ✓ |

唯一缺的是 `MIPI_DSI_MODE_DSC_ALL_SLICES_IN_PKT`，已经合进 0800 自己（见下）。

## 相对上游 cerro.patch 我改了 3 处，都是核对后决定的

1. **`MIPI_DSI_MODE_DSC_ALL_SLICES_IN_PKT` 用 BIT(13)，不用原作者的 BIT(8)**
   原补丁在 `drm_mipi_dsi.h` 里新开 `BIT(8)`；而 7.4-rc5 上游已经以 `BIT(13)` 落地了同一个
   标志。7.2.6 里 BIT(8) 空着、BIT(13) 也空着，用 13 的好处是将来 armadaos 升内核时这段
   自动消失，不会变成一个「同义不同值」的暗坑。这个标志目前**只被写、没有被读**（面板
   驱动设置 mode_flags，msm dsi_host 不看它），所以取值不影响行为。
2. **丢掉原 `dsi.h` / `dsi_host.c` 两个 hunk**：一个是纯注释，另一个新增
   `msm_dsi_host_get_display_mode()` —— 在整个 cerro 树和本 series 里**没有任何调用者**。
   留着只是 rebase 噪音。
3. **DTS 与两个 Makefile 不进 `patches/`**（见下表）。

| 原补丁里的文件 | 处置 |
| --- | --- |
| `arch/arm64/boot/dts/qcom/sm8650-nubia-cerro.dts` | 作为设备树放 `packages/kernel/dts/`，见 [`../sm8650-nubia-cerro.dts`](../sm8650-nubia-cerro.dts) |
| `arch/arm64/boot/dts/qcom/Makefile` | armadaos 的 `build-kernel.sh` 会自动追加 `dtb-$(CONFIG_ARCH_QCOM) += ...`，再打会重复 |
| `arch/arm64/kernel/{Makefile,sm8650-nubia-cerro-dtb-wrap.S}` | 把 cerro DTB 编进内核镜像的 hack，用来对付原厂 ABL 传 Android DT。kShimC 自己把 DTB 作为 `Image-0x` 载荷传，不需要 |

## 用法

```bash
# 在已经打过 armadaos packages/kernel/patches 的 7.2.6 树上
./apply-cerro-series.sh ~/linux-7.2.6 --dry-run     # 先看哪些能干净过
./apply-cerro-series.sh ~/linux-7.2.6 --only 0800   # 只上显示驱动
```

脚本先按 `-F0`（armadaos `build-kernel.sh` 的强校验口径）尝试，失败再退回
`git apply -3`，两者都失败的会列出来等你手工 rebase —— 它不会用 fuzz 硬塞，
因为显示补丁里一个模糊匹配的 hunk 换来的就是一块亮不起来、也没法从 EDL 里调试的屏。

## Rebase recipe

正确做法是在**目标树里**做三方合并，而不是在 rc5 上重写 diff：

```bash
# 1. armadaos 的 7.2.6 构建树（已打完 packages/kernel/patches）先变成 git 仓库
cd ~/build/armadaos-kernel/linux-7.2.6      # build-kernel.sh 的工作目录
git init && git add -A && git commit -m "armadaos 7.2.6 + patches"
git checkout -b cerro

# 2. 一个子系统一次三方合并；冲突以冲突标记留在工作区
for g in 0800 0804 0805 0803 0807 0802 0806 0808; do
    git apply --3way ../patches/$g-*.patch || { echo "== $g: resolve"; break; }
    git add -A && git commit -m "$g"
done

# 3. 解完冲突导出最终版（由 git 生成，天然能 -F0 干净应用）
git format-patch master --numbered --prefix=08 -o ../patches-rebased
```

顺序按依赖排：0800 面板 → 0804/0805 电源
（电池/充电是能否进桌面的前提）→ 其余。每上完一段就 `make Image dtbs modules` 编一次，
别攒到最后 —— 编译错误和运行期黑屏混在一起最难查。

## 两个容易踩的点

1. **0806 aw86927 不能直接改行号**：armadaos 的 0208a–0208g 把这驱动改成了 aw8693x 通用实现
   （`aw86927_play_sine(haptics, level)` 多了 level 参数、新增 `aw86927_play_mode`），
   我们的自定义波形 hunk 基于 v7.2.6 原版，属于**功能叠加**。要么按新 API 重写成叠加式补丁，
   要么明确标注"不做"——触觉不影响 M0–M3。
2. **0802 DP / 0808 相机**：都不在 M0/M1 路径上。等显示、触摸、WiFi 都通了再回来 rebase，
   那时候调试信息更多，也不会把"亮不了屏"和"DP 没输出"混在一起。

## 每段补丁的原始注释（从 patch 文件头移到此处）

这些注释原先写在 .patch 开头，会导致 GNU patch 无法解析（git apply 能容忍）。补丁文件现为纯净 diff。

### 0800-drm-panel-raydium-rm692h0.patch
# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
# 0800-drm-panel-raydium-rm692h0
# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
# Note 1: MIPI_DSI_MODE_DSC_ALL_SLICES_IN_PKT (BIT 13) is already added by
#         armadaos 0141-drm-panel-add-nt36536-and-dsc-packet-support.patch.
# Note 2: the panel driver carries its own prototype and calls
#         msm_dsi_host_get_display_mode() from rm692h0_pending_hz(), so dsi_host.c
#         only needs the accessor implementation; the original dsi.h prototype and
#         the comment-only DSC hunk are dropped (armadaos 0141 rewrites that block).

### 0802-drm-msm-dp-display.patch
# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
# 0802-drm-msm-dp-display
# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run

### 0803-pci-qcom-wcn7850-enumeration.patch
# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
# 0803-pci-qcom-wcn7850-enumeration
# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run

### 0804-soc-qcom-pmic-glink-pdr.patch
# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
# 0804-soc-qcom-pmic-glink-pdr
# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run

### 0805-power-supply-qcom-battmgr.patch
# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
# 0805-power-supply-qcom-battmgr
# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run

### 0806-input-aw86927-custom-waveform.patch
# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
# 0806-input-aw86927-custom-waveform
# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run

### 0807-net-ipa-cerro-lte.patch
# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
# 0807-net-ipa-cerro-lte
# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run

### 0808-media-camss-cphy.patch
# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
# 0808-media-camss-cphy
# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run
