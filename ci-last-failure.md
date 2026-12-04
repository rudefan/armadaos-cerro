## build-kernel failure (run 15)

```text
203:  ✓ 0529-ASoC-qdsp6-q6apm-fail-the-graph-open-when-the-DSP-rejects-it.patch
364:Hunk #1 FAILED at 2583.
365:1 out of 1 hunk FAILED
406:ERROR: some patches failed. Look for *.rej files in /home/runner/work/_temp/kbuild/linux-7.2.6 and either:
```

### log tail
```text
  ✓ 0720-input-touchscreen-add-nt36532-spi.patch
  ✓ 0721-input-nt36532-scan-for-the-pen-by-default.patch
  ✓ 0722-input-nt36532-parent-the-input-devices-to-the-SPI-device.patch
  ✓ 0730-Bluetooth-btqca-dt-bd-address.patch
  ✓ 0731-power-sequencing-qcom-wcn-reset-pulse.patch
  ✓ 0732-wifi-ath12k-wcn7850-workarounds.patch
  ✓ 0740-ASoC-qcom-common-add-DAI-node-TDM-slot-helpers.patch
  ✓ 0741-ASoC-qcom-common-distinguish-missing-and-invalid-TDM-slots.patch
  ✓ 0742-ASoC-qcom-q6apm-lpass-dais-add-TDM-DAI-operations.patch
  ✓ 0743-ASoC-qcom-audioreach-configure-TDM-sink-endpoint.patch
  ✓ 0744-ASoC-qcom-q6apm-four-speakers.patch
  ✓ 0745-ASoC-dt-bindings-qcom-sm8250-add-tb710fu-card.patch
  ✓ 0746-ASoC-qcom-sc8280xp-add-tb710fu-card.patch
  ✓ 0227-Bluetooth-qca-add-WCN7861-peripheral-setup.patch
  ✓ 0228-drm-msm-dpu-qseed-v11-rotation-boundaries.patch
  ✓ 0229-drm-msm-dpu-program-source-split-order.patch
  ✓ 0230-drm-msm-dpu-elden-candidate-performance.patch
  ✓ 0232-drm-msm-dpu-elden-final-atomic-bandwidth.patch
  ✓ 0234-drm-msm-dpu-qseed-v11-reflected-fetch.patch
  ✓ 0240-media-camss-unwind-power-and-stream-failures.patch
  ✓ 0241-media-camss-add-sm8750-csid980-capture.patch
  ✓ 0242-media-i2c-add-y700-camera-sensors-and-vcm.patch
  ✓ 0243-regulator-add-wl2868c-camera-pmic.patch
  ✓ 0244-dt-bindings-sm8750-camera-interconnect-contract.patch
  ✓ 0245-media-i2c-check-camera-power-cleanup.patch
  ✓ 0246-clk-qcom-gdsc-unwind-partial-registration.patch
  ✓ 0247-clk-qcom-sm8750-titan-top-minimum-icc.patch
  ✓ 0248-regulator-wl2868c-control-output-lifecycle.patch
  ✓ 0249-leds-qcom-flash-fix-v4l2-release.patch
  ✓ 0250-clk-qcom-limit-camera-icc-to-elden.patch
  ✓ 0251-regulator-wl2868c-harden-control-and-output-writes.patch
  ✓ 0252-regulator-report-consumer-disable-status.patch
  ✓ 0253-media-fix-y700-camera-power-and-subdev-lifetime.patch
  ✓ 0254-clk-qcom-retry-idle-gdsc-interconnect-votes.patch
  ✓ 0255-clk-qcom-gcc-sm8750-retain-usb-power-domains.patch
Hmm...  Looks like a unified diff to me...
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
checking file drivers/gpu/drm/msm/dsi/dsi_host.c
Using Plan A...
Hunk #1 FAILED at 2583.
1 out of 1 hunk FAILED
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/gpu/drm/panel/Kconfig b/drivers/gpu/drm/panel/Kconfig
|index 3eac4d0f8..a78d74535 100644
|--- a/drivers/gpu/drm/panel/Kconfig
|+++ b/drivers/gpu/drm/panel/Kconfig
--------------------------
checking file drivers/gpu/drm/panel/Kconfig
Using Plan A...
Hunk #1 succeeded at 890 (offset 130 lines).
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/gpu/drm/panel/Makefile b/drivers/gpu/drm/panel/Makefile
|index c2c5cf817..eb4838a46 100644
|--- a/drivers/gpu/drm/panel/Makefile
|+++ b/drivers/gpu/drm/panel/Makefile
--------------------------
checking file drivers/gpu/drm/panel/Makefile
Using Plan A...
Hunk #1 succeeded at 87 (offset 11 lines).
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/gpu/drm/panel/panel-raydium-rm692h0.c b/drivers/gpu/drm/panel/panel-raydium-rm692h0.c
|new file mode 100644
|index 000000000..912ab9eb2
|--- /dev/null
|+++ b/drivers/gpu/drm/panel/panel-raydium-rm692h0.c
--------------------------
checking file drivers/gpu/drm/panel/panel-raydium-rm692h0.c
Using Plan A...
Hunk #1 succeeded at 1.
done
  ✗ 0800-drm-panel-raydium-rm692h0.patch  (preflight failed in /home/runner/work/_temp/kbuild/linux-7.2.6)
  ✓ 0803-pci-qcom-wcn7850-enumeration.patch
  ✓ 0804-soc-qcom-pmic-glink-pdr.patch
  ✓ 0807-net-ipa-cerro-lte.patch
==> Patches: 340 applied, 1 failed
ERROR: some patches failed. Look for *.rej files in /home/runner/work/_temp/kbuild/linux-7.2.6 and either:
  - refresh the patch against 7.2.6
  - drop it from patches/series (comment out)
  - try an older KERNEL_VERSION that matches the patch base
```

