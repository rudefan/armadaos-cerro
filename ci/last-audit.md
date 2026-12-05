# cerro patch audit

- armadaos tree: `/home/runner/work/_temp/armadaos`
- active in series: 0800-drm-panel-raydium-rm692h0.patch, 0803-pci-qcom-wcn7850-enumeration.patch, 0804-soc-qcom-pmic-glink-pdr.patch, 0807-net-ipa-cerro-lte.patch

## 0800-drm-panel-raydium-rm692h0.patch
status in series: ACTIVE
files: 4
- `drivers/gpu/drm/msm/dsi/dsi_host.c`
- `drivers/gpu/drm/panel/Kconfig`
- `drivers/gpu/drm/panel/Makefile`
- `drivers/gpu/drm/panel/panel-raydium-rm692h0.c`

```
can't find file to patch at input line 14
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
|# 0800-drm-panel-raydium-rm692h0
|# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
|# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
|# Note 1: MIPI_DSI_MODE_DSC_ALL_SLICES_IN_PKT (BIT 13) is already added by
|#         armadaos 0141-drm-panel-add-nt36536-and-dsc-packet-support.patch.
|# Note 2: the panel driver carries its own prototype and calls
|#         msm_dsi_host_get_display_mode() from rm692h0_pending_hz(), so dsi_host.c
|#         only needs the accessor implementation; the original dsi.h prototype and
|#         the comment-only DSC hunk are dropped (armadaos 0141 rewrites that block).
|diff --git a/drivers/gpu/drm/msm/dsi/dsi_host.c b/drivers/gpu/drm/msm/dsi/dsi_host.c
|--- a/drivers/gpu/drm/msm/dsi/dsi_host.c
|+++ b/drivers/gpu/drm/msm/dsi/dsi_host.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
1 out of 1 hunk ignored
can't find file to patch at input line 31
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/gpu/drm/panel/Kconfig b/drivers/gpu/drm/panel/Kconfig
|index 3eac4d0f8..a78d74535 100644
|--- a/drivers/gpu/drm/panel/Kconfig
|+++ b/drivers/gpu/drm/panel/Kconfig
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
1 out of 1 hunk ignored
can't find file to patch at input line 54
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/gpu/drm/panel/Makefile b/drivers/gpu/drm/panel/Makefile
|index c2c5cf817..eb4838a46 100644
|--- a/drivers/gpu/drm/panel/Makefile
|+++ b/drivers/gpu/drm/panel/Makefile
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
1 out of 1 hunk ignored
The next patch would create the file drivers/gpu/drm/panel/panel-raydium-rm692h0.c,
which already exists!  Skipping patch.
1 out of 1 hunk ignored
```

summary: 0 hunks would apply, 0 failed

## 0801-drm-msm-dpu-cmd-teardown.patch
status in series: deferred
files: 2
- `drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c`
- `drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c`

```
can't find file to patch at input line 10
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
|# 0801-drm-msm-dpu-cmd-teardown
|# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
|# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
|# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run
|diff --git a/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c b/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c
|index 778e231d4..7d3e7c7a8 100644
|--- a/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c
|+++ b/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
6 out of 6 hunks ignored
can't find file to patch at input line 133
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c b/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c
|index 45079ee59..111f9dd5e 100644
|--- a/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c
|+++ b/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
2 out of 2 hunks ignored
```

summary: 0 hunks would apply, 0 failed

## 0802-drm-msm-dp-display.patch
status in series: deferred
files: 1
- `drivers/gpu/drm/msm/dp/dp_display.c`

```
can't find file to patch at input line 10
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
|# 0802-drm-msm-dp-display
|# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
|# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
|# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run
|diff --git a/drivers/gpu/drm/msm/dp/dp_display.c b/drivers/gpu/drm/msm/dp/dp_display.c
|index dc6f33809..6f8f36713 100644
|--- a/drivers/gpu/drm/msm/dp/dp_display.c
|+++ b/drivers/gpu/drm/msm/dp/dp_display.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
3 out of 3 hunks ignored
```

summary: 0 hunks would apply, 0 failed

## 0803-pci-qcom-wcn7850-enumeration.patch
status in series: ACTIVE
files: 3
- `drivers/pci/controller/dwc/pcie-qcom.c`
- `drivers/pci/pwrctrl/Kconfig`
- `drivers/net/wireless/ath/ath12k/Kconfig`

