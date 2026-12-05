# cerro patch audit

- armadaos tree: `/home/runner/work/_temp/src/linux-7.2.6`
- active in series: 0800-drm-panel-raydium-rm692h0.patch, 0803-pci-qcom-wcn7850-enumeration.patch, 0804-soc-qcom-pmic-glink-pdr.patch, 0807-net-ipa-cerro-lte.patch

## 0800-drm-panel-raydium-rm692h0.patch
status in series: ACTIVE
files: 4
- `drivers/gpu/drm/msm/dsi/dsi_host.c`
- `drivers/gpu/drm/panel/Kconfig`
- `drivers/gpu/drm/panel/Makefile`
- `drivers/gpu/drm/panel/panel-raydium-rm692h0.c`

```
Hmm...  Looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/gpu/drm/msm/dsi/dsi_host.c b/drivers/gpu/drm/msm/dsi/dsi_host.c
|--- a/drivers/gpu/drm/msm/dsi/dsi_host.c
|+++ b/drivers/gpu/drm/msm/dsi/dsi_host.c
--------------------------
checking file drivers/gpu/drm/msm/dsi/dsi_host.c
Using Plan A...
Hunk #1 succeeded at 3373.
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
```

summary: 4 hunks would apply, 0 skipped (already applied/reversed), 0 failed

## 0801-drm-msm-dpu-cmd-teardown.patch
status in series: deferred
files: 2
- `drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c`
- `drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c`

```
Hmm...  Looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c b/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c
|index 778e231d4..7d3e7c7a8 100644
|--- a/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c
|+++ b/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c
--------------------------
checking file drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c
Using Plan A...
Reversed (or previously applied) patch detected!  Skipping patch.
Hunk #1 ignored at 133.
Hunk #2 ignored at 182.
Hunk #3 ignored at 1157.
Hunk #4 ignored at 1190.
Hunk #5 ignored at 2178.
Hunk #6 ignored at 2324.
6 out of 6 hunks ignored
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c b/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c
|index 45079ee59..111f9dd5e 100644
|--- a/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c
|+++ b/drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c
--------------------------
checking file drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c
Using Plan A...
Reversed (or previously applied) patch detected!  Skipping patch.
Hunk #1 ignored at 538.
Hunk #2 ignored at 566.
2 out of 2 hunks ignored
done
```

summary: 0 hunks would apply, 8 skipped (already applied/reversed), 0 failed

## 0802-drm-msm-dp-display.patch
status in series: deferred
files: 1
- `drivers/gpu/drm/msm/dp/dp_display.c`

```
Hmm...  Looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/gpu/drm/msm/dp/dp_display.c b/drivers/gpu/drm/msm/dp/dp_display.c
|index dc6f33809..6f8f36713 100644
|--- a/drivers/gpu/drm/msm/dp/dp_display.c
|+++ b/drivers/gpu/drm/msm/dp/dp_display.c
--------------------------
checking file drivers/gpu/drm/msm/dp/dp_display.c
Using Plan A...
Hunk #1 FAILED at 696.
Hunk #2 FAILED at 709.
Hunk #3 succeeded at 762 (offset 40 lines).
2 out of 3 hunks FAILED
done
```

### failing hunks

hunk #1 failed at line 696

patch hunk (`drivers/gpu/drm/msm/dp/dp_display.c`):
```
@@ -696,8 +696,10 @@ enum drm_mode_status msm_dp_bridge_mode_valid(struct drm_bridge *bridge,
 	struct msm_dp_display_private *msm_dp_display;
 	struct msm_dp_link_info *link_info;
 	u32 mode_rate_khz = 0, supported_rate_khz = 0, mode_bpp = 0;
+	u32 link_pclk_khz = mode->clock;
 	struct msm_dp *dp;
 	int mode_pclk_khz = mode->clock;
+	bool is_yuv_420;
 
 	dp = to_dp_bridge(bridge)->msm_dp_display;
 
```

current file around line 696:
```
       661  	rate = dp->link->link_params.rate;
       662  
       663  	if (dp->audio_supported) {
       664  		dp->audio->bw_code = drm_dp_link_rate_to_bw_code(rate);
       665  		dp->audio->lane_count = dp->link->link_params.num_lanes;
       666  	}
       667  
       668  	/* signal the connect event late to synchronize video and display */
       669  	msm_dp_display_handle_plugged_change(msm_dp_display, true);
       670  
       671  	if (msm_dp_display->psr_supported)
       672  		msm_dp_ctrl_config_psr(dp->ctrl);
       673  
       674  	return 0;
       675  }
       676  
       677  static int msm_dp_display_disable(struct msm_dp_display_private *dp)
       678  {
       679  	struct msm_dp *msm_dp_display = &dp->msm_dp_display;
       680  
       681  	if (!msm_dp_display->power_on)
       682  		return 0;
       683  
       684  	/* wait only if audio was enabled */
       685  	if (msm_dp_display->audio_enabled) {
       686  		/* signal the disconnect event */
       687  		msm_dp_display_handle_plugged_change(msm_dp_display, false);
       688  		if (!wait_for_completion_timeout(&dp->audio_comp,
       689  				HZ * 5))
       690  			DRM_ERROR("audio comp timeout\n");
       691  	}
       692  
       693  	msm_dp_display->audio_enabled = false;
       694  
       695  	if (dp->link->sink_count == 0) {
       696  		/*
       697  		 * irq_hpd with sink_count = 0
       698  		 * hdmi unplugged out of dongle
       699  		 */
       700  		msm_dp_ctrl_off_link_stream(dp->ctrl);
       701  	} else {
       702  		/*
       703  		 * unplugged interrupt
       704  		 * dongle unplugged out of DUT
       705  		 */
       706  		msm_dp_ctrl_off(dp->ctrl);
       707  		msm_dp_display_host_phy_exit(dp);
       708  	}
       709  
       710  	msm_dp_display->power_on = false;
       711  
       712  	drm_dbg_dp(dp->drm_dev, "sink count: %d\n", dp->link->sink_count);
       713  	return 0;
       714  }
       715  
       716  /**
       717   * msm_dp_bridge_mode_valid - callback to determine if specified mode is valid
       718   * @bridge: Pointer to drm bridge structure
       719   * @info: display info
       720   * @mode: Pointer to drm mode structure
       721   * Returns: Validity status for specified mode
       722   */
       723  enum drm_mode_status msm_dp_bridge_mode_valid(struct drm_bridge *bridge,
       724  					  const struct drm_display_info *info,
       725  					  const struct drm_display_mode *mode)
       726  {
       727  	const u32 num_components = 3, default_bpp = 24;
       728  	struct msm_dp_display_private *msm_dp_display;
       729  	struct msm_dp_link_info *link_info;
       730  	u32 mode_rate_khz = 0, supported_rate_khz = 0, mode_bpp = 0;
       731  	struct msm_dp *dp;
```

hunk #2 failed at line 709

patch hunk (`drivers/gpu/drm/msm/dp/dp_display.c`):
```
@@ -709,10 +711,15 @@ enum drm_mode_status msm_dp_bridge_mode_valid(struct drm_bridge *bridge,
 	msm_dp_display = container_of(dp, struct msm_dp_display_private, msm_dp_display);
 	link_info = &msm_dp_display->panel->link_info;
 
-	if ((drm_mode_is_420_only(&dp->connector->display_info, mode) &&
-	     msm_dp_display->panel->vsc_sdp_supported) ||
-	     msm_dp_wide_bus_available(dp))
+	is_yuv_420 = drm_mode_is_420_only(&dp->connector->display_info, mode);
+	if (is_yuv_420 && !msm_dp_display->panel->vsc_sdp_supported)
+		return MODE_NO_420;
+
+	/* Wide bus halves the interface clock, not the DP link payload. */
+	if (is_yuv_420 || msm_dp_display->wide_bus_supported)
 		mode_pclk_khz /= 2;
+	if (is_yuv_420)
+		link_pclk_khz /= 2;
 
 	if (mode_pclk_khz > DP_MAX_PIXEL_CLK_KHZ)
 		return MODE_CLOCK_HIGH;
```

