## build-kernel failure (run 8)

```text
204:  ✓ 0529-ASoC-qdsp6-q6apm-fail-the-graph-open-when-the-DSP-rejects-it.patch
448:PASS a managed subdevice that explicitly enables events is rejected
449:PASS a managed subdevice with custom event callbacks is rejected
518:PASS post-release fault rejects an active PM get without a double disable
7197:  CC [M]  net/ipv4/netfilter/nf_reject_ipv4.o
7203:  CC [M]  net/ipv4/netfilter/nft_reject_ipv4.o
7235:  CC [M]  net/netfilter/nft_reject.o
7238:  CC [M]  net/netfilter/nft_reject_inet.o
7367:  CC [M]  net/ipv6/netfilter/nf_reject_ipv6.o
7372:  CC [M]  net/ipv6/netfilter/nft_reject_ipv6.o
12676:drivers/input/touchscreen/nt36532/nt36xxx_ext_proc.c:1042:9: warning: no previous prototype for ‘nvt_edge_reject_set’ [-Wmissing-prototypes]
12677: 1042 | int32_t nvt_edge_reject_set(int32_t status) {
```

### log tail
```text
  CC      drivers/interconnect/debugfs-client.o
  CC      drivers/interconnect/qcom/sm8550.o
  CC [M]  drivers/soundwire/qcom.o
  CC [M]  drivers/bluetooth/btintel.o
  CC      drivers/interconnect/qcom/sm8650.o
  CC [M]  drivers/hwtracing/coresight/coresight-core.o
  CC      drivers/interconnect/qcom/sm8750.o
  LD [M]  drivers/soundwire/soundwire-bus.o
  LD [M]  drivers/soundwire/soundwire-qcom.o
  CC      drivers/interconnect/icc-clk.o
  CC      drivers/interconnect/qcom/x1e80100.o
  CC [M]  drivers/hwtracing/stm/core.o
  CC      drivers/interconnect/qcom/smd-rpm.o
  CC [M]  drivers/bluetooth/btmrvl_main.o
  CC      drivers/interconnect/qcom/icc-rpm.o
  CC [M]  drivers/hwtracing/coresight/coresight-etm-perf.o
  CC [M]  drivers/hwtracing/stm/policy.o
  CC      drivers/interconnect/qcom/icc-rpm-clocks.o
  CC [M]  drivers/bluetooth/btmrvl_debugfs.o
  CC [M]  drivers/hwtracing/stm/p_basic.o
  CC [M]  drivers/hwtracing/coresight/coresight-platform.o
  CC [M]  drivers/interconnect/qcom/msm8916.o
  CC [M]  drivers/hwtracing/stm/p_sys-t.o
  CC [M]  drivers/interconnect/qcom/qcs404.o
  LD [M]  drivers/hwtracing/stm/stm_core.o
  LD [M]  drivers/hwtracing/stm/stm_p_basic.o
  LD [M]  drivers/hwtracing/stm/stm_p_sys-t.o
  CC [M]  drivers/hwtracing/coresight/coresight-sysfs.o
  CC [M]  drivers/bluetooth/btmrvl_sdio.o
  LD [M]  drivers/interconnect/qcom/qnoc-msm8916.o
  AR      drivers/interconnect/qcom/built-in.a
  CC [M]  drivers/gnss/core.o
  LD [M]  drivers/interconnect/qcom/qnoc-qcs404.o
  AR      drivers/interconnect/built-in.a
  CC [M]  drivers/hwtracing/coresight/coresight-syscfg.o
  CC [M]  drivers/gnss/serial.o
  CC [M]  drivers/bluetooth/btqcomsmd.o
  CC [M]  drivers/gnss/mtk.o
  CC [M]  drivers/hwtracing/coresight/coresight-config.o
  CC [M]  drivers/counter/counter-core.o
  CC [M]  drivers/bluetooth/btbcm.o
  CC [M]  drivers/counter/counter-sysfs.o
  LD [M]  drivers/gnss/gnss.o
  LD [M]  drivers/gnss/gnss-serial.o
  LD [M]  drivers/gnss/gnss-mtk.o
  CC [M]  drivers/hwtracing/coresight/coresight-cfg-preload.o
  CC [M]  drivers/bluetooth/btrtl.o
  CC [M]  drivers/counter/counter-chrdev.o
  CC [M]  drivers/hwtracing/coresight/coresight-cfg-afdo.o
  AR      drivers/built-in.a
  CC [M]  drivers/counter/rz-mtu3-cnt.o
  CC [M]  drivers/bluetooth/btqca.o
  CC [M]  drivers/hwtracing/coresight/coresight-cfg-pstop.o
  CC [M]  drivers/bluetooth/btmtk.o
  CC [M]  drivers/counter/stm32-timer-cnt.o
  CC [M]  drivers/hwtracing/coresight/coresight-syscfg-configfs.o
  CC [M]  drivers/bluetooth/btnxpuart.o
  CC [M]  drivers/counter/ti-eqep.o
  CC [M]  drivers/hwtracing/coresight/coresight-trace-id.o
  CC [M]  drivers/bluetooth/btrsi.o
  LD [M]  drivers/counter/counter.o
  CC [M]  drivers/hwtracing/coresight/coresight-tmc-core.o
  CC [M]  drivers/hwtracing/coresight/coresight-tmc-etf.o
  CC [M]  drivers/hwtracing/coresight/coresight-tmc-etr.o
  LD [M]  drivers/bluetooth/hci_uart.o
  LD [M]  drivers/bluetooth/btmrvl.o
  CC [M]  drivers/hwtracing/coresight/coresight-tpiu.o
  CC [M]  drivers/hwtracing/coresight/coresight-etb10.o
  CC [M]  drivers/hwtracing/coresight/coresight-funnel.o
  CC [M]  drivers/hwtracing/coresight/coresight-replicator.o
  CC [M]  drivers/hwtracing/coresight/coresight-stm.o
  CC [M]  drivers/hwtracing/coresight/coresight-cpu-debug.o
  CC [M]  drivers/hwtracing/coresight/coresight-catu.o
  CC [M]  drivers/hwtracing/coresight/coresight-cti-core.o
  CC [M]  drivers/hwtracing/coresight/coresight-cti-platform.o
  CC [M]  drivers/hwtracing/coresight/coresight-cti-sysfs.o
  LD [M]  drivers/hwtracing/coresight/coresight.o
  LD [M]  drivers/hwtracing/coresight/coresight-tmc.o
  LD [M]  drivers/hwtracing/coresight/coresight-cti.o
  AR      built-in.a
  AR      built-in-fixup.a
  COPY    vmlinux.a
  LD      vmlinux.o
  MODPOST Module.symvers
  CC      .vmlinux.export.o
  UPD     include/generated/utsversion.h
  CC      init/version-timestamp.o
  KSYMS   .tmp_vmlinux0.kallsyms.S
  AS      .tmp_vmlinux0.kallsyms.o
  LD      .tmp_vmlinux1
aarch64-linux-gnu-ld: Unexpected GOT/PLT entries detected!
aarch64-linux-gnu-ld: Unexpected run-time procedure linkages detected!
aarch64-linux-gnu-ld: drivers/gpu/drm/panel/panel-raydium-rm692h0.o: in function `rm692h0_pending_hz':
armada-kernel-build/linux-7.2.6/drivers/gpu/drm/panel/panel-raydium-rm692h0.c:212:(.text+0x7a8): undefined reference to `msm_dsi_host_get_display_mode'
aarch64-linux-gnu-ld: armada-kernel-build/linux-7.2.6/drivers/gpu/drm/panel/panel-raydium-rm692h0.c:212:(.text+0x18cc): undefined reference to `msm_dsi_host_get_display_mode'
aarch64-linux-gnu-ld: armada-kernel-build/linux-7.2.6/drivers/gpu/drm/panel/panel-raydium-rm692h0.c:212:(.text+0x1cc0): undefined reference to `msm_dsi_host_get_display_mode'
aarch64-linux-gnu-ld: armada-kernel-build/linux-7.2.6/drivers/gpu/drm/panel/panel-raydium-rm692h0.c:212:(.text+0x1d04): undefined reference to `msm_dsi_host_get_display_mode'
make[2]: *** [scripts/Makefile.vmlinux:72: vmlinux.unstripped] Error 1
make[1]: *** [/home/runner/work/_temp/kbuild/linux-7.2.6/Makefile:1381: vmlinux] Error 2
make: *** [Makefile:248: __sub-make] Error 2
```
