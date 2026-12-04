# 没有 Linux 机器怎么编内核

三条路，按推荐顺序。你现在的环境：Windows 11 + PowerShell 5.1，无 git / 无 docker / WSL 未安装，
有一台 2 核 1 GB 的 VPS（**不能**编内核，会 OOM）、Python 3.12、OpenSSH 客户端。

| 路线 | 需要什么 | 首次到出包 | 适合 |
| --- | --- | --- | --- |
| **A. GitHub Actions**（推荐） | 一个 GitHub 账号 | 约 60–90 分钟（含装依赖和编内核） | 现在就走；以后改代码重跑一分钟点一次 |
| B. 装 WSL2 | 重启一次，C 盘留 ~8 GB | 约 2 小时（装系统 + 装依赖 + 编） | 想在本机反复折腾 |
| C. 借一台 x86_64 Linux | SSH 或 U 盘启动 | 取决于机器 | 有现成的就最快 |

VPS 那台（43.167.92.143）**不要**用来编译：2 核 1 GB 内存，`make Image` 链接阶段必 OOM，
加 swap 也只是把 40 分钟变成 3 小时。它适合当下载/传输中转。

---

## A. GitHub Actions（不用装任何东西）

仓库里已经放好 `.github/workflows/build-kernel.yml`。它会：
在 `ubuntu-24.04`（x86_64）上装 `gcc-aarch64-linux-gnu` 交叉工具链 → clone armadaos-freedom
→ 跑 `apply-delta.sh` 打上本仓库的 9 段补丁和设备配置 → 跑上游的 `packages/kernel/scripts/build-kernel.sh`
（它自己会下 linux-7.2.6、按 `patches/series` 逐条打补丁）→ 把 `out/` 和 `build.log` 作为 artifact 传上来。

### 1. 建仓库

打开 <https://github.com/new>：

- Repository name：`armadaos-cerro`（随意）
- 选 **Private** 或 Public 都行。Private 免费额度每月 2000 分钟，编一次内核约 40–60 分钟，够用几十次。
- **不要**勾 "Add a README file"（否则第一次上传会和它打架）。

### 2. 上传文件

在新仓库页面点 **Add file → Upload files**，把 `E:\dsh\z60ultra` 里的这些东西拖进去：

```
.github/workflows/build-kernel.yml
apply-delta.sh
nubia-cerro.conf
sm8650-nubia-cerro.dts
0001-device-env-add-nubia-cerro.patch
patches/            (9 个 .patch + series)
```

> 拖文件夹时浏览器会保留目录结构，包括 `.github`。如果它把 `.github` 过滤掉了
> （有些系统会隐藏点开头的目录），改用：**Add file → Create new file**，
> 文件名直接敲 `.github/workflows/build-kernel.yml`，然后把本地这个文件的内容粘进去。

Commit 直接点绿色按钮即可。

### 3. 跑

仓库顶部 **Actions** → 左侧 `build-kernel` → 右侧 **Run workflow**：

- `mode`：先选 **checks**（只校验补丁能否干净应用，2–3 分钟出结果），绿了再选 **full**。
- `keep_work`：不用勾。

第一次跑如果顶部出现 "Workflows aren't being run on this repository"，
点 **I understand my workflows, go ahead and enable them**。

### 4. 取产物

跑完在本次 run 页面底部 **Artifacts → armada-kernel-cerro** 下载 zip。里面：

```
out/armada-kernel-7.2.6.tar.zst        ← 内核包（vmlinuz + dtb/qcom/ + 模块 + 固件清单）
out/armada-kernel-7.2.6.tar.zst.sha256
build.log                              ← 编译日志
```

解包后 `lib/modules/7.2.6/vmlinuz` 和 `lib/modules/7.2.6/dtb/qcom/sm8650-nubia-cerro.dtb`
就是启动链要的两块东西（见 `boot-chain.md` 第 2 节）。**initramfs 不在这里**——
它由 armadaos 镜像构建时用 dracut 生成，属于后面做镜像那一步。

### 5. 失败了怎么办

`checks` 或 `full` 红了，下载 artifact 里的 `build.log`，把最后 40 行发我。日志里失败那一行长这样：

```
ERROR: patch 0800-drm-panel-raydium-rm692h0.patch hunk 2 failed at ...
```

那就是上游动了我改的那个位置，我按新源码重做这一段，你重新上传那一个 `.patch` 文件再点一次 Run 就行。
**不需要**你会 git。

---

## B. 装 WSL2（想在本机反复编译）

管理员 PowerShell：

```powershell
wsl --install -d Ubuntu-24.04     # 装完要重启一次
```

重启后进 Ubuntu，一次性装依赖：

```bash
sudo apt update && sudo apt install -y build-essential gcc-aarch64-linux-gnu \
  bc bison flex libssl-dev libelf-dev python3 patch xz-utils cpio rsync zstd git
cd /mnt/e/dsh/z60ultra
./bringup.sh --dir ~/src/armadaos-freedom      # clone + 打 delta
KERNEL_HOST_CHECKS_ONLY=1 bash ~/src/armadaos-freedom/packages/kernel/scripts/build-kernel.sh
```

`KERNEL_HOST_CHECKS_ONLY=1` 只校验补丁、不编译（几分钟）；去掉它就是完整编（首编 40–60 分钟，
之后 `FAST=1` 复用工作目录会快很多）。磁盘占用：源码 + 构建产物约 20 GB，所以
要么给 WSL 留够，要么把 `WORK_DIR` 指到 E 盘。

## C. 借 Linux 机器

任意 x86_64 Ubuntu/Fedora 都行，装上面那一串依赖，`git clone` 后跑同两条命令。
arm64 机器（比如另一台手机、树莓派 5）不需要交叉工具链，装 `build-essential` 即可原生编。

---

## 产物怎么用到手机上

1. `armada-kernel-7.2.6.tar.zst` 解开，取 `lib/modules/7.2.6/vmlinuz` 和 `dtb/qcom/sm8650-nubia-cerro.dtb`。
2. 按 `boot-chain.md` 第 2 节放进 ESP 的 `/armada/`，`loader/entries/cerro.conf` 里指过去。
3. 首次能进 initramfs、点亮屏幕之后，再走 `bootc install to-disk` 装完整系统（同一份文档第 4 节）。

## 说明：为什么不直接给你一个编好的 Image

内核对 DTB 和固件的匹配必须和 armadaos 的 `patches/series`（上游 390 多条补丁）在同一次构建里确定；
在我这边的 Windows 上产出的二进制既没法校验补丁是否干净应用，也没法跑 `depmod`。
CI 跑的就是"你机器上会跑的那一套"，日志可复现，出问题能定位到具体 hunk。
