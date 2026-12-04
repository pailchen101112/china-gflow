#!/bin/sh
# Render the workflow figures in this folder to 2x PNG with headless Chrome:
#   ./render.sh workflow-china workflow-general workflow-general-en
# The page height comes from data-h on each file's <body>. On Linux or Windows set CHROME
# to the browser binary; the figures use macOS fonts (Songti SC, PingFang SC, Times).
set -e
cd "$(dirname "$0")"
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
profile="${TMPDIR:-/tmp}/china-figures-chrome"
for name in "$@"; do
  # page height: data-h on <body>, read after the page's script has laid it out
  h=$("$CHROME" --headless=new --disable-gpu --no-first-run --user-data-dir="$profile" \
    --window-size=1200,1000 --virtual-time-budget=5000 --dump-dom "file://$PWD/$name.html" 2>/dev/null |
    grep -o 'data-h="[0-9]*"' | head -1 | grep -o '[0-9][0-9]*')
  "$CHROME" --headless=new --disable-gpu --no-first-run --hide-scrollbars \
    --user-data-dir="$profile" --force-device-scale-factor=2 \
    --window-size=1200,"$h" --virtual-time-budget=5000 \
    --screenshot="$PWD/$name.png" "file://$PWD/$name.html" 2>/dev/null
  echo "$name.png"
done
