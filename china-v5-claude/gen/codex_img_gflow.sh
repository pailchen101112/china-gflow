#!/bin/zsh
# CODEX_IMG drop-in via ego-browser (no Chrome popups): codex_img_gflow.sh <out.png> <prompt>
exec "$(dirname "$0")/../../.venv/bin/python" "$(dirname "$0")/ego_flow.py" codex "$1" "$2"
