# 没有收录的东西

本包只收代码、提示词和文字。下面按原因列出没收的部分。路径相对仓库里的 `films/china/`，"原工程"指 `films/china/work/china-v5-claude/`。整理日期 2026-12-03。

## 1. 参考片和带参考片画面的东西

原因：Anthropic 的 Claude Opus 5.5 和 Fable 5.2 发布片是第三方有版权的作品。本包对它们只保留测量数字和文字描述。

| 没收的 | 是什么 |
|---|---|
| `work/china-reference/` 整个目录（24 MB） | 两支原片 `opus.mp4`、`fable.mp4`，封面 `opus.jpg`、`fable.jpg`，逐镜对照 `analysis/`（含镜头表 `shots.json`），Codex 时期的创意稿 `China-创意草案.md` |
| 原工程 `analysis/cuts-opus-1…4.jpg`、`cuts-fable-1.jpg`、`lines-opus.jpg`、`lines-fable.jpg`、`arcs-opus.jpg`、`差距-剪点对照.jpg` | 用参考片的帧拼的对照图 |
| 原工程 `study/` 整个目录（426 MB，319 个文件） | 抽帧和对照图，其中 `opus-*.jpg`、`fable-*.jpg`、`film-opus-*.jpg`、`film-fable-1.jpg`、`ref-*-mid.jpg`、`review-*.jpg` 含参考片画面，其余是本片的抽帧 |
| 原工程 `out/China-4way-*.mp4` | 参考片和本片上下四行对照 |
| 原工程 `out/China-V94-ref-opus.mp4`、`China-V94-ref-fable.mp4`，`audio/v10/temp-opus.wav`、`temp-fable.wav` 及生成它们的 `audio/v10/temp_refs.py`、`temp_seam*.py` | 把参考片原配乐垫在本片画面下的内部试听 |
| 原工程 `audio/v10-analysis/ref/` | 参考片音轨的频谱图和分析 |
| 原工程 `analysis/measures.json`、`cuts.json`、`lines.json`、`motion.json`、`motion-v97.json` | 逐帧测量结果，含参考片每一帧的数据。只是中间结果，教程里引用的数字都在作者保留的工作记录里（第 8 条） |