current file around line 709:
```
       674  	return 0;
       675  }
       676  
       677  static int msm_dp_display_disable(struct msm_dp_display_private *dp)
       678  {
       679  	struct msm_dp *msm_dp_display = &dp->msm_dp_display;
       680  
       681  	if (!msm_dp_display->power_on)
       682  		return 0;
       683  
       684  	/* wait only if audio was enabled */
       685  	if (msm_dp_display->audio_enabled) {
       686  		/* signal the disconnect event */
       687  		msm_dp_display_handle_plugged_change(msm_dp_display, false);
       688  		if (!wait_for_completion_timeout(&dp->audio_comp,
       689  				HZ * 5))
       690  			DRM_ERROR("audio comp timeout\n");
       691  	}
       692  
       693  	msm_dp_display->audio_enabled = false;
       694  
       695  	if (dp->link->sink_count == 0) {
       696  		/*
       697  		 * irq_hpd with sink_count = 0
       698  		 * hdmi unplugged out of dongle
       699  		 */
       700  		msm_dp_ctrl_off_link_stream(dp->ctrl);
       701  	} else {
       702  		/*
       703  		 * unplugged interrupt
       704  		 * dongle unplugged out of DUT
       705  		 */
       706  		msm_dp_ctrl_off(dp->ctrl);
       707  		msm_dp_display_host_phy_exit(dp);
       708  	}
       709  
       710  	msm_dp_display->power_on = false;
       711  
       712  	drm_dbg_dp(dp->drm_dev, "sink count: %d\n", dp->link->sink_count);
       713  	return 0;
       714  }
       715  
       716  /**
       717   * msm_dp_bridge_mode_valid - callback to determine if specified mode is valid
       718   * @bridge: Pointer to drm bridge structure
       719   * @info: display info
       720   * @mode: Pointer to drm mode structure
       721   * Returns: Validity status for specified mode
       722   */
       723  enum drm_mode_status msm_dp_bridge_mode_valid(struct drm_bridge *bridge,
       724  					  const struct drm_display_info *info,
       725  					  const struct drm_display_mode *mode)
       726  {
       727  	const u32 num_components = 3, default_bpp = 24;
       728  	struct msm_dp_display_private *msm_dp_display;
       729  	struct msm_dp_link_info *link_info;
       730  	u32 mode_rate_khz = 0, supported_rate_khz = 0, mode_bpp = 0;
       731  	struct msm_dp *dp;
       732  	int mode_pclk_khz = mode->clock;
       733  	bool is_yuv_420;
       734  
       735  	dp = to_dp_bridge(bridge)->msm_dp_display;
       736  
       737  	if (!dp || !mode_pclk_khz || !dp->connector) {
       738  		DRM_ERROR("invalid params\n");
       739  		return -EINVAL;
       740  	}
       741  
       742  	msm_dp_display = container_of(dp, struct msm_dp_display_private, msm_dp_display);
       743  	link_info = &msm_dp_display->panel->link_info;
       744  
```

summary: 1 hunks would apply, 0 skipped (already applied/reversed), 2 failed

## 0803-pci-qcom-wcn7850-enumeration.patch
status in series: ACTIVE
files: 3
- `drivers/pci/controller/dwc/pcie-qcom.c`
- `drivers/pci/pwrctrl/Kconfig`
- `drivers/net/wireless/ath/ath12k/Kconfig`

```
Hmm...  Looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/pci/controller/dwc/pcie-qcom.c b/drivers/pci/controller/dwc/pcie-qcom.c
|index d8eb52857..55cd914a1 100644
|--- a/drivers/pci/controller/dwc/pcie-qcom.c
|+++ b/drivers/pci/controller/dwc/pcie-qcom.c
--------------------------
checking file drivers/pci/controller/dwc/pcie-qcom.c
Using Plan A...
Hunk #1 succeeded at 116.
Hunk #2 succeeded at 673 (offset 2 lines).
Hunk #3 succeeded at 1448 (offset 2 lines).
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/pci/pwrctrl/Kconfig b/drivers/pci/pwrctrl/Kconfig
|index 9eec767cd..ecfd49993 100644
|--- a/drivers/pci/pwrctrl/Kconfig
|+++ b/drivers/pci/pwrctrl/Kconfig
--------------------------
checking file drivers/pci/pwrctrl/Kconfig
Using Plan A...
Hunk #1 succeeded at 7.
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/net/wireless/ath/ath12k/Kconfig b/drivers/net/wireless/ath/ath12k/Kconfig
|index 4a2b240f9..e90f4b58b 100644
|--- a/drivers/net/wireless/ath/ath12k/Kconfig
|+++ b/drivers/net/wireless/ath/ath12k/Kconfig
--------------------------
checking file drivers/net/wireless/ath/ath12k/Kconfig
Using Plan A...
Hunk #1 succeeded at 6.
done
```

summary: 5 hunks would apply, 0 skipped (already applied/reversed), 0 failed

## 0804-soc-qcom-pmic-glink-pdr.patch
status in series: ACTIVE
files: 1
- `drivers/soc/qcom/pmic_glink.c`

```
Hmm...  Looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/soc/qcom/pmic_glink.c b/drivers/soc/qcom/pmic_glink.c
|index 304226157..5004faa25 100644
|--- a/drivers/soc/qcom/pmic_glink.c
|+++ b/drivers/soc/qcom/pmic_glink.c
--------------------------
checking file drivers/soc/qcom/pmic_glink.c
Using Plan A...
Hunk #1 succeeded at 281.
Hunk #2 succeeded at 394.
done
```

summary: 2 hunks would apply, 0 skipped (already applied/reversed), 0 failed

## 0805-power-supply-qcom-battmgr.patch
status in series: deferred
files: 1
- `drivers/power/supply/qcom_battmgr.c`

```
Hmm...  Looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/power/supply/qcom_battmgr.c b/drivers/power/supply/qcom_battmgr.c
|index 490137a23..03d9a7acc 100644
|--- a/drivers/power/supply/qcom_battmgr.c
|+++ b/drivers/power/supply/qcom_battmgr.c
--------------------------
checking file drivers/power/supply/qcom_battmgr.c
Using Plan A...
Hunk #1 succeeded at 998 (offset 24 lines).
Hunk #2 succeeded at 1149 (offset 85 lines).
Hunk #3 succeeded at 1192 (offset 85 lines).
Hunk #4 succeeded at 1665 (offset 124 lines).
Hunk #5 succeeded at 1710 (offset 124 lines).
Hunk #6 FAILED at 1646.
Hunk #7 succeeded at 1819 (offset 131 lines).
1 out of 7 hunks FAILED
done
```

### failing hunks

hunk #6 failed at line 1646

patch hunk (`drivers/power/supply/qcom_battmgr.c`):
```
@@ -1616,6 +1646,7 @@ static const struct of_device_id qcom_battmgr_of_variants[] = {
 	{ .compatible = "qcom,sc8180x-pmic-glink", .data = (void *)QCOM_BATTMGR_SC8280XP },
 	{ .compatible = "qcom,sc8280xp-pmic-glink", .data = (void *)QCOM_BATTMGR_SC8280XP },
 	{ .compatible = "qcom,sm8550-pmic-glink", .data = (void *)QCOM_BATTMGR_SM8550 },
+	{ .compatible = "qcom,sm8650-pmic-glink", .data = (void *)QCOM_BATTMGR_SM8550 },
 	{ .compatible = "qcom,x1e80100-pmic-glink", .data = (void *)QCOM_BATTMGR_X1E80100 },
 	/* Unmatched devices falls back to QCOM_BATTMGR_SM8350 */
 	{}
```

