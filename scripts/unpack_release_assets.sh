#!/bin/sh
# Download (if missing) and unpack the pre-generated R1 plates, Omni 1.2 Flash video clips,
# Blender Cycles frames, 千里江山图 wash sequence, and soundtrack from GitHub Releases so you can
# run `python3 v98.py --cut cut_r1 --name r1` immediately with ZERO API keys or Flow credits.
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REPO="pailchen101112/china-gflow"
TAG="${1:-v1.0.0}"
DL="$ROOT/china-v5-claude/dl/release_cache"
mkdir -p "$DL" "$ROOT/china-v5-claude/out"

for f in china-r1-plates-and-videos.tar.gz china-r1-rendered-sequences.tar.gz; do
  if [ -f "$ROOT/release_Staging/$f" ]; then
    src="$ROOT/release_Staging/$f"
  else
    src="$DL/$f"
    if [ ! -f "$src" ]; then
      echo "Downloading $f from https://github.com/$REPO/releases/download/$TAG/$f ..."
      curl -fL -o "$src" "https://github.com/$REPO/releases/download/$TAG/$f"
    fi
  fi
  echo "Extracting $f into china-v5-claude/ ..."
  tar -xzf "$src" -C "$ROOT/china-v5-claude"
done

ln -sf v910_fast.mp4 "$ROOT/china-v5-claude/gen/video/v915_fast.mp4"
ln -sf v911_type.mp4 "$ROOT/china-v5-claude/gen/video/v915_type.mp4"
echo "All R1 assets unpacked! To render the 1080p film (576 frames):"
echo "  cd china-v5-claude"
echo "  python3 v98.py --cut cut_r1 --name r1"
echo "  ffmpeg -v error -y -i out/r1-silent.mp4 -i audio/score-v11-K27.m4a -c:v copy -c:a copy -shortest -movflags +faststart out/China-R1.mp4"