```
can't find file to patch at input line 10
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
|# 0803-pci-qcom-wcn7850-enumeration
|# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
|# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
|# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run
|diff --git a/drivers/pci/controller/dwc/pcie-qcom.c b/drivers/pci/controller/dwc/pcie-qcom.c
|index d8eb52857..55cd914a1 100644
|--- a/drivers/pci/controller/dwc/pcie-qcom.c
|+++ b/drivers/pci/controller/dwc/pcie-qcom.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
3 out of 3 hunks ignored
can't find file to patch at input line 425
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/pci/pwrctrl/Kconfig b/drivers/pci/pwrctrl/Kconfig
|index 9eec767cd..ecfd49993 100644
|--- a/drivers/pci/pwrctrl/Kconfig
|+++ b/drivers/pci/pwrctrl/Kconfig
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
1 out of 1 hunk ignored
can't find file to patch at input line 443
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/net/wireless/ath/ath12k/Kconfig b/drivers/net/wireless/ath/ath12k/Kconfig
|index 4a2b240f9..e90f4b58b 100644
|--- a/drivers/net/wireless/ath/ath12k/Kconfig
|+++ b/drivers/net/wireless/ath/ath12k/Kconfig
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
1 out of 1 hunk ignored
```

summary: 0 hunks would apply, 0 failed

## 0804-soc-qcom-pmic-glink-pdr.patch
status in series: ACTIVE
files: 1
- `drivers/soc/qcom/pmic_glink.c`

```
can't find file to patch at input line 10
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
|# 0804-soc-qcom-pmic-glink-pdr
|# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
|# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
|# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run
|diff --git a/drivers/soc/qcom/pmic_glink.c b/drivers/soc/qcom/pmic_glink.c
|index 304226157..5004faa25 100644
|--- a/drivers/soc/qcom/pmic_glink.c
|+++ b/drivers/soc/qcom/pmic_glink.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
2 out of 2 hunks ignored
```

summary: 0 hunks would apply, 0 failed

## 0805-power-supply-qcom-battmgr.patch
status in series: deferred
files: 1
- `drivers/power/supply/qcom_battmgr.c`

```
can't find file to patch at input line 10
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
|# 0805-power-supply-qcom-battmgr
|# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
|# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
|# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run
|diff --git a/drivers/power/supply/qcom_battmgr.c b/drivers/power/supply/qcom_battmgr.c
|index 490137a23..03d9a7acc 100644
|--- a/drivers/power/supply/qcom_battmgr.c
|+++ b/drivers/power/supply/qcom_battmgr.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
7 out of 7 hunks ignored
```

summary: 0 hunks would apply, 0 failed

## 0806-input-aw86927-custom-waveform.patch
status in series: deferred
files: 1
- `drivers/input/misc/aw86927.c`

```
can't find file to patch at input line 10
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
|# 0806-input-aw86927-custom-waveform
|# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
|# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
|# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run
|diff --git a/drivers/input/misc/aw86927.c b/drivers/input/misc/aw86927.c
|index f53b8f004..784bc5c8d 100644
|--- a/drivers/input/misc/aw86927.c
|+++ b/drivers/input/misc/aw86927.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
11 out of 11 hunks ignored
```

summary: 0 hunks would apply, 0 failed

## 0807-net-ipa-cerro-lte.patch
status in series: ACTIVE
files: 5
- `drivers/net/ipa/data/ipa_data-v5.5.c`
- `drivers/net/ipa/ipa_endpoint.c`
- `drivers/net/ipa/ipa_endpoint.h`
- `drivers/net/ipa/ipa_modem.c`
- `drivers/net/ipa/ipa_qmi.c`

```
can't find file to patch at input line 10
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
|# 0807-net-ipa-cerro-lte
|# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
|# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
|# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run
|diff --git a/drivers/net/ipa/data/ipa_data-v5.5.c b/drivers/net/ipa/data/ipa_data-v5.5.c
|index 741ae21d9..43a9eba64 100644
|--- a/drivers/net/ipa/data/ipa_data-v5.5.c
|+++ b/drivers/net/ipa/data/ipa_data-v5.5.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
2 out of 2 hunks ignored
can't find file to patch at input line 36
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/net/ipa/ipa_endpoint.c b/drivers/net/ipa/ipa_endpoint.c
|index 0bd9b9fbb..34c1d1946 100644
|--- a/drivers/net/ipa/ipa_endpoint.c
|+++ b/drivers/net/ipa/ipa_endpoint.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
1 out of 1 hunk ignored
can't find file to patch at input line 48
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/net/ipa/ipa_endpoint.h b/drivers/net/ipa/ipa_endpoint.h
|index e7d8ae6c6..637c51c03 100644
|--- a/drivers/net/ipa/ipa_endpoint.h
|+++ b/drivers/net/ipa/ipa_endpoint.h
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
1 out of 1 hunk ignored
can't find file to patch at input line 58
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/net/ipa/ipa_modem.c b/drivers/net/ipa/ipa_modem.c
|index 9b136f6b8..333a1a837 100644
|--- a/drivers/net/ipa/ipa_modem.c
|+++ b/drivers/net/ipa/ipa_modem.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
1 out of 1 hunk ignored
can't find file to patch at input line 70
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/net/ipa/ipa_qmi.c b/drivers/net/ipa/ipa_qmi.c
|index d771f3a71..9082cd4c5 100644
|--- a/drivers/net/ipa/ipa_qmi.c
|+++ b/drivers/net/ipa/ipa_qmi.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
2 out of 2 hunks ignored
```