current file around line 1646:
```
      1611  		}
      1612  
      1613  		battmgr->error = le32_to_cpu(resp->intval.result);
      1614  		if (battmgr->error)
      1615  			goto out_complete;
      1616  
      1617  		switch (property) {
      1618  		case USB_ONLINE:
      1619  			battmgr->usb.online = le32_to_cpu(resp->intval.value);
      1620  			break;
      1621  		case USB_VOLT_NOW:
      1622  			battmgr->usb.voltage_now = le32_to_cpu(resp->intval.value);
      1623  			break;
      1624  		case USB_VOLT_MAX:
      1625  			battmgr->usb.voltage_max = le32_to_cpu(resp->intval.value);
      1626  			break;
      1627  		case USB_CURR_NOW:
      1628  			battmgr->usb.current_now = le32_to_cpu(resp->intval.value);
      1629  			break;
      1630  		case USB_CURR_MAX:
      1631  			battmgr->usb.current_max = le32_to_cpu(resp->intval.value);
      1632  			break;
      1633  		case USB_ADAP_TYPE:
      1634  			battmgr->usb.adapter_type = le32_to_cpu(resp->intval.value);
      1635  			break;
      1636  		case USB_INPUT_CURR_LIMIT:
      1637  			battmgr->usb.current_limit = le32_to_cpu(resp->intval.value);
      1638  			break;
      1639  		case USB_TYPE:
      1640  			battmgr->usb.usb_type = le32_to_cpu(resp->intval.value);
      1641  			break;
      1642  		default:
      1643  			dev_warn(battmgr->dev, "unknown property %#x\n", property);
      1644  			break;
      1645  		}
      1646  		break;
      1647  	case BATTMGR_WLS_PROPERTY_GET:
      1648  		property = le32_to_cpu(resp->intval.property);
      1649  		if (payload_len != sizeof(resp->intval)) {
      1650  			dev_warn(battmgr->dev,
      1651  				 "invalid payload length for %#x request: %zd\n",
      1652  				 property, payload_len);
      1653  			battmgr->error = -ENODATA;
      1654  			return;
      1655  		}
      1656  
      1657  		battmgr->error = le32_to_cpu(resp->intval.result);
      1658  		if (battmgr->error)
      1659  			goto out_complete;
      1660  
      1661  		switch (property) {
      1662  		case WLS_ONLINE:
      1663  			battmgr->wireless.online = le32_to_cpu(resp->intval.value);
      1664  			break;
      1665  		case WLS_VOLT_NOW:
      1666  			battmgr->wireless.voltage_now = le32_to_cpu(resp->intval.value);
      1667  			break;
      1668  		case WLS_VOLT_MAX:
      1669  			battmgr->wireless.voltage_max = le32_to_cpu(resp->intval.value);
      1670  			break;
      1671  		case WLS_CURR_NOW:
      1672  			battmgr->wireless.current_now = le32_to_cpu(resp->intval.value);
      1673  			break;
      1674  		case WLS_CURR_MAX:
      1675  			battmgr->wireless.current_max = le32_to_cpu(resp->intval.value);
      1676  			break;
      1677  		default:
      1678  			dev_warn(battmgr->dev, "unknown property %#x\n", property);
      1679  			break;
      1680  		}
      1681  		break;
```

summary: 6 hunks would apply, 0 skipped (already applied/reversed), 1 failed

## 0806-input-aw86927-custom-waveform.patch
status in series: deferred
files: 1
- `drivers/input/misc/aw86927.c`

```
Hmm...  Looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/input/misc/aw86927.c b/drivers/input/misc/aw86927.c
|index f53b8f004..784bc5c8d 100644
|--- a/drivers/input/misc/aw86927.c
|+++ b/drivers/input/misc/aw86927.c
--------------------------
checking file drivers/input/misc/aw86927.c
Using Plan A...
Hunk #1 succeeded at 18 (offset 1 line).
Hunk #2 succeeded at 186 (offset 10 lines).
Hunk #3 FAILED at 204.
Hunk #4 succeeded at 249 (offset 12 lines).
Hunk #5 FAILED at 358.
Hunk #6 succeeded at 411 (offset 39 lines).
Hunk #7 FAILED at 405.
Hunk #8 FAILED at 428.
Hunk #9 FAILED at 438.
Hunk #10 succeeded at 705 (offset 47 lines).
Hunk #11 succeeded at 900 (offset 61 lines).
5 out of 11 hunks FAILED
done
```

### failing hunks

hunk #3 failed at line 204

patch hunk (`drivers/input/misc/aw86927.c`):
```
@@ -193,7 +204,17 @@ struct aw86927_data {
 	struct i2c_client *client;
 	struct regmap *regmap;
 	struct gpio_desc *reset_gpio;
+	/* The input event lock protects the selected effect and effect slots. */
 	u16 level;
+	int custom_id;
+	struct aw86927_custom_effect *effects;
+	int (*ff_upload)(struct input_dev *dev, struct ff_effect *effect,
+			 struct ff_effect *old);
+	int (*ff_playback)(struct input_dev *dev, int id, int value);
+
+	/* RAM cache is used only by the playback worker after probe. */
+	u16 ram_length;
+	u8 ram_samples[AW86927_CUSTOM_MAX_SAMPLES];
 };
 
 static const struct regmap_config aw86927_regmap_config = {
```

current file around line 204:
```
       169  #define AW86927_ANACFG12_BST_SKIP_SHUTDOWN	1
       170  
       171  #define AW86927_ANACFG13_REG			0x72
       172  #define AW86927_ANACFG13_BST_PC_MASK		GENMASK(7, 4)
       173  #define AW86927_ANACFG13_BST_PEAKCUR_3P45A	6
       174  
       175  #define AW86927_ANACFG15_REG			0x74
       176  #define AW86927_ANACFG15_BST_PEAK_MODE_MASK	GENMASK(7, 7)
       177  #define AW86927_ANACFG15_BST_PEAK_BACK		1
       178  
       179  #define AW86927_ANACFG16_REG			0x75
       180  #define AW86927_ANACFG16_BST_SRC_MASK		GENMASK(4, 4)
       181  #define AW86927_ANACFG16_BST_SRC_3NS		0
       182  
       183  /* default value of base addr */
       184  #define AW86927_RAM_BASE_ADDR			0x800
       185  #define AW86927_BASEADDRH_VAL			0x08
       186  #define AW86927_BASEADDRL_VAL			0x00
       187  
       188  enum aw86927_work_mode {
       189  	AW86927_STANDBY_MODE,
       190  	AW86927_RAM_MODE,
       191  };
       192  
       193  enum aw86927_model {
       194  	AW86927,
       195  	AW86937,
       196  	AW86938,
       197  };
       198  
       199  struct aw86927_data {
       200  	enum aw86927_model model;
       201  	struct work_struct play_work;
       202  	struct device *dev;
       203  	struct input_dev *input_dev;
       204  	struct i2c_client *client;
       205  	struct regmap *regmap;
       206  	struct gpio_desc *reset_gpio;
       207  	bool suspended;
       208  	u16 level;
       209  };
       210  
       211  static const struct regmap_config aw86927_regmap_config = {
       212  	.reg_bits = 8,
       213  	.val_bits = 8,
       214  	.cache_type = REGCACHE_NONE,
       215  	.max_register = 0x80,
       216  };
       217  
       218  /*
       219   * Sine wave representing the magnitude of the drive to be used.
       220   * Data is encoded in two's complement.
       221   *   round(84 * sin(x / 16.25))
       222   */
       223  static const u8 aw86927_waveform[] = {
       224  	0x00, 0x05, 0x0a, 0x0f, 0x14, 0x1a, 0x1f, 0x23, 0x28, 0x2d, 0x31, 0x35,
       225  	0x39, 0x3d, 0x41, 0x44, 0x47, 0x4a, 0x4c, 0x4f, 0x51, 0x52, 0x53, 0x54,
       226  	0x55, 0x55, 0x55, 0x55, 0x55, 0x54, 0x52, 0x51, 0x4f, 0x4d, 0x4a, 0x47,
       227  	0x44, 0x41, 0x3d, 0x3a, 0x36, 0x31, 0x2d, 0x28, 0x24, 0x1f, 0x1a, 0x15,
       228  	0x10, 0x0a, 0x05, 0x00, 0xfc, 0xf6, 0xf1, 0xec, 0xe7, 0xe2, 0xdd, 0xd8,
       229  	0xd4, 0xcf, 0xcb, 0xc7, 0xc3, 0xbf, 0xbc, 0xb9, 0xb6, 0xb4, 0xb1, 0xb0,
       230  	0xae, 0xad, 0xac, 0xab, 0xab, 0xab, 0xab, 0xab, 0xac, 0xae, 0xaf, 0xb1,
       231  	0xb3, 0xb6, 0xb8, 0xbc, 0xbf, 0xc2, 0xc6, 0xca, 0xce, 0xd3, 0xd7, 0xdc,
       232  	0xe1, 0xe6, 0xeb, 0xf0, 0xf5, 0xfb
       233  };
       234  
       235  struct aw86927_sram_waveform_header {
       236  	u8 version;
       237  	__be16 start_address;
       238  	__be16 end_address;
       239  } __packed;
```

