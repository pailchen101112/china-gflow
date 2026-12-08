# "China" — Full-Stack Google Flow Replication (171 Credits) & Open Asset Edition (R1)

[简体中文](README.md) | **English** | [Upstream README (zahT3)](README.upstream.en.md)

> **Attribution**: This repository is a full replication and extension of **[zahT3/china](https://github.com/zahT3/china)**, **built end-to-end by 陈家小厨 (@pailchen101112) directing Google Antigravity (powered by Gemini 4 Carbon) with `ego-browser` + Google Flow**. Upstream `V9.15` was created by **zahT3** directing Claude Code (with V4 title lettering `china-v4/lettering.py` by Codex). The match-cut grammar, the words `There’s / more to / discover`, and the shared `50.5%` horizon-arc rule are borrowed from Anthropic's [Claude Opus 5.5 launch film](https://x.com/claudeai/status/2102435511222890900) and [Fable 5.2 launch film](https://x.com/claudeai/status/2119867114450268322) (no footage or audio from either reference film is used; unaffiliated with Anthropic).

[![36 shots of China (R1 Google Flow Edition), middle frame of every shot](docs/contact-sheet-r1.jpg)](https://github.com/pailchen101112/china-gflow/releases/latest)

**24 seconds, 36 shots, 576 frames, all hard cuts. Every shot holds an arc, and all 36 arc crests land on the exact same line at `50.5%` of frame height.**

- **[Download 1080p Master (`China-R1-1080p.mp4`, 94 MB)](https://github.com/pailchen101112/china-gflow/releases/latest)** ｜ **[720p Preview (`China-R1-720p.mp4`)](https://github.com/pailchen101112/china-gflow/releases/latest)**
- **[Download Full Open Asset Bundles (all 33 base plates + 14 video clips + Blender & wash sequences)](https://github.com/pailchen101112/china-gflow/releases/latest)**: Unlike the upstream repo (which excludes generated media), **our Releases publish every generated plate, video clip, and rendered sequence** so anyone can render the complete 1080p film locally in 45 seconds with **zero API keys and zero credits**.

---

## What's New in This Edition?

The original project paired Claude Code + Codex with **Volcano Engine Ark (Seedream 5.0 Pro + Seedance 2.5 / 2.0 mini) + GPT Image + OpenRouter**. This edition switches to an **end-to-end Google AI workflow**: **Google Antigravity (Gemini 4 Carbon)** drives **Google Flow (Nano Banana 2.1 + Gemini Omni 1.2 Flash)** silently through one signed-in browser tab via `ego-browser` (plus a [`gflow-cli`](https://github.com/ffroliva/gflow-cli) adapter), and turns every unscripted manual step in `AGENTS.md` into deterministic Python scripts:

| Aspect | Upstream ([zahT3/china](https://github.com/zahT3/china)) | This Edition (`pailchen101112/china-gflow` R1) |
|---|---|---|
| **Coding Agent & Model** | Claude Code + Codex | **Google Antigravity (Gemini 4 Carbon)** |
| **Stills (34 images)** | Seedream 5.0 Pro + GPT Image | **Google Flow · Nano Banana 2.1** (`BELUGA`, daily image quota, **0 video credits**) |
| **Image-to-Video (14 clips)** | Seedance 2.5 (1080p) + 2.0 mini (720p) (~¥91/pass) | **Google Flow · Gemini Omni 1.2 Flash** 720p (13×4s + 1×5s = **171 Flow credits**) |
| **Frame Cadence** | Seedance drops every 5th frame from 30fps, requiring `retime.py` / `fillgaps.py` | Omni 1.2 Flash outputs **native even 24/1 fps** (12/14 clips measure `0.95–1.05` phase ratio in `cadence.py`); added `extract_frames.py` + `12.25 px/frame` optical-flow `evenspeed.py` for the turning umbrella |
| **Zero-Popup Automation** | REST API keys (`ARK_API_KEY`, `CODEX_IMG`) | [`gen/ego_flow.py`](china-v5-claude/gen/ego_flow.py) reuses a single `ego-browser` tab to mint Enterprise reCAPTCHA tokens and call Flow's `batchexecute` RPCs directly (**zero popup windows**), alongside [`gen/gflow_gen.py`](china-v5-claude/gen/gflow_gen.py) for `gflow-cli` |
| **Deterministic Scripts** | 3 manual plates & 13 first-frames done ad-hoc | Added [`gen/make_manual_plates.py`](china-v5-claude/gen/make_manual_plates.py), [`gen/first_r1.py`](china-v5-claude/gen/first_r1.py), [`cut_r1.py`](china-v5-claude/cut_r1.py), and CJK serif watermark support (`陈家小厨`) in [`v98.py`](china-v5-claude/v98.py) |
| **Generated Media** | Excluded (`EXCLUDED.md`) | **Published in GitHub Releases** (`CC BY-NC 4.0`) for zero-credit local rendering |

---

## Quick Start

### Option A: Render the 1080p Film in 45s with Zero Credits (Using Release Asset Bundles)

```bash
git clone https://github.com/pailchen101112/china-gflow.git
cd china-gflow
uv venv -p 3.11 .venv && uv pip install -p .venv/bin/python -r requirements.txt

./scripts/unpack_release_assets.sh
cd china-v5-claude
../.venv/bin/python v98.py --cut cut_r1 --name r1
ffmpeg -v error -y -i out/r1-silent.mp4 -i audio/score-v11-K27.m4a \
  -map 0:v -map 1:a -c:v copy -c:a copy -shortest -movflags +faststart out/China-R1.mp4
```

### Option B: Regenerate Everything from Scratch on Google Flow (171 Flow Credits)

See the step-by-step commands in [README.md](README.md) and the agent instructions in [AGENTS.md](AGENTS.md).

---

## Credits & Licences

- **Original Work**: *"China"* © 2026 **zahT3** ([github.com/zahT3/china](https://github.com/zahT3/china)); V4 title lettering by Codex.
- **Google Flow / `ego-browser` Replication & R1 Cut (`陈家小厨`)**: © 2026 **陈家小厨 (@pailchen101112)**, directing **Google Antigravity (Gemini 4 Carbon)**.
- **Licences**:
  - **Code (`.py`, `.sh`)**: [MIT](LICENSE).
  - **Prompts, documentation & workflow figures**: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
  - **Finished film, contact sheets & Release media bundles**: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (attribution required, non-commercial use only).
