#!/bin/zsh
# AGENTS.md step 3 (base plates) via Google Flow / gflow-cli instead of Ark + CODEX_IMG. Sequential, skips existing files.
cd "$(dirname "$0")/.."
PY=../.venv/bin/python
$PY gen/gflow_gen.py image gen/stills.json plates6 s01_wall_moon s02_chuanghua s03b_wheel s04_kiln s11_rubbing s12_lacquer s13_gong s14_fast s15_fan s17_armillary drum3
$PY gen/gflow_gen.py image gen/stills9.json plates9 hs3_i jade4_b ind2_d go3_d tr4_d
$PY gen/gflow_gen.py image gen/stills910.json plates9 luo_b
$PY gen/gflow_gen.py image gen/stills911.json plates9 type_d
$PY gen/gflow_gen.py image gen/stills98.json plates9 bam_a
for n in ink cablebridge tiehua robe2 dragon2 dunhuang2 panda2 xiaolongbao celadon2 opera tiangong qinghua_dish; do
  [ -f plates/$n.png ] && { echo "skip $n"; continue; }
  $PY gen/gflow_gen.py codex plates/$n.png "$($PY -c "import json,sys;print(json.load(open('plates/prompts.json'))[sys.argv[1]])" $n)" || echo "FAIL $n"
done
for n in horse thermal; do
  [ -f plates7/$n.png ] && { echo "skip $n"; continue; }
  $PY gen/gflow_gen.py codex plates7/$n.png "$($PY -c "import json,sys;print(json.load(open('plates7/prompts.json'))[sys.argv[1]])" $n)" || echo "FAIL $n"
done
echo DONE