hunk #5 failed at line 358

patch hunk (`drivers/input/misc/aw86927.c`):
```
@@ -343,13 +368,147 @@ static int aw86927_haptics_play(struct input_dev *dev, void *data, struct ff_eff
 		return 0;
 
 	haptics->level = level;
+	haptics->custom_id = -1;
 
 	schedule_work(&haptics->play_work);
 
 	return 0;
 }
 
-static int aw86927_play_sine(struct aw86927_data *haptics)
+static int aw86927_write_wave(struct aw86927_data *haptics,
+			       const u8 *samples, u16 length)
+{
+	u16 start = AW86927_RAM_BASE_ADDR +
+		    sizeof(struct aw86927_sram_waveform_header);
+	struct aw86927_sram_waveform_header header = {
+		.version = 1,
+		.start_address = cpu_to_be16(start),
+		.end_address = cpu_to_be16(start + length - 1),
+	};
+	int err;
+
+	err = aw86927_set_ram_address(haptics);
+	if (err)
+		return err;
+
+	err = regmap_noinc_write(haptics->regmap, AW86927_RAMDATA_REG,
+				 &header, sizeof(header));
+	if (err)
+		return err;
+
+	err = regmap_noinc_write(haptics->regmap, AW86927_RAMDATA_REG,
+				 samples, length);
+	if (err)
+		return err;
+
+	memcpy(haptics->ram_samples, samples, length);
+	haptics->ram_length = length;
+	return 0;
+}
+
+static int aw86927_load_wave(struct aw86927_data *haptics,
+			      const u8 *samples, u16 length)
+{
+	int err, disable_err;
+
+	if (haptics->ram_length == length &&
+	    !memcmp(haptics->ram_samples, samples, length))
+		return 0;
+
+	haptics->ram_length = 0;
+	err = regmap_update_bits(haptics->regmap, AW86927_SYSCTRL3_REG,
+				 AW86927_SYSCTRL3_EN_RAMINIT_MASK,
+				 AW86927_SYSCTRL3_EN_RAMINIT_MASK);
+	if (err)
+		return err;
+
+	usleep_range(1000, 1500);
+	err = aw86927_write_wave(haptics, samples, length);
+	disable_err = regmap_clear_bits(haptics->regmap, AW86927_SYSCTRL3_REG,
+					AW86927_SYSCTRL3_EN_RAMINIT_MASK);
+	if (disable_err)
+		haptics->ram_length = 0;
+
+	return err ?: disable_err;
+}
+
+static bool aw86927_is_custom(const struct ff_effect *effect)
+{
+	return effect->type == FF_PERIODIC &&
+	       effect->u.periodic.waveform == FF_CUSTOM;
+}
+
+static int aw86927_custom_upload(struct input_dev *dev, struct ff_effect *effect,
+				  struct ff_effect *old)
+{
+	struct aw86927_data *haptics = input_get_drvdata(dev);
+	const struct ff_periodic_effect *periodic = &effect->u.periodic;
+	struct aw86927_custom_effect custom = {};
+	s16 *data;
+	int sum = 0;
+	u32 i;
+
+	if (!aw86927_is_custom(effect))
+		return haptics->ff_upload(dev, effect, old);
+
+	if (periodic->custom_len < 2 ||
+	    periodic->custom_len > AW86927_CUSTOM_MAX_SAMPLES ||
+	    periodic->magnitude <= 0 || periodic->offset || periodic->phase ||
+	    periodic->envelope.attack_length || periodic->envelope.fade_length ||
+	    effect->replay.delay || effect->trigger.button)
+		return -EINVAL;
+
+	data = memdup_user(periodic->custom_data,
+			   periodic->custom_len * sizeof(*data));
+	if (IS_ERR(data))
+		return PTR_ERR(data);
+
+	for (i = 0; i < periodic->custom_len; i++) {
+		int sample = data[i] * AW86927_CUSTOM_MAX_AMPLITUDE / 32768;
+
+		sum += sample;
+		custom.samples[i] = sample;
+	}
+	kfree(data);
+
+	/* Avoid DC and abrupt start/stop drive on the linear actuator. */
+	if (custom.samples[0] || custom.samples[i - 1] || abs(sum) > 2 * (int)i)
+		return -EINVAL;
+
+	custom.length = i;
+	custom.level = periodic->magnitude * 2;
+	guard(spinlock_irq)(&dev->event_lock);
+	haptics->effects[effect->id] = custom;
+	/* The driver has copied the waveform and never retains a user pointer. */
+	effect->u.periodic.custom_data = NULL;
+
+	return 0;
+}
+
+static int aw86927_effect_playback(struct input_dev *dev, int id, int value)
+{
+	struct aw86927_data *haptics = input_get_drvdata(dev);
+
+	if (!aw86927_is_custom(&dev->ff->effects[id]))
+		return haptics->ff_playback(dev, id, value);
+
+	/* Do not interrupt system notifications for a short click. */
+	if (haptics->level)
+		return 0;
+
+	if (value > 0)
+		haptics->custom_id = id;
+	else if (haptics->custom_id == id)
+		haptics->custom_id = -1;
+	else
+		return 0;
+
+	schedule_work(&haptics->play_work);
+	return 0;
+}
+
+static int aw86927_play_ram(struct aw86927_data *haptics, u16 level,
+			    const u8 *samples, u16 length, bool loop)
 {
 	int err;
 
```