summary: 0 hunks would apply, 0 failed

## 0808-media-camss-cphy.patch
status in series: deferred
files: 9
- `drivers/media/platform/qcom/camss/camss-csid-gen2.c`
- `drivers/media/platform/qcom/camss/camss-csid-gen3.c`
- `drivers/media/platform/qcom/camss/camss-csid.c`
- `drivers/media/platform/qcom/camss/camss-csid.h`
- `drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c`
- `drivers/media/platform/qcom/camss/camss-csiphy.c`
- `drivers/media/platform/qcom/camss/camss-csiphy.h`
- `drivers/media/platform/qcom/camss/camss.c`
- `drivers/media/platform/qcom/camss/camss.h`

```
can't find file to patch at input line 10
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|# armadaos-freedom: Nubia Z60 Ultra (cerro, NX721J) kernel delta
|# 0808-media-camss-cphy
|# Source: ycrrongos/SM8650-mainline_linux-cerro kernel/cerro.patch (baseline linux v7.2-rc5)
|# Target: linux-7.2.6 (armadaos packages/kernel BASE.env KERNEL_VERSION=7.2.6)
|# Status: pre-split blob, NOT rebased. Verify: patch -p1 --batch --forward -F0 --dry-run
|diff --git a/drivers/media/platform/qcom/camss/camss-csid-gen2.c b/drivers/media/platform/qcom/camss/camss-csid-gen2.c
|index eadcb2f7e..a5b406cc8 100644
|--- a/drivers/media/platform/qcom/camss/camss-csid-gen2.c
|+++ b/drivers/media/platform/qcom/camss/camss-csid-gen2.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
1 out of 1 hunk ignored
can't find file to patch at input line 22
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss-csid-gen3.c b/drivers/media/platform/qcom/camss/camss-csid-gen3.c
|index 0fdbf75fb..85d77b90b 100644
|--- a/drivers/media/platform/qcom/camss/camss-csid-gen3.c
|+++ b/drivers/media/platform/qcom/camss/camss-csid-gen3.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
2 out of 2 hunks ignored
can't find file to patch at input line 42
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss-csid.c b/drivers/media/platform/qcom/camss/camss-csid.c
|index 48459b46a..353703a8d 100644
|--- a/drivers/media/platform/qcom/camss/camss-csid.c
|+++ b/drivers/media/platform/qcom/camss/camss-csid.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
2 out of 2 hunks ignored
can't find file to patch at input line 67
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss-csid.h b/drivers/media/platform/qcom/camss/camss-csid.h
|index 5296b10f6..e65590b0d 100644
|--- a/drivers/media/platform/qcom/camss/camss-csid.h
|+++ b/drivers/media/platform/qcom/camss/camss-csid.h
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
2 out of 2 hunks ignored
can't find file to patch at input line 91
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c b/drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c
|index dac8d2ecf..0632095f7 100644
|--- a/drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c
|+++ b/drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
10 out of 10 hunks ignored
can't find file to patch at input line 543
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss-csiphy.c b/drivers/media/platform/qcom/camss/camss-csiphy.c
|index 539ac4888..85c9174b9 100644
|--- a/drivers/media/platform/qcom/camss/camss-csiphy.c
|+++ b/drivers/media/platform/qcom/camss/camss-csiphy.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
3 out of 3 hunks ignored
can't find file to patch at input line 588
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss-csiphy.h b/drivers/media/platform/qcom/camss/camss-csiphy.h
|index 9d9657b82..2ebb307be 100644
|--- a/drivers/media/platform/qcom/camss/camss-csiphy.h
|+++ b/drivers/media/platform/qcom/camss/camss-csiphy.h
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
1 out of 1 hunk ignored
can't find file to patch at input line 606
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss.c b/drivers/media/platform/qcom/camss/camss.c
|index 2123f6388..bd9792274 100644
|--- a/drivers/media/platform/qcom/camss/camss.c
|+++ b/drivers/media/platform/qcom/camss/camss.c
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
4 out of 4 hunks ignored
can't find file to patch at input line 656
Perhaps you used the wrong -p or --strip option?
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss.h b/drivers/media/platform/qcom/camss/camss.h
|index 93d691c8a..15b6cdc5d 100644
|--- a/drivers/media/platform/qcom/camss/camss.h
|+++ b/drivers/media/platform/qcom/camss/camss.h
--------------------------
File to patch: 
Skip this patch? [y] 
Skipping patch.
1 out of 1 hunk ignored
```

summary: 0 hunks would apply, 0 failed
## symbol probes

```
== aw86927 FF_CUSTOM (0806)
(none)

== qcom_battmgr charge unit / current limit (0805)
(none)

== dpu cmd encoder teardown (0801)
(none)

== dp_display disconnect handling (0802)
(none)

== camss cphy settle (0808)
(none)
```
