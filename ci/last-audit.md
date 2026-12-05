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
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/gpu/drm/msm/dsi/dsi_host.c
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/gpu/drm/panel/Kconfig
Hunk #1 succeeded at 890 (offset 130 lines).
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/gpu/drm/panel/Makefile
Hunk #1 succeeded at 87 (offset 11 lines).
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/gpu/drm/panel/panel-raydium-rm692h0.c
```

summary: 2 hunks would apply, 0 failed

## 0801-drm-msm-dpu-cmd-teardown.patch
status in series: deferred
files: 2
- `drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c`
- `drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c`

```
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c
Reversed (or previously applied) patch detected!  Skipping patch.
6 out of 6 hunks ignored
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_cmd.c
Reversed (or previously applied) patch detected!  Skipping patch.
2 out of 2 hunks ignored
```

summary: 0 hunks would apply, 0 failed

## 0802-drm-msm-dp-display.patch
status in series: deferred
files: 1
- `drivers/gpu/drm/msm/dp/dp_display.c`

```
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/gpu/drm/msm/dp/dp_display.c
Hunk #1 FAILED at 696.
Hunk #2 FAILED at 709.
Hunk #3 succeeded at 762 (offset 40 lines).
2 out of 3 hunks FAILED
```

### failing hunks, current file context

hunk #1 in `drivers/gpu/drm/msm/dp/dp_display.c`:
```
    --- dp_display.c lines 714-741 ---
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
    --- dp_display.c lines 764-791 ---
       764  	mode_bpp = msm_dp_panel_get_mode_bpp(msm_dp_display->panel,
       765  			mode_bpp, mode_pclk_khz);
       766  
       767  	mode_rate_khz = mode_pclk_khz * mode_bpp;
       768  	supported_rate_khz = link_info->num_lanes * link_info->rate * 8;
       769  
       770  	if (mode_rate_khz > supported_rate_khz)
       771  		return MODE_BAD;
       772  
       773  	return MODE_OK;
       774  }
       775  
       776  int msm_dp_display_get_modes(struct msm_dp *dp)
       777  {
       778  	struct msm_dp_display_private *msm_dp_display;
       779  
       780  	if (!dp) {
       781  		DRM_ERROR("invalid params\n");
       782  		return 0;
       783  	}
       784  
       785  	msm_dp_display = container_of(dp, struct msm_dp_display_private, msm_dp_display);
       786  
       787  	return msm_dp_panel_get_modes(msm_dp_display->panel,
       788  		dp->connector);
       789  }
       790  
       791  bool msm_dp_display_check_video_test(struct msm_dp *dp)
```

hunk #2 in `drivers/gpu/drm/msm/dp/dp_display.c`:
```
    --- dp_display.c lines 728-755 ---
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
       745  	is_yuv_420 = drm_mode_is_420_only(&dp->connector->display_info, mode);
       746  
       747  	/*
       748  	 * YUV 420 is carried over DP by signalling the colorimetry through a
       749  	 * VSC SDP, so a 420-only mode cannot be driven without VSC SDP support.
       750  	 */
       751  	if (is_yuv_420 && !msm_dp_display->panel->vsc_sdp_supported)
       752  		return MODE_NO_420;
       753  
       754  	if (is_yuv_420 || msm_dp_display->wide_bus_supported)
       755  		mode_pclk_khz /= 2;
    --- dp_display.c lines 771-798 ---
       771  		return MODE_BAD;
       772  
       773  	return MODE_OK;
       774  }
       775  
       776  int msm_dp_display_get_modes(struct msm_dp *dp)
       777  {
       778  	struct msm_dp_display_private *msm_dp_display;
       779  
       780  	if (!dp) {
       781  		DRM_ERROR("invalid params\n");
       782  		return 0;
       783  	}
       784  
       785  	msm_dp_display = container_of(dp, struct msm_dp_display_private, msm_dp_display);
       786  
       787  	return msm_dp_panel_get_modes(msm_dp_display->panel,
       788  		dp->connector);
       789  }
       790  
       791  bool msm_dp_display_check_video_test(struct msm_dp *dp)
       792  {
       793  	struct msm_dp_display_private *msm_dp_display;
       794  
       795  	msm_dp_display = container_of(dp, struct msm_dp_display_private, msm_dp_display);
       796  
       797  	return msm_dp_display->panel->video_test;
       798  }