current file around line 358:
```
       323  		break;
       324  	}
       325  
       326  	return 0;
       327  }
       328  
       329  static int aw86927_stop(struct aw86927_data *haptics)
       330  {
       331  	bool aw8693x = haptics->model != AW86927;
       332  	int err;
       333  
       334  	if (aw8693x) {
       335  		err = regmap_update_bits(haptics->regmap, AW86927_PLAYCFG3_REG,
       336  					 AW86927_PLAYCFG3_PLAY_MODE_MASK,
       337  					 AW8693X_PLAYCFG3_PLAY_MODE_STOP);
       338  		if (err)
       339  			return err;
       340  	}
       341  
       342  	err = regmap_write(haptics->regmap, AW86927_PLAYCFG4_REG,
       343  			   aw8693x ? AW86927_PLAYCFG4_GO : AW86927_PLAYCFG4_STOP);
       344  	if (err) {
       345  		dev_err(haptics->dev, "Failed to stop playback: %d\n", err);
       346  		return err;
       347  	}
       348  
       349  	err = aw86927_wait_enter_standby(haptics);
       350  	if (!err)
       351  		return 0;
       352  
       353  	/*
       354  	 * The AW8693x reliably reaches standby through the stop mode above, so a
       355  	 * timeout there is fatal; the AW86927 sometimes needs the nudge.
       356  	 */
       357  	if (aw8693x)
       358  		return err;
       359  
       360  	dev_err(haptics->dev, "Failed to enter standby, trying to force it\n");
       361  
       362  	return aw86927_play_mode(haptics, AW86927_STANDBY_MODE);
       363  }
       364  
       365  static int aw86927_haptics_play(struct input_dev *dev, void *data, struct ff_effect *effect)
       366  {
       367  	struct aw86927_data *haptics = input_get_drvdata(dev);
       368  	int level;
       369  
       370  	level = effect->u.rumble.strong_magnitude;
       371  	if (!level)
       372  		level = effect->u.rumble.weak_magnitude;
       373  
       374  	/* Record latest desired level even while suspended. */
       375  	if (haptics->suspended) {
       376  		WRITE_ONCE(haptics->level, level);
       377  		return 0;
       378  	}
       379  
       380  	/* If level does not change, don't restart playback */
       381  	if (READ_ONCE(haptics->level) == level)
       382  		return 0;
       383  
       384  	WRITE_ONCE(haptics->level, level);
       385  
       386  	schedule_work(&haptics->play_work);
       387  
       388  	return 0;
       389  }
       390  
       391  static int aw86927_play_sine(struct aw86927_data *haptics, u16 level)
       392  {
       393  	int err;
```

hunk #7 failed at line 405

patch hunk (`drivers/input/misc/aw86927.c`):
```
@@ -386,11 +549,11 @@ static int aw86927_play_sine(struct aw86927_data *haptics)
 				 AW86927_WAVCFG9_REG,
 				 AW86927_WAVCFG9_SEQ1LOOP_MASK,
 				 FIELD_PREP(AW86927_WAVCFG9_SEQ1LOOP_MASK,
-					    AW86927_WAVCFG9_SEQ1LOOP_INFINITELY));
+					    loop ? AW86927_WAVCFG9_SEQ1LOOP_INFINITELY : 0));
 	if (err)
 		return err;
 
-	err = regmap_write(haptics->regmap, AW86927_PLAYCFG2_REG, haptics->level * 0x80 / 0xffff);
+	err = regmap_write(haptics->regmap, AW86927_PLAYCFG2_REG, level * 0x80 / 0xffff);
 	if (err)
 		return err;
 
```

current file around line 405:
```
       370  	level = effect->u.rumble.strong_magnitude;
       371  	if (!level)
       372  		level = effect->u.rumble.weak_magnitude;
       373  
       374  	/* Record latest desired level even while suspended. */
       375  	if (haptics->suspended) {
       376  		WRITE_ONCE(haptics->level, level);
       377  		return 0;
       378  	}
       379  
       380  	/* If level does not change, don't restart playback */
       381  	if (READ_ONCE(haptics->level) == level)
       382  		return 0;
       383  
       384  	WRITE_ONCE(haptics->level, level);
       385  
       386  	schedule_work(&haptics->play_work);
       387  
       388  	return 0;
       389  }
       390  
       391  static int aw86927_play_sine(struct aw86927_data *haptics, u16 level)
       392  {
       393  	int err;
       394  
       395  	err = aw86927_stop(haptics);
       396  	if (err)
       397  		return err;
       398  
       399  	err = aw86927_play_mode(haptics, AW86927_RAM_MODE);
       400  	if (err)
       401  		return err;
       402  
       403  	err = regmap_update_bits(haptics->regmap, AW86927_PLAYCFG3_REG,
       404  				 haptics->model == AW86927 ?
       405  				 AW86927_PLAYCFG3_AUTO_BST_MASK :
       406  				 AW8693X_PLAYCFG3_AUTO_BST_MASK,
       407  				 haptics->model == AW86927 ?
       408  				 FIELD_PREP(AW86927_PLAYCFG3_AUTO_BST_MASK,
       409  					    AW86927_PLAYCFG3_AUTO_BST_ENABLE) :
       410  				 AW8693X_PLAYCFG3_AUTO_BST_MASK);
       411  	if (err)
       412  		return err;
       413  
       414  	/* Set waveseq 1 to the first wave */
       415  	err = regmap_update_bits(haptics->regmap, AW86927_WAVCFG1_REG,
       416  				 AW86927_WAVCFG1_WAVSEQ1_MASK,
       417  				 FIELD_PREP(AW86927_WAVCFG1_WAVSEQ1_MASK, 1));
       418  	if (err)
       419  		return err;
       420  
       421  	/* set wavseq 2 to zero */
       422  	err = regmap_update_bits(haptics->regmap, AW86927_WAVCFG2_REG,
       423  				 AW86927_WAVCFG2_WAVSEQ2_MASK,
       424  				 FIELD_PREP(AW86927_WAVCFG2_WAVSEQ2_MASK, 0));
       425  	if (err)
       426  		return err;
       427  
       428  	err = regmap_update_bits(haptics->regmap,
       429  				 AW86927_WAVCFG9_REG,
       430  				 AW86927_WAVCFG9_SEQ1LOOP_MASK,
       431  				 FIELD_PREP(AW86927_WAVCFG9_SEQ1LOOP_MASK,
       432  					    AW86927_WAVCFG9_SEQ1LOOP_INFINITELY));
       433  	if (err)
       434  		return err;
       435  
       436  	err = regmap_write(haptics->regmap, AW86927_PLAYCFG2_REG,
       437  			   level * 0x80 / 0xffff);
       438  	if (err)
       439  		return err;
       440  
```

hunk #8 failed at line 428

patch hunk (`drivers/input/misc/aw86927.c`):
```
@@ -409,6 +572,10 @@ static void aw86927_close(struct input_dev *input)
 	int err;
 
 	cancel_work_sync(&haptics->play_work);
+	scoped_guard(spinlock_irq, &input->event_lock) {
+		haptics->custom_id = -1;
+		haptics->level = 0;
+	}
 
 	err = aw86927_stop(haptics);
 	if (err)
```

current file around line 428:
```
       393  	int err;
       394  
       395  	err = aw86927_stop(haptics);
       396  	if (err)
       397  		return err;
       398  
       399  	err = aw86927_play_mode(haptics, AW86927_RAM_MODE);
       400  	if (err)
       401  		return err;
       402  
       403  	err = regmap_update_bits(haptics->regmap, AW86927_PLAYCFG3_REG,
       404  				 haptics->model == AW86927 ?
       405  				 AW86927_PLAYCFG3_AUTO_BST_MASK :
       406  				 AW8693X_PLAYCFG3_AUTO_BST_MASK,
       407  				 haptics->model == AW86927 ?
       408  				 FIELD_PREP(AW86927_PLAYCFG3_AUTO_BST_MASK,
       409  					    AW86927_PLAYCFG3_AUTO_BST_ENABLE) :
       410  				 AW8693X_PLAYCFG3_AUTO_BST_MASK);
       411  	if (err)
       412  		return err;
       413  
       414  	/* Set waveseq 1 to the first wave */
       415  	err = regmap_update_bits(haptics->regmap, AW86927_WAVCFG1_REG,
       416  				 AW86927_WAVCFG1_WAVSEQ1_MASK,
       417  				 FIELD_PREP(AW86927_WAVCFG1_WAVSEQ1_MASK, 1));
       418  	if (err)
       419  		return err;
       420  
       421  	/* set wavseq 2 to zero */
       422  	err = regmap_update_bits(haptics->regmap, AW86927_WAVCFG2_REG,
       423  				 AW86927_WAVCFG2_WAVSEQ2_MASK,
       424  				 FIELD_PREP(AW86927_WAVCFG2_WAVSEQ2_MASK, 0));
       425  	if (err)
       426  		return err;
       427  
       428  	err = regmap_update_bits(haptics->regmap,
       429  				 AW86927_WAVCFG9_REG,
       430  				 AW86927_WAVCFG9_SEQ1LOOP_MASK,
       431  				 FIELD_PREP(AW86927_WAVCFG9_SEQ1LOOP_MASK,
       432  					    AW86927_WAVCFG9_SEQ1LOOP_INFINITELY));
       433  	if (err)
       434  		return err;
       435  
       436  	err = regmap_write(haptics->regmap, AW86927_PLAYCFG2_REG,
       437  			   level * 0x80 / 0xffff);
       438  	if (err)
       439  		return err;
       440  
       441  	/* Start playback */
       442  	err = regmap_write(haptics->regmap, AW86927_PLAYCFG4_REG, AW86927_PLAYCFG4_GO);
       443  	if (err)
       444  		return err;
       445  
       446  	return 0;
       447  }
       448  
       449  static void aw86927_close(struct input_dev *input)
       450  {
       451  	struct aw86927_data *haptics = input_get_drvdata(input);
       452  	struct device *dev = &haptics->client->dev;
       453  	int err;
       454  
       455  	cancel_work_sync(&haptics->play_work);
       456  	WRITE_ONCE(haptics->level, 0);
       457  
       458  	err = aw86927_stop(haptics);
       459  	if (err)
       460  		dev_err(dev, "Failed to close the Driver: %d\n", err);
       461  }
       462  
       463  static void aw86927_haptics_play_work(struct work_struct *work)
```