要复现第 2 步的测量，需要自己找到两支原片：[Opus 5.5](https://x.com/claudeai/status/2102435511222890900)、[Fable 5.2](https://x.com/claudeai/status/2119867114450268322)。

## 2. `refs/`

原因：`refs/` 是下载来读的参考仓库（69 MB），不属于这支片子。其中 `refs/op7418_guizang-product-video-skill` 是 AGPL-3.0，按项目规则不能把它的代码并进片子工程。整理时检查过，本包没有任何文件引用 `refs/`（`grep -r 'refs/'` 无结果）。

## 3. Codex 做的版本

原因：V1–V4 是作者和 Codex 做的，不属于本包记录的 Claude 版本（V5–V9.15）。字幕字形 `lettering.py` 例外，见本节末尾。

| 没收的 | 是什么 |
|---|---|
| `work/china-film/`、`work/china-v2/`、`work/china-v3/`、`work/china-v4/`（`lettering.py` 除外） | V1–V4 的工程 |
| `outputs/` | V4 成片、配乐和审片对照页 |
| `HANDOFF-China-Claude.md` | Codex 写的第四版交接说明（含作者本机的绝对路径） |
| 原工程 `gen/v4batik/`、`gen/v4jade/` | 从 V4 成片里取出的帧 |

本包的代码仍依赖其中几样，缺了它们对应的脚本跑不起来：

| 依赖 | 谁用 | 缺了会怎样 |
|---|---|---|
| `work/china-v2/guqin.wav`（古琴） | `audio/score_v11.py` 模块一加载就读 | 所有配乐方案都跑不起来；score23 用了它第 25.66 秒的低音 |
| `work/china-v3/drums.wav`（堂鼓） | `audio/score_v11.py` 的 K 方案 | score23 的 30 记堂鼓都来自它第 27.862 秒那一记 |
| `work/china-v4/picture-timeline.json` | `analysis/measure.py` | 只影响和 V4 的对比测量 |
| `work/china-v4/vision.mp4`、`outputs/China-V4.mp4`、`outputs/China-V4-BGM.wav` | `export.sh`、`export6.sh` | 只影响 V5b、V6 时期和 V4 的对照片 |
| 原工程 `audio/score_v6.py` 和 `audio/score-v6.wav` | `export8.sh` 默认配的音轨 | 代码是 Claude 写的，但素材是 V4 的管弦、V3 的鼓和 V2 的古琴，所以一起留在外面 |

收录的例外：`work/china-v4/lettering.py`（V4 的字幕字形，Codex 写）。`v5b.py`、`v6.py`、`v98.py`、`render.py` 都导入它，缺了它 V5–V9.15 都出不了片。作者 2026-12-03 决定收录，放在 `china-v4/lettering.py`，开头加了三行注释写明是 Codex 写的。

## 4. 媒体文件

原因：体积大（原工程共 6.9 GB，其中 `out/` 4.2 GB），而且多数是模型生成的，可以用本包的提示词重新生成。重新生成的结果不会和原片一样。仓库里取自成片的画面只有 `docs/contact-sheet.jpg`（36 镜各取中间一帧）；成片本身在 [Releases](https://github.com/zahT3/china/releases/latest)；README 顶部播放的是它的 720p 压缩版，存成 GitHub 附件，也不在仓库里。

| 没收的 | 大小 | 要自己做什么 |
|---|---:|---|
| `plates/`、`plates6/`、`plates7/`、`plates9/` 底图 | 575 MB | 用 `plates/prompts.json`、`plates7/prompts.json`（GPT Image）和 `gen/stills*.json`（Seedream）重新生成，再跑 `lock.py` |
| `gen/first/` 首帧 | 70 MB | 跑 `gen/firstframes.py`、`gen/first98.py`；V9.10 的天眼首帧 `gen/stills910/fastfix_a.png` 是 Seedream 改出来的 |
| `gen/video/` Seedance 片段和每段的记录（模型、种子、用量） | 108 MB | 用 `gen/videos*.json` 重新生成，再用 `analysis/cadence.py` 量卡顿 |
| `gen/retimed/`、`gen/qianli_wash/`、`gen/qianli_wash2/`、`gen/jade9/`、`gen/stills910/`、`gen/stills911/` | 559 MB | 脚本输出或生成图，按 `README.md` 里的命令重跑 |
| `dl/` 千里江山图扫描 | 190 MB | 公版。从 Wikimedia Commons 下载 `王希孟千里江山图卷.png`（153,767×6,110），裁出第 19,230–32,700 列。同目录的 `locate.json`（144 字节，山顶在裁片里的位置）原文写在 `AGENTS.md` |
| `blender/*.blend`、`*.blend1`、`dish_tex.png`、`backdrop.png`、`qinghua_frames/`、`umbrella_test/` | 161 MB | `.blend` 由脚本生成；`dish_tex.png` 用 `plates/prompts.json` 的 `qinghua_dish` 生成后放大一倍；帧序列重新渲染 |
| `audio/v11/gen/` 36 段 Lyria 素材 | 24 MB | 用 `audio/v11/prompt_*.txt` 和 `audio/v10/lyria_request.py` 重新生成。`score_v11.py` 里切点的秒数是按原素材写的，换了素材要用 `strokes.py`、`notes.py`、`pick.py` 重新找 |
| `audio/v10/gen/` 10 段 Lyria Pro 素材、`audio/*.wav`（46 条配乐渲染）、`audio/*-cues.json`、`audio/v10-analysis/`、`audio/v11/buses/`、`arc/` | 506 MB | 配乐渲染和分析的输出，重跑脚本即可 |
| `out/` 全部成片、对照片、无声母版 | 4.2 GB | 渲染器输出。发布版 `China-V914-score23.mp4`（118.8 MB）另放 GitHub Releases |
| `review/` 挑选页 | 23 MB | 片段和海报是成片切出来的；`ratings.json` 是作者的打分；页面代码不在这次的收录清单里 |
| 原工程 `analysis/*.jpg`、`*.png` 里不含参考片的部分（如 `lines-v9.jpg`、`music-sheet-v5b.png`） | 9 MB | 本片抽帧拼的检查图，重跑对应脚本即可 |
| `timeline*.json`（25 个） | 0.4 MB | 渲染器每次出片时写的镜头表，重新渲染即生成 |

## 5. 日志和账本

原因：含作者本机的绝对路径、会话 ID、本机配置路径和每次调用的 ID。

| 没收的 | 处理 |
|---|---|
| 原工程 `plates/*.log`、`plates7/*.log`（Codex CLI 调 GPT Image 的完整日志） | 不收。提示词在 `plates/prompts.json`、`plates7/prompts.json` 里，已收录 |
| `gen/video.log`、`gen/video/*.json`、`gen/stills*/` 里的 `*.json` | 不收 |
| `audio/v10/ledger.jsonl` 等花费账本 | 总数已写进教程 |

## 6. 密钥和个人信息

- 整理时用密钥扫描工具扫了整个目录（找 `.env` 里的明文 key，以及每个 key 名出现在哪些文件），并用正则搜了常见 key 格式（`sk-`、`AKLT`、`AIza`、`ghp_`、`Bearer …`、长十六进制和 base64 串）和 `api_key = "…"` 一类的赋值，结果见本文件末尾。代码只从环境变量读 key（`ARK_API_KEY`、`OPENROUTER_API_KEY`）。
- 改掉的本机路径：`china-v5-claude/README.md` 两处作者归档机的路径改成"作者的归档机"；`plates/gen.sh`、`plates7/gen.sh` 里作者本机的图片生成脚本路径改成环境变量 `CODEX_IMG`。其余文件没有 `/Users/…`、`~/…` 一类的路径。`china-v4/lettering.py` 里的 `/System/Library/Fonts/Times.ttc` 是 macOS 自带字体的路径，不含个人信息，保留；字体文件本身不收。
- 换成通用说法的自用工具和机器（2026-12-04）：
  - 密钥管理工具的名字和命令：`gen/ark.py`、`audio/v10/lyria_request.py` 的注释，`README.md` 一处。现在只写读哪个环境变量。
  - 机器名：`README.md`、`gen/qianli_wash2.py` 各一处，改成"另一台机器"。
- 作者的邮箱和真实姓名：用作者 git 全局配置里的姓名、邮箱和账号邮箱搜过，本包里没有。保留公开署名 zahT3。

## 7. 其他没收的工程文件

原因：不在这次的收录清单里，也不影响读懂做法。需要的话可以再加。

- 原工程的备份脚本：把工程同步到作者的另一台机器。
- 原工程 `口味.md`、`立意方向.md`：作者的口味记录和尚未选定的立意方向。
- 原工程 `audio/score_v10.py`、`audio/v10/` 里除 `lyria_request.py`、`evaluate.py` 以外的脚本、`audio/v10-analysis/*.py`：配乐的早期方案和分析。
- 原工程 `review/build.py`、`server.py`、`index.html`：挑选页代码。

## 8. 作者保留的部分

原因：作者保留，不公开（2026-12-04）。

| 没收的 | 是什么 |
|---|---|
| 原工程 `audio/eval/`、`audio/v11/listen.py`、`audio/v11/ear/`（29 个文件） | 配乐的 AI 听审：让几家模型盲听打分的脚本和问的问题 |
| 原工程 `差距分析.md`、`音乐分析.md` | 两份工作记录：每一轮的意见原话、测量、花费和判断过程 |

教程里讲听审的地方只留一句；原来引用这两份记录的地方，出处写成"工作记录"。原工程 `README.md` 和代码注释里提到它们的地方没改，只有 `audio/score_v11.py` 一处注释删去了盲比的细节。

## 检查结果（2026-12-04）

- 密钥扫描：`.env` 里的明文 key 为 none。包里只出现 key 的名字，没有值：`ARK_API_KEY`、`OPENROUTER_API_KEY`。
- 正则搜 key 格式和 `api_key = "…"` 类赋值：0 处。
- 搜 `/Users/`、`~/`、`$HOME`、本机用户名、作者邮箱、git 全局姓名和邮箱、UUID（会话 ID）、自用工具和机器的名字：0 处（本文件里描述检查方法的两行除外）。
- 和原工程逐字节比对：101 个文件相同；改了 7 个（`README.md`、`plates/gen.sh`、`plates7/gen.sh`、`gen/ark.py`、`gen/qianli_wash2.py`、`audio/v10/lyria_request.py`、`audio/score_v11.py`）。`china-v4/lettering.py` 和 Codex 的原文件相比，只在开头多了 3 行注释。
- 61 个 Python 文件语法解析通过，5 个 shell 脚本 `zsh -n` 通过。
- 按渲染器原来的写法，从本包导入 `v5b.py`、`v6.py`、`render.py`、`v98.py` 都成功，取到的是本包的 `china-v4/lettering.py`。它在一张合成底图上排出了 There’s、more to、discover、China 四组字。`lock.py` 在一张合成底图上拟合出的 c、t、s 和真值相差不到 0.001，算出的取景把弧顶放在 545.4 像素，正是 1080 的 50.5%。
- 文档里的相对链接都指向存在的文件。
- `.gitignore`：在原工程 2,114 个文件的空文件镜像上测试，本包的文件没有一个被忽略，生成的媒体和记录有 1,961 个被忽略；剩下没被忽略的，都是第 7 条里没收录的脚本和文档。加了 `AGENTS.md` 后重测：本包 148 个文件（不算 `.gitignore` 本身）都不被忽略；复刻时生成的底图、片段、`timeline-*.json`、`ledger.jsonl` 和 `dl/` 会被忽略，新写的剪辑表 `cut_r1.py` 不会。移出作者保留的部分、加了 `LICENSE` 和 `工作流.md` 后再测（2026-12-04）：本包 120 个文件都不被忽略。加了 `通用工作流.md` 和 `docs/` 下的讲解图后再测（2026-12-04）：本包 125 个文件都不被忽略，`docs/` 下的两张 PNG 也能提交。
- `AGENTS.md` 的逐镜清单：在原工程的临时副本上按 V9.15 剪辑表每镜渲染一帧，记下渲染器打开的文件，共 35 处素材：9 段视频、7 个逐帧目录、19 张底图。清单和它一致。

## 附：收录了什么，和原工程比改了什么

### 收录了什么

下面两张表里的路径都在 `china-v5-claude/` 下，另外写明的除外。

| 类别 | 文件 |
|---|---|
| 剪辑表，按版本另存 | `cut.py`、`cut_v5b.py` … `cut_v915.py`，共 14 个 |
| 渲染器 | `v5b.py`、`v6.py`、`v7.py`、`v8.py`、`v9.py`、`v98.py`；锁弧 `lock.py` |
| 字幕字形（Codex 写） | 仓库根目录下的 `china-v4/lettering.py` |
| 生成和修片 | `gen/*.py` 13 个；任务和提示词 `gen/*.json` 10 个 |
| 测量 | `analysis/*.py` 11 个 |
| 配乐 | `audio/score_v11.py`；`audio/v11/*.py` 7 个；提示词 `audio/v11/prompt_*.txt` 23 个 |
| Blender | `blender/dish.py`、`qinghua.py`、`umbrella.py` |
| 工作记录 | `README.md` |
| 讲解图 | 仓库根目录下的 `docs/workflow-china.png`、`docs/workflow-general.png`、英文版 `docs/workflow-general-en.png`；源文件 `docs/*.html`，渲染脚本 `docs/render.sh` |

为了读懂或跑通，另外收进来的文件：

| 文件 | 为什么加 |
|---|---|
| `render.py` | V5 第一稿的渲染器，和 `cut.py` 配对 |
| `lock.json` | `lock.py` 的输出（74 张底图的弧），渲染器取景要读 |
| `export.sh`、`export6.sh`、`export8.sh` | 把无声片和配乐合成成片，工作记录里的出片命令要用 |
| `audio/v10/lyria_request.py` | 生成全部 Lyria 素材的脚本 |
| `audio/v10/evaluate.py` | `audio/v11/takes.py` 要导入它 |
| `plates/prompts.py`、`plates7/prompts.json`、`plates7/gen.sh` | V5、V7 底图（GPT Image）的提示词和调用脚本 |
| `plates/prompts.json`、`plates/gen.sh` | V5 底图（GPT Image）的 29 条提示词和调用脚本，前 16 条由 `plates/prompts.py` 生成 |
| `audio/v10/prompt_*.txt` | V10 那一轮 Lyria 的 6 个提示词 |

### 和原工程相比改了什么

- `china-v5-claude/README.md`：两处作者归档机的路径改成"作者的归档机"；指向未收录的 `口味.md` 的链接改成文字；开头加收录说明。
- `china-v5-claude/plates/gen.sh`、`plates7/gen.sh`（原本是同一个脚本）：作者本机图片生成脚本的路径改成环境变量 `CODEX_IMG`。
- 新增仓库文件 `LICENSE`、`requirements.txt`、`CITATION.cff`、`.gitignore`（2026-12-04）。
- 作者自用的工具和机器换成通用说法（2026-12-04）：`gen/ark.py`、`audio/v10/lyria_request.py`、`gen/qianli_wash2.py` 的注释，工作记录 `china-v5-claude/README.md` 里的工具名和机器名。明细见 [EXCLUDED.md](EXCLUDED.md) 第 6 条。
- 作者保留、移出本包（2026-12-04）：配乐 AI 听审的脚本和问题，两份工作记录 `差距分析.md`、`音乐分析.md`。`audio/score_v11.py` 一处注释删去了盲比的细节。见 [EXCLUDED.md](EXCLUDED.md) 第 8 条。
- 新增 `china-v4/lettering.py`：取自 Codex 的 V4 工程，只在开头加了注明作者的三行注释。
- 新增 `工作流.md`、`通用工作流.md` 和它的英文版 `general-workflow.md`，以及 `docs/` 下的三张讲解图（2026-12-04）。
- 新增 `AGENTS.md`（2026-12-04）。原工程有几步没存成脚本（三张手工调整的底图、视频首帧的取景），还有第 6 镜要读的 `dl/qianli_hi/locate.json`，都写进了这份说明。
- 2026-12-04 发布后：README 分成中文 `README.md` 和英文 `README.en.md`，原来 README 里的收录清单和这份改动清单移到这里；加了成片缩略图 `docs/contact-sheet.jpg`（36 镜各取中间一帧，取自 V9.14）。
- 2026-12-04 晚：README 顶部加了成片的播放器，放的是 720p 压缩版（9.4 MB，音轨和发布版相同），文件存成 GitHub 附件，不在仓库里。
- 其余文件和原工程逐字节相同。
