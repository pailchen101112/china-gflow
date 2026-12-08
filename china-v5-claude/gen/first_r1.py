"""AGENTS.md step 6: 11 framed first-frames (1920x1080) + 2 raw-shifted first-frames (2048x1152) from cut_r1."""
import json, sys
from pathlib import Path
import cv2 as cv, numpy as np
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT))
import cut_r1
sys.modules['cut_v9'] = cut_r1
_a = sys.argv; sys.argv = [sys.argv[0]]
import v9, v5b, v6, lock
sys.argv = _a

PAIRS = (
    (0, 'v01_wall_moon'), (55, 'v98_window'), (80, 'v03_wheel'), (105, 'v04_kiln'),
    (167, 'v911_type'), (191, 'v911_luo'), (216, 'v_horse'), (266, 'v98_go'),
    (279, 'v98_fast'), (376, 'v_drum'), (390, 'v9_umbrella_turn'),
)
for start, name in PAIRS:
    sh = next(r for r in v5b.ROWS if r['start'] == start)
    M, arc, info = v5b.framing(sh)
    img = cv.warpAffine(v6.raw(sh['plate']), M, (v5b.W, v5b.H),
                        flags=cv.INTER_AREA if info['scale'] < 1 else cv.INTER_CUBIC,
                        borderMode=cv.BORDER_REFLECT)
    cv.imwrite(str(ROOT / 'gen' / 'first' / f'{name}.png'), cv.cvtColor(v5b.to8(img), cv.COLOR_RGB2BGR))
    crest = float(arc(np.float32([v5b.W * sh.get('xv', .5)]))[0]) / v5b.H
    print(f'framed {name:18s} plate={sh["plate"]:20s} crest={crest:.4f}')

lk = json.loads((ROOT / 'lock.json').read_text())
for plate, name in (('plates9/hs3_i', 'v9b_huangshan'), ('plates9/tr4_d', 'v9c_terrace')):
    im = cv.imread(str(ROOT / f'{plate}.png'))
    H, W = im.shape[:2]
    xv, yv = lock.vertex(lk[plate]['arc'])
    dy = round((0.505 - yv) * H)
    M = np.float32([[1, 0, 0], [0, 1, dy]])
    out = cv.warpAffine(im, M, (W, H), borderMode=cv.BORDER_REPLICATE)
    cv.imwrite(str(ROOT / 'gen' / 'first' / f'{name}.png'), out)
    print(f'shift  {name:18s} plate={plate:20s} yv={yv:.4f} dy={dy:+d}px -> new_yv={(yv*H+dy)/H:.4f}')