hunk #9 failed at line 438

patch hunk (`drivers/input/misc/aw86927.c`):
```
@@ -419,16 +586,27 @@ static void aw86927_haptics_play_work(struct work_struct *work)
 {
 	struct aw86927_data *haptics =
 		container_of(work, struct aw86927_data, play_work);
-	struct device *dev = &haptics->client->dev;
+	struct aw86927_custom_effect custom = {};
+	u16 level;
 	int err;
 
-	if (haptics->level)
-		err = aw86927_play_sine(haptics);
+	scoped_guard(spinlock_irq, &haptics->input_dev->event_lock) {
+		level = haptics->level;
+		if (haptics->custom_id >= 0)
+			custom = haptics->effects[haptics->custom_id];
+	}
+
+	if (level)
+		err = aw86927_play_ram(haptics, level, aw86927_waveform,
+				      ARRAY_SIZE(aw86927_waveform), true);
+	else if (custom.length)
+		err = aw86927_play_ram(haptics, custom.level, custom.samples,
+				      custom.length, false);
 	else
 		err = aw86927_stop(haptics);
 
 	if (err)
-		dev_err(dev, "Failed to execute work command: %d\n", err);
+		dev_err_ratelimited(haptics->dev, "Failed to play haptic effect: %d\n", err);
 }
 
 static void aw86927_hw_reset(struct aw86927_data *haptics)
```

current file around line 438:
```
       403  	err = regmap_update_bits(haptics->regmap, AW86927_PLAYCFG3_REG,
       404  				 haptics->model == AW86927 ?
       405  				 AW86927_PLAYCFG3_AUTO_BST_MASK :
       406  				 AW8693X_PLAYCFG3_AUTO_BST_MASK,
       407  				 haptics->model == AW86927 ?
       408  				 FIELD_PREP(AW86927_PLAYCFG3_AUTO_BST_MASK,
       409  					    AW86927_PLAYCFG3_AUTO_BST_ENABLE) :
       410  				 AW8693X_PLAYCFG3_AUTO_BST_MASK);
       411  	if (err)
       412  		return err;
       413  
       414  	/* Set waveseq 1 to the first wave */
       415  	err = regmap_update_bits(haptics->regmap, AW86927_WAVCFG1_REG,
       416  				 AW86927_WAVCFG1_WAVSEQ1_MASK,
       417  				 FIELD_PREP(AW86927_WAVCFG1_WAVSEQ1_MASK, 1));
       418  	if (err)
       419  		return err;
       420  
       421  	/* set wavseq 2 to zero */
       422  	err = regmap_update_bits(haptics->regmap, AW86927_WAVCFG2_REG,
       423  				 AW86927_WAVCFG2_WAVSEQ2_MASK,
       424  				 FIELD_PREP(AW86927_WAVCFG2_WAVSEQ2_MASK, 0));
       425  	if (err)
       426  		return err;
       427  
       428  	err = regmap_update_bits(haptics->regmap,
       429  				 AW86927_WAVCFG9_REG,
       430  				 AW86927_WAVCFG9_SEQ1LOOP_MASK,
       431  				 FIELD_PREP(AW86927_WAVCFG9_SEQ1LOOP_MASK,
       432  					    AW86927_WAVCFG9_SEQ1LOOP_INFINITELY));
       433  	if (err)
       434  		return err;
       435  
       436  	err = regmap_write(haptics->regmap, AW86927_PLAYCFG2_REG,
       437  			   level * 0x80 / 0xffff);
       438  	if (err)
       439  		return err;
       440  
       441  	/* Start playback */
       442  	err = regmap_write(haptics->regmap, AW86927_PLAYCFG4_REG, AW86927_PLAYCFG4_GO);
       443  	if (err)
       444  		return err;
       445  
       446  	return 0;
       447  }
       448  
       449  static void aw86927_close(struct input_dev *input)
       450  {
       451  	struct aw86927_data *haptics = input_get_drvdata(input);
       452  	struct device *dev = &haptics->client->dev;
       453  	int err;
       454  
       455  	cancel_work_sync(&haptics->play_work);
       456  	WRITE_ONCE(haptics->level, 0);
       457  
       458  	err = aw86927_stop(haptics);
       459  	if (err)
       460  		dev_err(dev, "Failed to close the Driver: %d\n", err);
       461  }
       462  
       463  static void aw86927_haptics_play_work(struct work_struct *work)
       464  {
       465  	struct aw86927_data *haptics =
       466  		container_of(work, struct aw86927_data, play_work);
       467  	struct device *dev = &haptics->client->dev;
       468  	u16 level = READ_ONCE(haptics->level);
       469  	int err;
       470  
       471  	if (level)
       472  		err = aw86927_play_sine(haptics, level);
       473  	else
```

summary: 6 hunks would apply, 0 skipped (already applied/reversed), 5 failed

## 0807-net-ipa-cerro-lte.patch
status in series: ACTIVE
files: 5
- `drivers/net/ipa/data/ipa_data-v5.5.c`
- `drivers/net/ipa/ipa_endpoint.c`
- `drivers/net/ipa/ipa_endpoint.h`
- `drivers/net/ipa/ipa_modem.c`
- `drivers/net/ipa/ipa_qmi.c`

