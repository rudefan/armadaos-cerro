# 把 cerro（Z60 Ultra）加进 kShimC：改动面评估

这是路线 B（产品化、双启动）的预研，**M0–M3 不需要它**。结论先放这里：
改动是「加一块板子」，不是「改启动器架构」，但有几处必须动硬件相关的固定值。

## kShimC 现在怎么认板子

`devices/lenovo-tb323fu/boot/kshim-success-source/src/include/device_info.h`：

```c
enum device_board {
    DEVICE_BOARD_UNKNOWN = 0,
    DEVICE_BOARD_TB322FC,
    DEVICE_BOARD_TB323FU,
    DEVICE_BOARD_TB710FU,
};
static inline bool device_board_has_disk_boot(enum device_board board)
{
    return board == DEVICE_BOARD_TB322FC || board == DEVICE_BOARD_TB323FU ||
           board == DEVICE_BOARD_TB710FU;
}
```

判定**只看 DTB 里的精确 compatible**，不看 model 字符串、不看 SoC 单独标识：

- TB710FU = 精确 `lenovo,tb710fu`，或「`qcom,pineapple` 根 + 主显示指向 `nt36532_wqhd_dual_dsi_dsc_vid`」的严格指纹
- SM8650 的 SoC 分类 = `qcom,pineapple` / `qcom,pineapplep` / `qcom,sm8650`

cerro 的根 compatible 是 `nubia,cerro` + `qcom,sm8650` —— SoC 已经能认，**板子认不出**。

## 要改的 6 处

### 1. 板子枚举 + 判定（`device_info.h` / `device_info.c`）

```c
DEVICE_BOARD_CERRO,          /* 追加在末尾，不要插中间：settings 区里存的是枚举值 */
```
`device_info.c` 里加：精确 `nubia,cerro` 且精确 `qcom,sm8650` → `DEVICE_BOARD_CERRO`；
`device_board_has_disk_boot()` 加 `board == DEVICE_BOARD_CERRO`。
（冲突证据 → UNKNOWN，这条规则照抄现有实现。）

### 2. platform.c 的名称/编号表

- `platform.c:834-836` 附近的板名表（`TB322FC`/`TB323FU`/`TB710FU` → 显示名）
- `platform.c:889-890` `known_board()`
- `platform.c:895-905` `settings_board_name()` / `settings_board_code()`

编号必须**追加**，因为 settings 区里用这个 code 做校验；插中间等于让已装机器的设置全部失效。

### 3. settings 区（`storage_settings_native.c` / `storage_ufs_settings.c`）

这是最需要实物确认的一处：kShimC 用 `KSHIM_UFS_NATIVE_IO` 直接读 UFS，
设置区是**固定板号对应的一块区域**（TB 系列放在 ARMADA_BOOT，板号 3）。

cerro 需要一个满足以下条件的落点：
- 在 GPT 里存在、且不被 Android 的 A/B OTA 覆盖（`misc` / `metadata` 这类）；
- 不在 `super`/`userdata` 里（OTA 会整块重写）；
- 大小够放 settings v3 结构（几 KiB）。

**建议先只读**：第一版 kShimC 在 cerro 上不启用 settings（每次都进菜单、不记忆上次选择），
等确认了落点再开写。这样第 3 步可以推迟，其余功能不受影响。

### 4. 运行时 defconfig（`configs/cerro_android_defconfig`）

以 `configs/tb710fu_android_defconfig` 为底，改：

| 项 | cerro 值 | 依据 |
| --- | --- | --- |
| 面板方向 | 竖屏 90° | 面板 1116×2480 原生竖装 |
| LVGL 缓冲 | 按 2480×1116 算 | TB710FU 是 3200×2000 用 256000 B |
| 按键 | PMK8550 `pwrkey` / `resin` | 与 TB710FU 同 PMIC |
| reboot 白名单 | `qcom,pineapple` | 已包含 SM8650 |
| 触摸 | 暂不需要 | 菜单用音量键 + 电源键，和 TB 系列一致 |

### 5. 打包（`devices/*/boot/pack_boot.py`）

- 需要 cerro 的 `boot_a` 分区大小（到手后 `sgdisk --print /dev/block/sda` 读，别猜）；
  4 个 `Image-0x` + gzip 后必须塞得下。
- **不需要 AVB**：TB710FU 那套 `testkey_rsa4096` + rollback index 是为了骗过**未解锁**的
  BL；cerro 已经解锁，`fastboot flash boot_a` 直接吃裸镜像。省掉 avbtool 那一步。
- 需要 cerro 的 DTB（我们已经有 `sm8650-nubia-cerro.dtb`）+ initramfs + Image。

### 6. 系统侧注册（三处，缺一不可）

- `devices/<板>/boot/` 目录 + 固件清单（cerro 需要 `adsp.mbn` / `cdsp.mbn` 那套，
  来源是 Android 槽的 `dsp/`，参考 `devices/lenovo-tb710fu/firmware/`）
- `build_files/edl-devices.json` 加 `CERRO` profile（`compatible.device: "cerro"`，
  `dtb: "qcom/sm8650-nubia-cerro.dtb"`，`bootPartitionBytes` 实测）
- `build_files/armada_boot_install.py` 的 `_MODELS` 与 `system_files/usr/lib/armada/updates/models.py`
  的 `DISK_BOOT_MODELS`（两处必须同时加，注释里写了要 keep in sync）
- Windows 安装器的机型注册在**另一个仓库**，不在 armadaos-freedom 里

## 已知的未知（要到手才能验）

1. **ABL 留下的 framebuffer**：kShimC 的菜单直接画在 ABL 给的 FB 上（`platform.c` 不碰 DSI）。
   cerro 的 ABL 是否留下同样可用的 FB、分辨率/stride 是多少，只能实测。
   如果 ABL 不亮屏，就要先走 UEFI（路线 A 的 UEFI 已经有自己的显示初始化）。
2. **boot 分区大小与 GPT 布局**：cerro 的 `boot_a` 可能比 96 MiB 小。
3. **UFS 原生 IO**：SM8650 的 `CAP.LSDBS` 位与 MCQ 关闭在 TB710FU 上验证过，
   cerro 同 SoC 同 UFS 版本，大概率一致，但要确认。

## 工作量

有机器的情况下 **3–5 天**：
- 第 1 天：枚举/判定/名称表 + 关掉 settings，能在菜单里显示并引导我们的 Image+DTB
- 第 2 天：打包脚本 + 分区尺寸 + 实机启动
- 第 3–5 天：settings 落点、双启动回 Android、OTA 槽（`armada_boot_install`）

**没有机器无法验证的部分**（1 和 2）占了失败风险的大头，所以这条线不建议在 M1 之前动。
