## build-kernel failure (run 6)

```text
204:  ✓ 0529-ASoC-qdsp6-q6apm-fail-the-graph-open-when-the-DSP-rejects-it.patch
448:PASS a managed subdevice that explicitly enables events is rejected
449:PASS a managed subdevice with custom event callbacks is rejected
518:PASS post-release fault rejects an active PM get without a double disable
1556:ERROR: CONFIG_SCHED_CLASS_EXT=y did not survive Kconfig dependencies; actual: not set
1557:ERROR: CONFIG_DEBUG_INFO_BTF=y did not survive Kconfig dependencies; actual: not set
1558:ERROR: a requested CONFIG didn't survive Kconfig deps (see above); check the depends-on chain.
```

### log tail
```text
./.tmp.config.Xq6CSJIDsU:12190:warning: override: reassigning to symbol ATH12K
#
# configuration written to .config
#
WARNING: CONFIG_FUNCTION_ALIGNMENT differs:
Requested value: CONFIG_FUNCTION_ALIGNMENT=4
Actual value:    CONFIG_FUNCTION_ALIGNMENT=8
WARNING: CONFIG_TRANSPARENT_HUGEPAGE_ALWAYS differs:
Requested value: CONFIG_TRANSPARENT_HUGEPAGE_ALWAYS=y
Actual value:    # CONFIG_TRANSPARENT_HUGEPAGE_ALWAYS is not set
WARNING: CONFIG_NETWORK_SECMARK differs:
Requested value: # CONFIG_NETWORK_SECMARK is not set
Actual value:    CONFIG_NETWORK_SECMARK=y
WARNING: CONFIG_NF_REJECT_IPV4 differs:
Requested value: # CONFIG_NF_REJECT_IPV4 is not set
Actual value:    CONFIG_NF_REJECT_IPV4=m
WARNING: CONFIG_NF_REJECT_IPV6 differs:
Requested value: # CONFIG_NF_REJECT_IPV6 is not set
Actual value:    CONFIG_NF_REJECT_IPV6=m
WARNING: CONFIG_INPUT_FF_MEMLESS differs:
Requested value: CONFIG_INPUT_FF_MEMLESS=m
Actual value:    CONFIG_INPUT_FF_MEMLESS=y
WARNING: CONFIG_CEC_CORE differs:
Requested value: CONFIG_CEC_CORE=m
Actual value:    CONFIG_CEC_CORE=y
WARNING: CONFIG_DRM_CLIENT_LIB differs:
Requested value: CONFIG_DRM_CLIENT_LIB=m
Actual value:    CONFIG_DRM_CLIENT_LIB=y
WARNING: CONFIG_DRM_CLIENT_SELECTION differs:
Requested value: CONFIG_DRM_CLIENT_SELECTION=m
Actual value:    CONFIG_DRM_CLIENT_SELECTION=y
WARNING: CONFIG_DRM_GEM_SHMEM_HELPER differs:
Requested value: CONFIG_DRM_GEM_SHMEM_HELPER=m
Actual value:    CONFIG_DRM_GEM_SHMEM_HELPER=y
WARNING: CONFIG_DRM_AUX_HPD_BRIDGE differs:
Requested value: CONFIG_DRM_AUX_HPD_BRIDGE=m
Actual value:    CONFIG_DRM_AUX_HPD_BRIDGE=y
WARNING: CONFIG_USB_U_SERIAL differs:
Requested value: CONFIG_USB_U_SERIAL=m
Actual value:    CONFIG_USB_U_SERIAL=y
WARNING: CONFIG_USB_F_SERIAL differs:
Requested value: CONFIG_USB_F_SERIAL=m
Actual value:    CONFIG_USB_F_SERIAL=y
WARNING: CONFIG_USB_F_OBEX differs:
Requested value: CONFIG_USB_F_OBEX=m
Actual value:    CONFIG_USB_F_OBEX=y
WARNING: CONFIG_USB_F_ECM differs:
Requested value: CONFIG_USB_F_ECM=m
Actual value:    CONFIG_USB_F_ECM=y
WARNING: CONFIG_USB_F_EEM differs:
Requested value: CONFIG_USB_F_EEM=m
Actual value:    CONFIG_USB_F_EEM=y
WARNING: CONFIG_USB_F_SUBSET differs:
Requested value: CONFIG_USB_F_SUBSET=m
Actual value:    CONFIG_USB_F_SUBSET=y
WARNING: CONFIG_USB_F_RNDIS differs:
Requested value: CONFIG_USB_F_RNDIS=m
Actual value:    CONFIG_USB_F_RNDIS=y
WARNING: CONFIG_USB_F_FS differs:
Requested value: CONFIG_USB_F_FS=m
Actual value:    CONFIG_USB_F_FS=y
WARNING: CONFIG_QCOM_INLINE_CRYPTO_ENGINE differs:
Requested value: CONFIG_QCOM_INLINE_CRYPTO_ENGINE=m
Actual value:    CONFIG_QCOM_INLINE_CRYPTO_ENGINE=y
WARNING: CONFIG_CRYPTO_KPP2 differs:
Requested value: CONFIG_CRYPTO_KPP2=m
Actual value:    CONFIG_CRYPTO_KPP2=y
WARNING: CONFIG_CRYPTO_KPP differs:
Requested value: CONFIG_CRYPTO_KPP=m
Actual value:    CONFIG_CRYPTO_KPP=y
WARNING: CONFIG_CRYPTO_DH differs:
Requested value: CONFIG_CRYPTO_DH=m
Actual value:    CONFIG_CRYPTO_DH=y
WARNING: CONFIG_CRYPTO_LIB_DES differs:
Requested value: CONFIG_CRYPTO_LIB_DES=m
Actual value:    CONFIG_CRYPTO_LIB_DES=y
WARNING: CONFIG_CRYPTO_LIB_MD5 differs:
Requested value: CONFIG_CRYPTO_LIB_MD5=m
Actual value:    CONFIG_CRYPTO_LIB_MD5=y
WARNING: CONFIG_ZSTD_COMPRESS differs:
Requested value: CONFIG_ZSTD_COMPRESS=m
Actual value:    CONFIG_ZSTD_COMPRESS=y
WARNING: CONFIG_XZ_DEC_MICROLZMA differs:
Requested value: # CONFIG_XZ_DEC_MICROLZMA is not set
Actual value:    CONFIG_XZ_DEC_MICROLZMA=y
WARNING: CONFIG_REED_SOLOMON differs:
Requested value: CONFIG_REED_SOLOMON=m
Actual value:    CONFIG_REED_SOLOMON=y
WARNING: CONFIG_DYNAMIC_DEBUG_CORE differs:
Requested value: # CONFIG_DYNAMIC_DEBUG_CORE is not set
Actual value:    CONFIG_DYNAMIC_DEBUG_CORE=y
WARNING: Value requested for CONFIG_SCHED_CLASS_EXT not in final .config
Requested value: CONFIG_SCHED_CLASS_EXT=y
Actual value:    
WARNING: Value requested for CONFIG_DEBUG_INFO_BTF not in final .config
Requested value: CONFIG_DEBUG_INFO_BTF=y
Actual value:    
ERROR: CONFIG_SCHED_CLASS_EXT=y did not survive Kconfig dependencies; actual: not set
ERROR: CONFIG_DEBUG_INFO_BTF=y did not survive Kconfig dependencies; actual: not set
ERROR: a requested CONFIG didn't survive Kconfig deps (see above); check the depends-on chain.
```