```
Hmm...  Looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/net/ipa/data/ipa_data-v5.5.c b/drivers/net/ipa/data/ipa_data-v5.5.c
|index 741ae21d9..43a9eba64 100644
|--- a/drivers/net/ipa/data/ipa_data-v5.5.c
|+++ b/drivers/net/ipa/data/ipa_data-v5.5.c
--------------------------
checking file drivers/net/ipa/data/ipa_data-v5.5.c
Using Plan A...
Hunk #1 succeeded at 135.
Hunk #2 succeeded at 171.
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/net/ipa/ipa_endpoint.c b/drivers/net/ipa/ipa_endpoint.c
|index 0bd9b9fbb..34c1d1946 100644
|--- a/drivers/net/ipa/ipa_endpoint.c
|+++ b/drivers/net/ipa/ipa_endpoint.c
--------------------------
checking file drivers/net/ipa/ipa_endpoint.c
Using Plan A...
Hunk #1 succeeded at 521.
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/net/ipa/ipa_endpoint.h b/drivers/net/ipa/ipa_endpoint.h
|index e7d8ae6c6..637c51c03 100644
|--- a/drivers/net/ipa/ipa_endpoint.h
|+++ b/drivers/net/ipa/ipa_endpoint.h
--------------------------
checking file drivers/net/ipa/ipa_endpoint.h
Using Plan A...
Hunk #1 succeeded at 204.
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/net/ipa/ipa_modem.c b/drivers/net/ipa/ipa_modem.c
|index 9b136f6b8..333a1a837 100644
|--- a/drivers/net/ipa/ipa_modem.c
|+++ b/drivers/net/ipa/ipa_modem.c
--------------------------
checking file drivers/net/ipa/ipa_modem.c
Using Plan A...
Hunk #1 succeeded at 98.
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/net/ipa/ipa_qmi.c b/drivers/net/ipa/ipa_qmi.c
|index d771f3a71..9082cd4c5 100644
|--- a/drivers/net/ipa/ipa_qmi.c
|+++ b/drivers/net/ipa/ipa_qmi.c
--------------------------
checking file drivers/net/ipa/ipa_qmi.c
Using Plan A...
Hunk #1 succeeded at 380.
Hunk #2 succeeded at 390.
done
```

summary: 7 hunks would apply, 0 skipped (already applied/reversed), 0 failed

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
Hmm...  Looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss-csid-gen2.c b/drivers/media/platform/qcom/camss/camss-csid-gen2.c
|index eadcb2f7e..a5b406cc8 100644
|--- a/drivers/media/platform/qcom/camss/camss-csid-gen2.c
|+++ b/drivers/media/platform/qcom/camss/camss-csid-gen2.c
--------------------------
checking file drivers/media/platform/qcom/camss/camss-csid-gen2.c
Using Plan A...
Hunk #1 succeeded at 183.
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss-csid-gen3.c b/drivers/media/platform/qcom/camss/camss-csid-gen3.c
|index 0fdbf75fb..85d77b90b 100644
|--- a/drivers/media/platform/qcom/camss/camss-csid-gen3.c
|+++ b/drivers/media/platform/qcom/camss/camss-csid-gen3.c
--------------------------
checking file drivers/media/platform/qcom/camss/camss-csid-gen3.c
Using Plan A...
Hunk #1 succeeded at 66.
Hunk #2 succeeded at 117.
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss-csid.c b/drivers/media/platform/qcom/camss/camss-csid.c
|index 48459b46a..353703a8d 100644
|--- a/drivers/media/platform/qcom/camss/camss-csid.c
|+++ b/drivers/media/platform/qcom/camss/camss-csid.c
--------------------------
checking file drivers/media/platform/qcom/camss/camss-csid.c
Using Plan A...
Hunk #1 succeeded at 547.
Hunk #2 succeeded at 1286 (offset -5 lines).
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss-csid.h b/drivers/media/platform/qcom/camss/camss-csid.h
|index 5296b10f6..e65590b0d 100644
|--- a/drivers/media/platform/qcom/camss/camss-csid.h
|+++ b/drivers/media/platform/qcom/camss/camss-csid.h
--------------------------
checking file drivers/media/platform/qcom/camss/camss-csid.h
Using Plan A...
Hunk #1 succeeded at 44.
Hunk #2 succeeded at 75.
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c b/drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c
|index dac8d2ecf..0632095f7 100644
|--- a/drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c
|+++ b/drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c
--------------------------
checking file drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c
Using Plan A...
Hunk #1 succeeded at 14.
Hunk #2 succeeded at 50.
Hunk #3 succeeded at 153.
Hunk #4 succeeded at 228.
Hunk #5 succeeded at 1275 (offset 117 lines).
Hunk #6 succeeded at 1403 (offset 117 lines).
Hunk #7 succeeded at 1423 (offset 117 lines).
Hunk #8 succeeded at 1478 (offset 118 lines).
Hunk #9 succeeded at 1591 (offset 118 lines).
Hunk #10 FAILED at 1514.
1 out of 10 hunks FAILED
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss-csiphy.c b/drivers/media/platform/qcom/camss/camss-csiphy.c
|index 539ac4888..85c9174b9 100644
|--- a/drivers/media/platform/qcom/camss/camss-csiphy.c
|+++ b/drivers/media/platform/qcom/camss/camss-csiphy.c
--------------------------
checking file drivers/media/platform/qcom/camss/camss-csiphy.c
Using Plan A...
Hunk #1 succeeded at 145.
Hunk #2 succeeded at 154.
Hunk #3 succeeded at 285.
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss-csiphy.h b/drivers/media/platform/qcom/camss/camss-csiphy.h
|index 9d9657b82..2ebb307be 100644
|--- a/drivers/media/platform/qcom/camss/camss-csiphy.h
|+++ b/drivers/media/platform/qcom/camss/camss-csiphy.h
--------------------------
checking file drivers/media/platform/qcom/camss/camss-csiphy.h
Using Plan A...
Hunk #1 succeeded at 30.
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss.c b/drivers/media/platform/qcom/camss/camss.c
|index 2123f6388..bd9792274 100644
|--- a/drivers/media/platform/qcom/camss/camss.c
|+++ b/drivers/media/platform/qcom/camss/camss.c
--------------------------
checking file drivers/media/platform/qcom/camss/camss.c
Using Plan A...
Hunk #1 succeeded at 4971 (offset 343 lines).
Hunk #2 succeeded at 4979 (offset 343 lines).
Hunk #3 succeeded at 5103 (offset 343 lines).
Hunk #4 succeeded at 5112 (offset 343 lines).
Hmm...  The next patch looks like a unified diff to me...
The text leading up to this was:
--------------------------
|diff --git a/drivers/media/platform/qcom/camss/camss.h b/drivers/media/platform/qcom/camss/camss.h
|index 93d691c8a..15b6cdc5d 100644
|--- a/drivers/media/platform/qcom/camss/camss.h
|+++ b/drivers/media/platform/qcom/camss/camss.h
--------------------------
checking file drivers/media/platform/qcom/camss/camss.h
Using Plan A...
Hunk #1 succeeded at 170 (offset 1 line).
done
```

### failing hunks

hunk #10 failed at line 1514

patch hunk (`drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c`):
```
@@ -1213,53 +1514,16 @@ static int csiphy_init(struct csiphy_device *csiphy)
 		return -ENOMEM;
 
 	csiphy->regs = regs;
-	regs->offset = 0x800;
 	regs->common_status_offset = 0xb0;
 
 	switch (csiphy->camss->res->version) {
-	case CAMSS_845:
-		regs->lane_regs = &lane_regs_sdm845[0];
-		regs->lane_array_size = ARRAY_SIZE(lane_regs_sdm845);
-		break;
-	case CAMSS_2290:
-	case CAMSS_6150:
-		regs->lane_regs = &lane_regs_qcm2290[0];
-		regs->lane_array_size = ARRAY_SIZE(lane_regs_qcm2290);
-		break;
-	case CAMSS_6350:
-		regs->lane_regs = &lane_regs_sm6350[0];
-		regs->lane_array_size = ARRAY_SIZE(lane_regs_sm6350);
-		break;
-	case CAMSS_7280:
-	case CAMSS_8250:
-		regs->lane_regs = &lane_regs_sm8250[0];
-		regs->lane_array_size = ARRAY_SIZE(lane_regs_sm8250);
-		break;
-	case CAMSS_8280XP:
-		regs->lane_regs = &lane_regs_sc8280xp[0];
-		regs->lane_array_size = ARRAY_SIZE(lane_regs_sc8280xp);
-		break;
 	case CAMSS_X1E80100:
-		regs->lane_regs = &lane_regs_x1e80100[0];
-		regs->lane_array_size = ARRAY_SIZE(lane_regs_x1e80100);
-		regs->offset = 0x1000;
-		break;
 	case CAMSS_8550:
-		regs->lane_regs = &lane_regs_sm8550[0];
-		regs->lane_array_size = ARRAY_SIZE(lane_regs_sm8550);
-		regs->offset = 0x1000;
-		break;
 	case CAMSS_8650:
-		regs->lane_regs = &lane_regs_sm8650[0];
-		regs->lane_array_size = ARRAY_SIZE(lane_regs_sm8650);
 		regs->offset = 0x1000;
 		break;
-	case CAMSS_8300:
-	case CAMSS_8775P:
-		regs->lane_regs = &lane_regs_sa8775p[0];
-		regs->lane_array_size = ARRAY_SIZE(lane_regs_sa8775p);
-		break;
 	default:
+		regs->offset = 0x800;
 		break;
 	}
 
