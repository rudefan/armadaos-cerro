# cerro 音频：拓扑 + UCM2

Z60 Ultra 的音频通路是 Qualcomm Audioreach（q6apm/apm）那一套：内核机器驱动
（`qcom,sm8650-sndcard`，model `SM8650-CERRO`）会去请求拓扑文件
`SM8650-CERRO-tplg.bin`，ALSA 侧再用同名 UCM2 卡片配置描述 route。

## 文件来源

| 文件 | 来源 | 大小 |
| --- | --- | --- |
| `SM8650-CERRO-tplg.bin` | [param0/Nubia-Z60-Ultra-ArchLinuxARM](https://github.com/param0/Nubia-Z60-Ultra-ArchLinuxARM) 的 `audio/SM8650-CERRO-tplg-sd1-mic.bin` | 14,908 B |
| `ucm2/SM8650-CERRO.conf` | 同上 `audio/ucm2/` | 403 B |
| `ucm2/HiFi.conf` | 同上 | 2,888 B |
| `ucm2/VoiceCall.conf` | 同上 | 2,066 B |
| `cerro-audio-route.sh` | 同上 `audio/`（手动切 route 的辅助脚本，未装进镜像） | 2,442 B |

同一份二进制在 [ycrrongos/SM8650-mainline_linux-cerro](https://github.com/ycrrongos/SM8650-mainline_linux-cerro)
里是从一个固定的 14,908 字节基础拓扑出发、用 `tools/patch-cerro-tplg-*.py` 改
`PRIMARY_MI2S` 的 `SD_LINE_IDX`（1=I2S_SD0，2=I2S_SD1）和 TX capture 参数生成的；
param0 这份就是 `SD1 + AMIC1` 的成品，直接可用，不必再跑脚本。

## 装到哪里

`ci/Containerfile.cerro` 里：

```
/usr/lib/firmware/updates/qcom/sm8650/SM8650-CERRO-tplg.bin    # updates/ 覆盖 base
/usr/share/alsa/ucm2/Qualcomm/sm8650/CERRO/{SM8650-CERRO.conf,HiFi.conf,VoiceCall.conf}
```

`updates/` 是 linux-firmware 的覆盖目录，将来 armadaos 自带上游拓扑时不会冲突。

`SM8650-CERRO.conf` 里 `Include.card-init.File "/lib/card-init.conf"` 与
`Include.ctl-remap.File "/lib/ctl-remap.conf"` 是 UCM2 的全局片段；Fedora 的
alsa-ucm 不一定带这两个文件，而缺一个 Include 会让整张卡解析失败，所以
Containerfile 会在缺失时创建空文件。

## 已知限制

- **通话音频**：`VoiceCall.conf` 是给 `callaudiod` 的，但走通还需要 `audio-ar-voice-c1`
  那套 AGM voice 补丁（PASSTHRU + shmem），目前没上。M2 只验证扬声器与录音。
- **耳机/Line-out**：上游 UCM 里 jack 路径被注释掉了（"JackControl broke ACP HiFi
  profile enumeration"），插拔检测要等 jack 代码验证后再说。
- 音量：`SpkrLeft/Right PCM Playback Volume` 270/280 是 loud/earpiece 的默认值，
  PipeWire 会再叠一层；不是校准值。

## 怎么验证（M2）

```bash
aplay -l                       # 期望看到 card N: SM8650-CERRO
alsaucm -c SM8650-CERRO list   # 期望 HiFi / VoiceCall 两个 use case
speaker-test -D hw:0,0 -c 2 -t sine -l 1
arecord -D hw:0,1 -f S16_LE -r 48000 -c 2 -d 3 /tmp/mic.wav   # AMIC1
```

没有声卡时先看 `dmesg | grep -iE 'snd|apr|q6apm|aw88261'`：
拓扑缺失会报 `q6apm: topology SM8650-CERRO-tplg.bin not found` 之类的错误。
