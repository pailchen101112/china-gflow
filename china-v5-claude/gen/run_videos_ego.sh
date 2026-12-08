#!/bin/zsh
# AGENTS.md step 7: Generate all 14 video clips via ego-browser (Omni 1.2 Flash 720p, zero popups, skips existing).
cd "$(dirname "$0")/.."
PY=../.venv/bin/python
$PY gen/ego_flow.py video gen/videos.json gen/video v01_wall_moon v03_wheel v04_kiln v_drum v_horse
$PY gen/ego_flow.py video gen/videos98.json gen/video v98_window v98_go v99_indigo
$PY gen/ego_flow.py video gen/videos9.json gen/video v9b_huangshan v9_umbrella_turn v9c_terrace
$PY gen/ego_flow.py video gen/videos910.json gen/video v910_fast
$PY gen/ego_flow.py video gen/videos911.json gen/video v911_type v911_luo
ln -sf v910_fast.mp4 gen/video/v915_fast.mp4
ln -sf v911_type.mp4 gen/video/v915_type.mp4
$PY gen/ego_flow.py credits
echo ALL_VIDEOS_DONE