```

current file around line 1514:
```
```

summary: 25 hunks would apply, 0 skipped (already applied/reversed), 1 failed

## armadaos replay log

```
target files in our patches: 27
  drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c
  drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c
  drivers/gpu/drm/msm/dp/dp_display.c
  drivers/gpu/drm/msm/dsi/dsi_host.c
  drivers/gpu/drm/panel/Kconfig
  drivers/gpu/drm/panel/Makefile
  drivers/gpu/drm/panel/panel-raydium-rm692h0.c
  drivers/input/misc/aw86927.c
  drivers/media/platform/qcom/camss/camss-csid-gen2.c
  drivers/media/platform/qcom/camss/camss-csid-gen3.c
  drivers/media/platform/qcom/camss/camss-csid.c
  drivers/media/platform/qcom/camss/camss-csid.h
  drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c
  drivers/media/platform/qcom/camss/camss-csiphy.c
  drivers/media/platform/qcom/camss/camss-csiphy.h
  drivers/media/platform/qcom/camss/camss.c
  drivers/media/platform/qcom/camss/camss.h
  drivers/net/ipa/data/ipa_data-v5.5.c
  drivers/net/ipa/ipa_endpoint.c
  drivers/net/ipa/ipa_endpoint.h
  drivers/net/ipa/ipa_modem.c
  drivers/net/ipa/ipa_qmi.c
  drivers/net/wireless/ath/ath12k/Kconfig
  drivers/pci/controller/dwc/pcie-qcom.c
  drivers/pci/pwrctrl/Kconfig
  drivers/power/supply/qcom_battmgr.c
  drivers/soc/qcom/pmic_glink.c

armadaos patches touching those files: 49 of 337

  ok    0010-msm-resource-cleanup.patch
  ok    0048-drm-msm-dsi-reparent-byte-pixel-src-to-xo-on-disable.patch
  ok    0048a-drm-msm-dsi-round-byte-clock-rate-after-reparenting-to-PLL.patch
  ok    0078-drm-msm-dpu-fix-vblank-timestamps-on-command-mode-panels.patch
  ok    0016-rp5-smooth-brightness-adjustment.patch
  ok    0056_Xm-Plus-XM91080G-panel.patch
  ok    0028-drm-panel-Add-panel-driver-for-Chipone-ICNA35XX-base.patch
  ok    0051-gpu-panel-add-Pocket-ACE-panel-driver.patch
  ok    0052-gpu-panel-add-Pocket-DMG-panel-driver.patch
  ok    0055_Synaptics-TD4328-LCD-panel.patch
  ok    0057_DDIC-CH13726A-panel.patch
  ok    0062-gpu-drm-panel-add-wt0630-panel.patch
  ok    0063-gpu-drm-panel-add-wt0600-1k-panel.patch
  ok    0104-drm-panel-Add-Retroid-Pocket-6-panel.patch
  ok    0105-drm-panel-Add-Retroid-Pocket-Nova-panel.patch
  ok    0064_Mangmi-Air-Y-Pro-panel.patch
  ok    0503-ROCKNIX-battery-name.patch
  ok    0901-power-supply-qcom-battmgr-fix-charge-unit.patch
  ok    0902-power-supply-qcom-battmgr-expose-charge-now.patch
  ok    0063-gpu-drm-panel-add-pocket-fit-panel.patch
  ok    0001-msm-dsi-restore-wide_bus-bpp-calculation.patch
  ok    0301-drm-panel-add-ayaneo-ar18-panel.patch
  ok    0141-drm-panel-add-nt36536-and-dsc-packet-support.patch
  ok    0142-drm-msm-elden-dsc12-10bpc.patch
  ok    0143-drm-msm-elden-cphy-link-clocks.patch
  ok    0144-drm-msm-elden-bonded-command-dma.patch
  FAIL  0149-power-supply-qcom-battmgr-sm8750-reporting.patch
        Hunk #4 FAILED at 957.
        Hunk #5 succeeded at 941 (offset -33 lines).
        Hunk #6 succeeded at 1640 (offset -51 lines).
        Hunk #7 succeeded at 1664 (offset -51 lines).
        Hunk #8 succeeded at 1724 (offset -51 lines).
        1 out of 8 hunks FAILED -- saving rejects to file drivers/power/supply/qcom_battmgr.c.rej
  ok    0150-power-supply-qcom-battmgr-sm8750-usb-current.patch
  ok    0175-drm-msm-baldur-dsc12-video.patch
  ok    0177-power-supply-battmgr-baldur-usb-current.patch
  ok    0180-drm-msm-baldur-fifo-pll-teardown.patch
  FAIL  0190-drm-msm-baldur-vfp-switch.patch
        patching file drivers/gpu/drm/msm/disp/dpu1/dpu_hw_intf.c
        patching file drivers/gpu/drm/msm/disp/dpu1/dpu_hw_intf.h
        patching file drivers/gpu/drm/msm/dsi/dsi.c
        patching file drivers/gpu/drm/msm/dsi/dsi.h
        patching file drivers/gpu/drm/msm/dsi/dsi_host.c
        patching file drivers/gpu/drm/msm/msm_drv.h
  FAIL  0191-drm-msm-baldur-idle-refresh.patch
        patching file drivers/gpu/drm/msm/disp/dpu1/dpu_hw_ctl.c
        patching file drivers/gpu/drm/msm/disp/dpu1/dpu_hw_ctl.h
        patching file drivers/gpu/drm/msm/dsi/dsi.c
        patching file drivers/gpu/drm/msm/dsi/dsi.h
        patching file drivers/gpu/drm/msm/dsi/dsi_host.c
        patching file drivers/gpu/drm/msm/msm_drv.h
  ok    0191a-drm-msm-dpu-baldur-idle-refresh-timeouts.patch
  ok    0197-drm-msm-dp-restore-kaanapali-DP0-and-idle-guard.patch
  ok    0204-drm-msm-baldur-flush-shared-ctl-once.patch
  ok    0208a-Input-aw86927-fix-the-7-V-boost-reference-for-AW8693.patch
  ok    0208b-Input-aw86927-widen-the-AW86938-boost-mode-mask.patch
  ok    0208d-Input-aw86927-add-support-for-Awinic-AW86937.patch
  ok    0208e-Input-aw86927-handle-the-AW8693X-play-and-boost-regi.patch
  ok    0208f-Input-aw86927-stop-playback-over-suspend-and-on-shut.patch
  ok    0208g-Input-aw86927-retry-playback-after-failed-suspend.patch
  ok    0214-pci-qcom-baldur-disable-slot-hotplug-capabilities.patch
  ok    0220-drm-msm-dp-baldur-balance-plugged-runtime-pm.patch
  ok    0221-drm-msm-dp-baldur-retrain-after-quick-replug.patch
  ok    0712-drm-panel-add-novatek-nt36532.patch
  ok    0714-drm-msm-dsi-bootloader-controller-phy-state.patch
  ok    0240-media-camss-unwind-power-and-stream-failures.patch
  ok    0241-media-camss-add-sm8750-csid980-capture.patch

applied 46, failed 3
```
