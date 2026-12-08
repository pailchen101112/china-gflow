# 《China》— Google Flow 171 积分全栈复刻与全量素材开源版（陈家小厨 · R1）

**简体中文** | [English](README.en.md) | [原版 README (zahT3)](README.upstream.md)

> **致谢与出处声明**：本项目基于 **[zahT3/china](https://github.com/zahT3/china)** 开源工程复刻与扩展，**本复刻版（R1）全程由 陈家小厨 (@pailchen101112) 指导 Google Antigravity（搭载 Gemini 4 Carbon）协同 `ego-browser` + Google Flow 完成**。原工程（V5–V9.15）由 **zahT3** 指导 Claude Code 完成，字幕字形 `china-v4/lettering.py` 由 Codex 编写；剪法、`There’s / more to / discover` 字幕节奏与“36 道弧顶全部锁在画高 50.5% 同一条线上”的视觉规则借自 Anthropic 的 [Claude Opus 5.5 发布片](https://x.com/claudeai/status/2102435511222890900) 与 [Fable 5.2 发布片](https://x.com/claudeai/status/2119867114450268322)。

[![《China》陈家小厨复刻版 36 个镜头中间帧全览](docs/contact-sheet-r1.jpg)](https://github.com/pailchen101112/china-gflow/releases/latest)

**24 秒，36 个镜头，576 帧，全部硬切。每个镜头里都有一道弧，36 道弧的弧顶都落在画高 `50.5%` 的同一条线上。**

- **[下载 1080p 母版成片 (`China-R1-1080p.mp4`, 94 MB)](https://github.com/pailchen101112/china-gflow/releases/latest)** ｜ **[720p 轻量预览版 (`China-R1-720p.mp4`)](https://github.com/pailchen101112/china-gflow/releases/latest)**
- **[下载全量生成素材包（33 张底图 + 14 段原片视频 + Blender 与水墨序列）](https://github.com/pailchen101112/china-gflow/releases/latest)**：原仓库未收录生成素材；**本仓库在 Releases 中将本次复刻生成的全套图像、视频与渲染帧序列完整开源**，无需任何 API Key、无需消耗一分钱积分即可在本地 45 秒直接跑通全片 1080p 渲染合成。

---

## 本项目做了什么？（与火山方舟原版对比）

原工程由 Claude Code + Codex 搭配 **火山方舟（Seedream 5.0 Pro + Seedance 2.5 / 2.0 mini）+ GPT Image + OpenRouter** 完成。本项目则切换为**全栈 Google AI 工作流**：由 **Google Antigravity（Gemini 4 Carbon）** 担任主控 Agent，在不改动原片 36 镜剪辑骨架与物理渲染器精度的前提下，打通 **Google Flow（Nano Banana 2.1 + Gemini Omni 1.2 Flash）+ `ego-browser` 零弹窗静默直连引擎**，并把原工程 `AGENTS.md` 中“没留脚本的一次性手工步骤”全部固化为确定性 Python 脚本：

| 维度 | 原版 ([zahT3/china](https://github.com/zahT3/china) V9.15) | 本复刻版 (`pailchen101112/china-gflow` R1) |
|---|---|---|
| **主控 Coding Agent 与模型** | Claude Code + Codex | **Google Antigravity（Gemini 4 Carbon）** |
| **底图与首帧修图（34 张）** | Seedream 5.0 Pro + GPT Image（约 ¥9.6 + GPT Image 账单） | **Google Flow · Nano Banana 2.1**（wire key `BELUGA`，计入每日配额，**0 视频积分**） |
| **图生视频（14 段）** | Seedance 2.5 (1080p) + 2.0 mini (720p)（单轮约 ¥91） | **Google Flow · Gemini Omni 1.2 Flash** 720p（13×4s + 1×5s，**共 171 Flow 积分**） |
| **视频帧率与防卡顿** | Seedance 为 30fps 抽掉第 5 帧转 24fps，多段出现 2× 跳步卡顿，需 `retime.py` / `fillgaps.py` 修补 | Omni 1.2 Flash 输出**原生均匀 24/1 fps**（`cadence.py` 实测 12/14 段相位比 `0.95–1.05`）；新增 `extract_frames.py` 原生抽帧 + 第 24 镜油纸伞 `evenspeed.py` `12.25 px/frame` 匀速光流重采样 |
| **浏览器自动化体验** | 火山方舟 / OpenRouter REST API Key | 新增 [`gen/ego_flow.py`](china-v5-claude/gen/ego_flow.py)：复用 `ego-browser` 单标签页登录态铸造 Enterprise reCAPTCHA 直连 Flow `batchexecute` RPC，**全程零 Chrome 弹窗**（同时提供 [`gen/gflow_gen.py`](china-v5-claude/gen/gflow_gen.py) 兼容 [`gflow-cli`](https://github.com/ffroliva/gflow-cli)） |
| **手工工序脚本化** | 3 张手工图与 13 张首帧为会话内一次性命令，未留脚本 | 补齐 [`gen/make_manual_plates.py`](china-v5-claude/gen/make_manual_plates.py)（靛蓝居中、玉璧下移补底、天宫空间站自动抠图水平居中）与 [`gen/first_r1.py`](china-v5-claude/gen/first_r1.py) |
| **音画瞬态对齐与中文署名** | 英文 `@zahT3` Times 署名 | [`v98.py`](china-v5-claude/v98.py) 新增 macOS 宋体（`Songti.ttc`）中文水面署名（`陈家小厨`）；利用 `librosa` 测量音轨瞬态，将第 15 镜白子落盘（`+1` 帧）与第 23 镜双槌击鼓（第 `378` 帧 `+2` 帧重击峰值）精确到帧 |
| **生成素材是否开源** | 未收录（见 `EXCLUDED.md`） | **Releases 全量打包开源**（零积分本地一键重渲染） |

<details>
<summary><b>点击展开：陈家小厨 Google Flow 版 vs 原版 zahT3 36 镜全览对比</b></summary>

**1. 陈家小厨复刻版（Nano Banana 2.1 + Omni 1.2 Flash）：**
![陈家小厨复刻版 36 镜](docs/contact-sheet-r1.jpg)

**2. 原作者 zahT3 原版（Seedream 5.0 Pro + GPT Image + Seedance）：**
![zahT3 原版 36 镜](docs/contact-sheet.jpg)

</details>

---

## 快速复现指南（两种路线任选）

### 环境准备（macOS / Python 3.11）

```bash
git clone https://github.com/pailchen101112/china-gflow.git
cd china-gflow
uv venv -p 3.11 .venv
uv pip install -p .venv/bin/python -r requirements.txt
# 需已安装 ffmpeg（如 brew install ffmpeg）；若要重跑三维场景还需 Blender 5.x
```

### 路线 A：零积分、免 API Key，45 秒直接从开源素材包渲染 1080p 成片（推荐体验）

我们已将全套生成底图、14 段 Omni 1.2 Flash 原片视频、Blender 青花盘 25 帧、《千里江山图》青绿洇色 24 帧及配乐音轨脱敏打包在 [GitHub Releases](https://github.com/pailchen101112/china-gflow/releases/latest) 中：

```bash
# 1. 自动从 Releases 下载并解压两份素材包到 china-v5-claude/
chmod +x scripts/unpack_release_assets.sh
./scripts/unpack_release_assets.sh

# 2. 渲染 36 镜 + 片尾署名 50.5% 黄线核验样张（输出 study/v98-sheet.jpg）
cd china-v5-claude
../.venv/bin/python v98.py --cut cut_r1 --sheet 0 55 80 105 130 155 167 179 191 204 216 229 241 254 266 279 303 316 322 328 353 365 376 390 401 413 424 430 435 440 445 451 456 461 466 477 540

# 3. 渲染 1920x1080 24fps 576 帧无声母版并混流音轨 -> out/China-R1.mp4
../.venv/bin/python v98.py --cut cut_r1 --name r1
ffmpeg -v error -y -i out/r1-silent.mp4 -i audio/score-v11-K27.m4a \
  -map 0:v -map 1:a -c:v copy -c:a copy -shortest -movflags +faststart out/China-R1.mp4
```

### 路线 B：用你自己的 Google Flow 账号从零全自动生成（消耗 171 Flow 积分）

1. 在 `ego-browser`（或通过 [`gflow-cli`](https://github.com/ffroliva/gflow-cli) `gflow auth login --browser chrome`）登录你的 Google Flow 账号（`https://flow.google.com`）。
2. 按序执行全流程脚本（均在 `china-v5-claude/` 下运行）：

```bash
cd china-v5-claude
mkdir -p out study gen/first dl/qianli_hi audio/v11/gen

# Step 2: Blender 渲染第 24 镜油纸伞骨架参考帧
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python blender/umbrella.py -- blender/umbrella_frames 0
cp blender/umbrella_frames/000.png gen/first/umbrella_blender_ref.png

# Step 3: 静默生成全部 33 张底图（Nano Banana 2.1，0 视频积分）
./gen/run_plates_ego.sh

# Step 4 & 5: 第一遍抛物线锁弧 + 自动制作 3 张手工对齐图 + 第二遍锁弧
../.venv/bin/python lock.py plates6/s01_wall_moon plates6/s02_chuanghua plates6/s03b_wheel plates6/s04_kiln plates6/s11_rubbing plates6/s12_lacquer plates6/s13_gong plates6/s14_fast plates6/s15_fan plates6/s17_armillary plates6/drum3 plates9/hs3_i plates9/jade4_b plates9/umb_b plates9/ind2_d plates9/go3_d plates9/tr4_d plates9/luo_b plates9/type_d plates9/bam_a plates7/horse plates7/thermal ink cablebridge tiehua robe2 dragon2 dunhuang2 panda2 xiaolongbao celadon2 opera
../.venv/bin/python gen/make_manual_plates.py
../.venv/bin/python lock.py plates9/ind2_d_framed plates9/jade4_b_framed tiangong_centred

# Step 6: 生成 13 张 50.5% 锁定首帧 + 天眼 FAST 精修首帧
../.venv/bin/python gen/first_r1.py
../.venv/bin/python gen/ego_flow.py image gen/stills910.json gen/stills910 fastfix_a

# Step 7: 静默生成 14 段 Omni 1.2 Flash 720p 视频（共 171 积分）
./gen/run_videos_ego.sh

# Step 8 & 9: 制作逐帧镜头 + 千里江山图青绿洇色 + Blender 青花盘渲染
../.venv/bin/python -I gen/indigo912.py 8 0
../.venv/bin/python gen/extract_frames.py v911_type 10 12 v915_type
../.venv/bin/python gen/extract_frames.py v_horse 20 13 v_horse
../.venv/bin/python gen/extract_frames.py v910_fast 16 24 v915_fast
../.venv/bin/python gen/evenspeed.py v9_umbrella_turn 4 11 400 680 340 940 8.17
../.venv/bin/python -c "from PIL import Image; Image.open('plates/qinghua_dish.png').resize((2508,2508),Image.LANCZOS).save('blender/dish_tex.png')"
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python blender/qinghua.py -- blender/dish_tex.png blender/qinghua_frames

# Step 10–12: 渲染 1080p 成片并混流音轨
../.venv/bin/python v98.py --cut cut_r1 --name r1
```

---

## 新增核心文件与原仓教程导航

### 本复刻版新增文件
| 路径 | 说明 |
|---|---|
| [`china-v5-claude/gen/ego_flow.py`](china-v5-claude/gen/ego_flow.py) | 基于 `ego-browser` 的 Google Flow 零弹窗直连后端（支持 `jHPbke` 自动建项目、`ogiZ0b` 文/图生图、`maseQ` 上传、`eb1hJf` Omni 1.2 图生视频、`jwpduf`/`as29s` 轮询下载与 `nzlxg` 查积分） |
| [`china-v5-claude/gen/gflow_gen.py`](china-v5-claude/gen/gflow_gen.py) | 基于开源 [`gflow-cli`](https://github.com/ffroliva/gflow-cli) 的命令行适配后端（与 `gen/ark.py` 同签名） |
| [`china-v5-claude/cut_r1.py`](china-v5-claude/cut_r1.py) | R1 复刻剪辑表：新底图 `50.5%` 锁弧偏移校准、音画瞬态入点对齐与 `陈家小厨` 中文署名 |
| [`china-v5-claude/gen/make_manual_plates.py`](china-v5-claude/gen/make_manual_plates.py) | 自动生成第 5 镜靛蓝居中、第 10 镜玉璧下移补底、第 35 镜天宫空间站抠图水平居中三张手工图 |
| [`china-v5-claude/gen/first_r1.py`](china-v5-claude/gen/first_r1.py) | 自动生成 11 张 `1920×1080` 取景首帧与 2 张 `2048×1152` 原尺寸下移首帧 |
| [`china-v5-claude/gen/extract_frames.py`](china-v5-claude/gen/extract_frames.py) | Omni 1.2 原生 24fps 均匀序列直抽调色脚本（免去 30→24 抽帧插值伪影） |
| [`scripts/unpack_release_assets.sh`](scripts/unpack_release_assets.sh) | 一键下载并解压 Releases 全量开源素材包 |

### 原仓库完整文档（完整保留）
- [AGENTS.md](AGENTS.md)：给 Coding Agent 的逐镜复刻说明书
- [教程.md](教程.md)：量参考片、锁弧算法 `lock.py`、光流修卡顿、10 个纯代码动画镜头、Blender 建模与配乐详解
- [工作流.md](工作流.md) / [通用工作流.md](通用工作流.md)（英文版 [general-workflow.md](general-workflow.md)）：用 Coding Agent 做短片的十步方法论
- [EXCLUDED.md](EXCLUDED.md)：原工程未收录文件清单
- [README.upstream.md](README.upstream.md)：原作者 `zahT3` 的原始中文 README

---

## 借来的东西、署名与许可证

- **借来的东西**：剪法、`There’s / more to / discover` 三个词和“弧线就是地平线”的做法来自 Anthropic 的 [Claude Opus 5.5 发布片](https://x.com/claudeai/status/2102435511222890900)；第 1 镜山脊提灯小人参考了 [Fable 5.2 发布片](https://x.com/claudeai/status/2119867114450268322)。两支参考片的画面和声音均未使用，本项目与 Anthropic 无关。第 6 镜北宋王希孟《千里江山图》来自 Wikimedia Commons 公版馆藏扫描。
- **署名**：
  - 原作《China》© 2026 **zahT3**（[github.com/zahT3/china](https://github.com/zahT3/china)，字幕字形 `china-v4/lettering.py` 由 Codex 为 V4 编写）；
  - Google Flow / `ego-browser` 复刻引擎与 R1 成片（片尾署名 `陈家小厨`）© 2026 **陈家小厨 (@pailchen101112)**，指导 **Google Antigravity（Gemini 4 Carbon）** 完成。
- **许可证**（严格继承上游协议）：
  - **代码（`.py`、`.sh`）**：[MIT](LICENSE)。
  - **提示词、文档与工作流图**：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
  - **成片、缩略图（`docs/contact-sheet*.jpg`）及 Releases 开源音视频素材包**：[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)（署名后可转载、改编，**严禁商业用途**）。