### dsi_host.c around set_display_mode (armadaos tree + patches)
```text
3288:int msm_dsi_host_power_off(struct mipi_dsi_host *host)
3376:int msm_dsi_host_set_display_mode(struct mipi_dsi_host *host,
 * @host: DSI host
 * @mode: the new mode; same as the current one except for vtotal and the
 *        vsync position (see dpu_crtc_vfp_only())
 *
 * Rewrites V_TOTAL in DSI_TOTAL; ACTIVE_V and the vsync position are counted
 * from the end of the frame (va_start = vtotal - vsync_start) and do not
 * change. The stored mode is updated too, so the next power-on programs it.
 */
void msm_dsi_host_update_vtotal(struct mipi_dsi_host *host,
				const struct drm_display_mode *mode)
{
	struct msm_dsi_host *msm_host = to_msm_dsi_host(host);
	u32 total;

	if (msm_host->mode) {
		msm_host->mode->vsync_start = mode->vsync_start;
		msm_host->mode->vsync_end = mode->vsync_end;
		msm_host->mode->vtotal = mode->vtotal;
		msm_host->mode->clock = mode->clock;
	}
	if (!msm_host->power_on)
		return;
	total = dsi_read(msm_host, REG_DSI_TOTAL);
	total &= ~DSI_TOTAL_V_TOTAL__MASK;
	dsi_write(msm_host, REG_DSI_TOTAL, total | DSI_TOTAL_V_TOTAL(mode->vtotal - 1));
}

/*
 * Idle refresh.
 * Rewrite V_TOTAL only; unlike msm_dsi_host_update_vtotal() the stored mode is
 * left alone, so the next power-on programs the committed mode, never the
 * stretched one.
 */
void msm_dsi_host_idle_refresh_live_vtotal(struct mipi_dsi_host *host, u32 vtotal)
{
	struct msm_dsi_host *msm_host = to_msm_dsi_host(host);
	u32 total;

	if (!msm_host->power_on)
		return;
	total = dsi_read(msm_host, REG_DSI_TOTAL);
	total &= ~DSI_TOTAL_V_TOTAL__MASK;
	dsi_write(msm_host, REG_DSI_TOTAL, total | DSI_TOTAL_V_TOTAL(vtotal - 1));
}

int msm_dsi_host_set_display_mode(struct mipi_dsi_host *host,
				  const struct drm_display_mode *mode)
{
	struct msm_dsi_host *msm_host = to_msm_dsi_host(host);

	if (of_machine_is_compatible("lenovo,elden"))
		WRITE_ONCE(msm_host->link_configured, false);

	if (msm_host->mode) {
		drm_mode_destroy(msm_host->dev, msm_host->mode);
		msm_host->mode = NULL;
	}

```