```

summary: 1 hunks would apply, 2 failed

## 0803-pci-qcom-wcn7850-enumeration.patch
status in series: ACTIVE
files: 3
- `drivers/pci/controller/dwc/pcie-qcom.c`
- `drivers/pci/pwrctrl/Kconfig`
- `drivers/net/wireless/ath/ath12k/Kconfig`

```
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/pci/controller/dwc/pcie-qcom.c
Hunk #2 succeeded at 673 (offset 2 lines).
Hunk #3 succeeded at 1448 (offset 2 lines).
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/pci/pwrctrl/Kconfig
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/net/wireless/ath/ath12k/Kconfig
```

summary: 2 hunks would apply, 0 failed

## 0804-soc-qcom-pmic-glink-pdr.patch
status in series: ACTIVE
files: 1
- `drivers/soc/qcom/pmic_glink.c`

```
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/soc/qcom/pmic_glink.c
```

summary: 0 hunks would apply, 0 failed

## 0805-power-supply-qcom-battmgr.patch
status in series: deferred
files: 1
- `drivers/power/supply/qcom_battmgr.c`

```
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/power/supply/qcom_battmgr.c
Hunk #1 succeeded at 998 (offset 24 lines).
Hunk #2 succeeded at 1149 (offset 85 lines).
Hunk #3 succeeded at 1192 (offset 85 lines).
Hunk #4 succeeded at 1665 (offset 124 lines).
Hunk #5 succeeded at 1710 (offset 124 lines).
Hunk #6 FAILED at 1646.
Hunk #7 succeeded at 1819 (offset 131 lines).
1 out of 7 hunks FAILED
```

### failing hunks, current file context

hunk #6 in `drivers/power/supply/qcom_battmgr.c`:
```
    --- qcom_battmgr.c lines 1728-1755 ---
      1728  {
      1729  	struct qcom_battmgr *battmgr = priv;
      1730  
      1731  	if (state == SERVREG_SERVICE_STATE_UP) {
      1732  		battmgr->service_up = true;
      1733  		schedule_work(&battmgr->enable_work);
      1734  	} else {
      1735  		battmgr->service_up = false;
      1736  	}
      1737  }
      1738  
      1739  static const struct of_device_id qcom_battmgr_of_variants[] = {
      1740  	{ .compatible = "qcom,glymur-pmic-glink", .data = (void *)QCOM_BATTMGR_X1E80100 },
      1741  	{ .compatible = "qcom,kaanapali-pmic-glink", .data = (void *)QCOM_BATTMGR_SM8550 },
      1742  	{ .compatible = "qcom,sc8180x-pmic-glink", .data = (void *)QCOM_BATTMGR_SC8280XP },
      1743  	{ .compatible = "qcom,sc8280xp-pmic-glink", .data = (void *)QCOM_BATTMGR_SC8280XP },
      1744  	{ .compatible = "qcom,sm8550-pmic-glink", .data = (void *)QCOM_BATTMGR_SM8550 },
      1745  	{ .compatible = "qcom,sm8750-pmic-glink", .data = (void *)QCOM_BATTMGR_SM8750 },
      1746  	{ .compatible = "qcom,x1e80100-pmic-glink", .data = (void *)QCOM_BATTMGR_X1E80100 },
      1747  	/* Unmatched devices falls back to QCOM_BATTMGR_SM8350 */
      1748  	{}
      1749  };
      1750  
      1751  static char *qcom_battmgr_battery[] = { "battery" };
      1752  
      1753  static int qcom_battmgr_probe(struct auxiliary_device *adev,
      1754  			      const struct auxiliary_device_id *id)
      1755  {
```

summary: 6 hunks would apply, 1 failed

## 0806-input-aw86927-custom-waveform.patch
status in series: deferred
files: 1
- `drivers/input/misc/aw86927.c`

```
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/input/misc/aw86927.c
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
```

### failing hunks, current file context

hunk #3 in `drivers/input/misc/aw86927.c`:
```
    --- aw86927.c lines 190-217 ---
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
```

hunk #5 in `drivers/input/misc/aw86927.c`:
```
    --- aw86927.c lines 250-277 ---
       250  static int aw86927_wait_enter_standby(struct aw86927_data *haptics)
       251  {
       252  	unsigned int reg_val;
       253  	int err;
       254  
       255  	err = regmap_read_poll_timeout(haptics->regmap, AW86927_GLBRD5_REG, reg_val,
       256  				       (FIELD_GET(AW86927_GLBRD5_STATE_MASK, reg_val) ==
       257  						AW86927_GLBRD5_STATE_STANDBY),
       258  				       2500, 2500 * 100);
       259  
       260  	if (err) {
       261  		dev_err(haptics->dev, "did not enter standby: %d\n", err);
       262  		return err;
       263  	}
       264  	return 0;
       265  }
       266  
       267  static int aw86927_play_mode(struct aw86927_data *haptics, u8 play_mode)
       268  {
       269  	int err;
       270  
       271  	switch (play_mode) {
       272  	case AW86927_STANDBY_MODE:
       273  		/* Briefly toggle standby, then toggle back to standby off */
       274  		err = regmap_update_bits(haptics->regmap,
       275  					 AW86927_SYSCTRL3_REG,
       276  					 AW86927_SYSCTRL3_STANDBY_MASK,
       277  					 FIELD_PREP(AW86927_SYSCTRL3_STANDBY_MASK,
    --- aw86927.c lines 312-339 ---
       312  			return err;
       313  
       314  		err = regmap_update_bits(haptics->regmap,
       315  					 AW86927_VBATCTRL_REG,
       316  					 AW86927_VBATCTRL_VBAT_MODE_MASK,
       317  					 FIELD_PREP(AW86927_VBATCTRL_VBAT_MODE_MASK,
       318  						    haptics->model == AW86927 ?
       319  						    AW86927_VBATCTRL_VBAT_MODE_SW : 1));
       320  		if (err)
       321  			return err;
       322  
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
```

hunk #7 in `drivers/input/misc/aw86927.c`:
```
    --- aw86927.c lines 415-442 ---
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
```

hunk #8 in `drivers/input/misc/aw86927.c`:
```
    --- aw86927.c lines 239-266 ---
       239  } __packed;
       240  
       241  static const struct aw86927_sram_waveform_header sram_waveform_header = {
       242  	.version = 0x01,
       243  	.start_address = cpu_to_be16(AW86927_RAM_BASE_ADDR +
       244  			sizeof(struct aw86927_sram_waveform_header)),
       245  	.end_address = cpu_to_be16(AW86927_RAM_BASE_ADDR +
       246  			sizeof(struct aw86927_sram_waveform_header) +
       247  			ARRAY_SIZE(aw86927_waveform) - 1),
       248  };
       249  
       250  static int aw86927_wait_enter_standby(struct aw86927_data *haptics)
       251  {
       252  	unsigned int reg_val;
       253  	int err;
       254  
       255  	err = regmap_read_poll_timeout(haptics->regmap, AW86927_GLBRD5_REG, reg_val,
       256  				       (FIELD_GET(AW86927_GLBRD5_STATE_MASK, reg_val) ==
       257  						AW86927_GLBRD5_STATE_STANDBY),
       258  				       2500, 2500 * 100);
       259  
       260  	if (err) {
       261  		dev_err(haptics->dev, "did not enter standby: %d\n", err);
       262  		return err;
       263  	}
       264  	return 0;
       265  }
       266  
    --- aw86927.c lines 255-282 ---
       255  	err = regmap_read_poll_timeout(haptics->regmap, AW86927_GLBRD5_REG, reg_val,
       256  				       (FIELD_GET(AW86927_GLBRD5_STATE_MASK, reg_val) ==
       257  						AW86927_GLBRD5_STATE_STANDBY),
       258  				       2500, 2500 * 100);
       259  
       260  	if (err) {
       261  		dev_err(haptics->dev, "did not enter standby: %d\n", err);
       262  		return err;
       263  	}
       264  	return 0;
       265  }
       266  
       267  static int aw86927_play_mode(struct aw86927_data *haptics, u8 play_mode)
       268  {
       269  	int err;
       270  
       271  	switch (play_mode) {
       272  	case AW86927_STANDBY_MODE:
       273  		/* Briefly toggle standby, then toggle back to standby off */
       274  		err = regmap_update_bits(haptics->regmap,
       275  					 AW86927_SYSCTRL3_REG,
       276  					 AW86927_SYSCTRL3_STANDBY_MASK,
       277  					 FIELD_PREP(AW86927_SYSCTRL3_STANDBY_MASK,
       278  						    AW86927_SYSCTRL3_STANDBY_ON));
       279  		if (err)
       280  			return err;
       281  
       282  		err = regmap_update_bits(haptics->regmap,
```

hunk #9 in `drivers/input/misc/aw86927.c`:
```
    --- aw86927.c lines 174-201 ---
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
    --- aw86927.c lines 179-206 ---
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
```

summary: 6 hunks would apply, 5 failed

## 0807-net-ipa-cerro-lte.patch
status in series: ACTIVE
files: 5
- `drivers/net/ipa/data/ipa_data-v5.5.c`
- `drivers/net/ipa/ipa_endpoint.c`
- `drivers/net/ipa/ipa_endpoint.h`
- `drivers/net/ipa/ipa_modem.c`
- `drivers/net/ipa/ipa_qmi.c`

```
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/net/ipa/data/ipa_data-v5.5.c
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/net/ipa/ipa_endpoint.c
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/net/ipa/ipa_endpoint.h
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/net/ipa/ipa_modem.c
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/net/ipa/ipa_qmi.c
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
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/media/platform/qcom/camss/camss-csid-gen2.c
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/media/platform/qcom/camss/camss-csid-gen3.c
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/media/platform/qcom/camss/camss-csid.c
Hunk #2 succeeded at 1286 (offset -5 lines).
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/media/platform/qcom/camss/camss-csid.h
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c
Hunk #5 succeeded at 1275 (offset 117 lines).
Hunk #6 succeeded at 1403 (offset 117 lines).
Hunk #7 succeeded at 1423 (offset 117 lines).
Hunk #8 succeeded at 1478 (offset 118 lines).
Hunk #9 succeeded at 1591 (offset 118 lines).
Hunk #10 FAILED at 1514.
1 out of 10 hunks FAILED
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/media/platform/qcom/camss/camss-csiphy.c
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/media/platform/qcom/camss/camss-csiphy.h
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/media/platform/qcom/camss/camss.c
Hunk #1 succeeded at 4971 (offset 343 lines).
Hunk #2 succeeded at 4979 (offset 343 lines).
Hunk #3 succeeded at 5103 (offset 343 lines).
Hunk #4 succeeded at 5112 (offset 343 lines).
(Stripping trailing CRs from patch; use --binary to disable.)
checking file drivers/media/platform/qcom/camss/camss.h
Hunk #1 succeeded at 170 (offset 1 line).
```

### failing hunks, current file context

hunk #10 in `drivers/media/platform/qcom/camss/camss-csiphy-3ph-1-0.c`:
```
    --- camss-csiphy-3ph-1-0.c lines 1317-1344 ---
      1317  	writel_relaxed(0, csiphy->base +
      1318  			  CSIPHY_3PH_CMN_CSI_COMMON_CTRLn(regs->offset, 5));
      1319  
      1320  	writel_relaxed(0, csiphy->base +
      1321  			  CSIPHY_3PH_CMN_CSI_COMMON_CTRLn(regs->offset, 6));
      1322  }
      1323  
      1324  static int csiphy_init(struct csiphy_device *csiphy)
      1325  {
      1326  	struct device *dev = csiphy->camss->dev;
      1327  	struct csiphy_device_regs *regs;
      1328  
      1329  	regs = devm_kmalloc(dev, sizeof(*regs), GFP_KERNEL);
      1330  	if (!regs)
      1331  		return -ENOMEM;
      1332  
      1333  	csiphy->regs = regs;
      1334  	regs->offset = 0x800;
      1335  	regs->common_status_offset = 0xb0;
      1336  
      1337  	switch (csiphy->camss->res->version) {
      1338  	case CAMSS_845:
      1339  		regs->lane_regs = &lane_regs_sdm845[0];
      1340  		regs->lane_array_size = ARRAY_SIZE(lane_regs_sdm845);
      1341  		break;
      1342  	case CAMSS_2290:
      1343  	case CAMSS_6150:
      1344  		regs->lane_regs = &lane_regs_qcm2290[0];
```

summary: 11 hunks would apply, 1 failed
