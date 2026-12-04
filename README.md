# China — making-of / 《China》制作过程开源包

《China》 is a 24-second film by **zahT3**. Each of its 36 shots carries an arc whose crest sits on the same line, at 50.5% of the frame height, and every cut is a hard cut. This repository records how versions V5 to V9.15 were made (27 Nov – 2 Dec 2026): zahT3 directed; Claude Code wrote the code and prompts, ran the measurements and kept the working notes; the title lettering (`china-v4/lettering.py`) was written by Codex for V4.

- The film itself is attached to the [GitHub release](https://github.com/zahT3/china/releases): V9.14, the version posted on Douyin and X. The scripts here build V9.15, which differs only in how evenly two short passages move (7.0–7.4 s and 11.6–12.6 s); the soundtrack is identical.
- No other media is included. Images, video clips and music takes have to be regenerated from the prompts, and the results will differ from the film. See [EXCLUDED.md](EXCLUDED.md).
- To rebuild the film with a coding agent (Claude Code, Codex), open this repository and ask it to follow [AGENTS.md](AGENTS.md): a shot-by-shot source list, the build order with commands, the checkpoints where a person has to look or listen, and a cost estimate.
- [general-workflow.md](general-workflow.md) (English): a general ten-step workflow for making a short film with a coding agent, each step paired with the detour *China* took there and what it cost ([diagram](docs/workflow-general-en.png)). It translates [通用工作流.md](通用工作流.md).
- [工作流.md](工作流.md) lays the making of this film out as a workflow: the steps, who does each one, where a person decides, and how many rounds it took ([diagram](docs/workflow-china.png)). In Chinese.
- The tutorial ([教程.md](教程.md)) and the working notes are in Chinese.
- Borrowed: the cutting style, the words *There’s / more to / discover* and the arc-as-horizon idea come from Anthropic’s [Claude Opus 5.5 launch film](https://x.com/claudeai/status/2102435511222890900); the small figure on the opening ridge follows the [Fable 5.2 launch film](https://x.com/claudeai/status/2119867114450268322). Neither film’s footage or sound is included.
- Licence: code (`.py`, `.sh`) [MIT](LICENSE); everything else in this repository (prompts, task files, the tutorial, the workflow docs and diagrams, AGENTS.md, the working notes) [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the film itself [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The borrowed elements above remain their owners’ and are not covered.
- Not affiliated with Anthropic.

24 秒短片《China》的代码、提示词、工作记录和一份中文教程。作者 zahT3。V5–V9.15 由作者指导 Claude Code 完成；字幕字形 `china-v4/lettering.py` 是 Codex 为 V4 写的。

## 从哪看起

- 成片：[GitHub Releases](https://github.com/zahT3/china/releases) 里的 V9.14，就是发在抖音和 X 上的那版。本仓库的脚本出的是 V9.15，只有字盘（7.0–7.4 秒）、天眼（11.6–12.6 秒）两段每帧移动得更匀，看不出区别；音轨相同。
- [工作流.md](工作流.md)：把这支片子的做法整理成流程：哪几步，每一步谁做、谁拍板，在哪里停下来等人，每天走了几圈。附一张讲解图（[docs/workflow-china.png](docs/workflow-china.png)）和两张流程图。
- [通用工作流.md](通用工作流.md)：从这支片子倒推的通用版，用 coding agent 做短片的十步，每一步写明《China》在这里绕的弯和代价，末尾有可以抄进自己 AGENTS.md 的规矩。讲解图是 [docs/workflow-general.png](docs/workflow-general.png)。
- [general-workflow.md](general-workflow.md)：`通用工作流.md` 的英文版，讲解图是 [docs/workflow-general-en.png](docs/workflow-general-en.png)。
- [教程.md](教程.md)：从立意、量参考片、生成底图、锁弧、Seedance、卡顿修复、代码镜头、Blender 到配乐的做法，加版本记录。
- [AGENTS.md](AGENTS.md)：给 agent 复刻本片用。内容有 36 镜各自的素材来源、出片顺序和命令、要人看的点、费用估算。用 Claude Code 或 Codex 打开本仓库，说"按 AGENTS.md 复刻"。
- [china-v5-claude/](china-v5-claude/)：原工程的代码和提示词，目录结构和原工程一样，代码里的相对路径不用改。
- [china-v4/lettering.py](china-v4/lettering.py)：字幕字形，Codex 写的。渲染器按原来的相对路径 `../china-v4/` 导入它。
- [china-v5-claude/README.md](china-v5-claude/README.md)：原工程的工作记录，只做了脱敏。
- [EXCLUDED.md](EXCLUDED.md)：没收录什么、为什么、要自己补什么。
- [requirements.txt](requirements.txt)、[CITATION.cff](CITATION.cff)、[.gitignore](.gitignore)：Python 依赖和版本；GitHub 上"Cite this repository"显示的署名；不让重新生成的素材进 git。

## 收录了什么

| 类别 | 文件 |
|---|---|
| 剪辑表，按版本另存 | `cut.py`、`cut_v5b.py` … `cut_v915.py`，共 14 个 |
| 渲染器 | `v5b.py`、`v6.py`、`v7.py`、`v8.py`、`v9.py`、`v98.py`；锁弧 `lock.py` |
| 字幕字形（Codex 写） | `china-v4/lettering.py` |
| 生成和修片 | `gen/*.py` 13 个；任务和提示词 `gen/*.json` 10 个 |
| 测量 | `analysis/*.py` 11 个 |
| 配乐 | `audio/score_v11.py`；`audio/v11/*.py` 7 个；提示词 `audio/v11/prompt_*.txt` 23 个 |
| Blender | `blender/dish.py`、`qinghua.py`、`umbrella.py` |
| 工作记录 | `README.md` |
| 讲解图 | `docs/workflow-china.png`、`docs/workflow-general.png`、英文版 `docs/workflow-general-en.png`；源文件 `docs/*.html`，渲染脚本 `docs/render.sh` |

超出原定清单、为了读懂或跑通加进来的：

| 文件 | 为什么加 |
|---|---|
| `render.py` | V5 第一稿的渲染器，和 `cut.py` 配对 |
| `lock.json` | `lock.py` 的输出（74 张底图的弧），渲染器取景要读 |
| `export.sh`、`export6.sh`、`export8.sh` | 把无声片和配乐合成成片，`README.md` 里的出片命令要用 |
| `audio/v10/lyria_request.py` | 生成全部 Lyria 素材的脚本 |
| `audio/v10/evaluate.py` | `audio/v11/takes.py` 要导入它 |
| `plates/prompts.py`、`plates7/prompts.json`、`plates7/gen.sh` | V5、V7 底图（GPT Image）的提示词和调用脚本 |
| `plates/prompts.json`、`plates/gen.sh` | V5 底图（GPT Image）的 29 条提示词和调用脚本，前 16 条由 `plates/prompts.py` 生成 |
| `audio/v10/prompt_*.txt` | V10 那一轮 Lyria 的 6 个提示词 |

`lettering.py` 是 Codex 为 V4 写的，原本在 Codex 的 `china-v4/` 工程里。V5–V9.15 的渲染器都导入它，所以收了进来，放在同样的相对位置 `china-v4/`。文件开头加了三行注释，写明是 Codex 写的，其余和原文件逐字节相同。V1–V4 的其他部分仍未收录，见 [EXCLUDED.md](EXCLUDED.md) 第 3 条。

## 和原工程相比改了什么

- `china-v5-claude/README.md`：两处作者归档机的路径改成"作者的归档机"；指向未收录的 `口味.md` 的链接改成文字；开头加收录说明。
- `china-v5-claude/plates/gen.sh`、`plates7/gen.sh`（原本是同一个脚本）：作者本机图片生成脚本的路径改成环境变量 `CODEX_IMG`。
- 新增仓库文件 `LICENSE`、`requirements.txt`、`CITATION.cff`、`.gitignore`（2026-12-04）。
- 作者自用的工具和机器换成通用说法（2026-12-04）：`gen/ark.py`、`audio/v10/lyria_request.py`、`gen/qianli_wash2.py` 的注释，`README.md` 里的工具名和机器名。明细见 [EXCLUDED.md](EXCLUDED.md) 第 6 条。
- 作者保留、移出本包（2026-12-04）：配乐 AI 听审的脚本和问题，两份工作记录 `差距分析.md`、`音乐分析.md`。`audio/score_v11.py` 一处注释删去了盲比的细节。见 [EXCLUDED.md](EXCLUDED.md) 第 8 条。
- 新增 `china-v4/lettering.py`：取自 Codex 的 V4 工程，只在开头加了注明作者的三行注释。
- 新增 `工作流.md`、`通用工作流.md` 和它的英文版 `general-workflow.md`，以及 `docs/` 下的三张讲解图（2026-12-04）。
- 新增 `AGENTS.md`（2026-12-04）。原工程有几步没存成脚本（三张手工调整的底图、视频首帧的取景），还有第 6 镜要读的 `dl/qianli_hi/locate.json`，都写进了这份说明。
- 其余文件和原工程逐字节相同。

## 许可证

- 代码（`.py`、`.sh`）：[MIT](LICENSE)。
- 其余文件（提示词、任务文件、教程、工作流文档和讲解图、AGENTS.md、工作记录）：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
- 成片《China》（V9.14）放在 GitHub Releases，不在仓库文件里，用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)：署名可以转载、改编，不能商用。
- 署名写成：《China》© 2026 zahT3。V5–V9.15 由 zahT3 指导 Claude Code 制作；字幕字形代码 `lettering.py` 由 Codex 为 V4 编写。
- 开头列出的借来的东西（剪法、There’s / more to / discover 三个词、"弧线就是地平线"的做法）属于原作者，不在这几份许可证里。千里江山图是公版。
