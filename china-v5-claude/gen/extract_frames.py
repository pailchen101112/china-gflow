"""R1 helper: Omni 1.2 Flash clips are native 24 fps with even cadence (analysis/cadence.py), so the Seedance
30->24 repairs (retime.py / fillgaps.py / evenspeed.py) are not needed. This dumps real frames, graded the same way.
    python3 gen/extract_frames.py <clip> <first> <count> [out_name]  -> gen/retimed/<out_name>/000.png ...(1920x1080)"""
import sys
from pathlib import Path
import numpy as np, cv2 as cv
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT))
_a = sys.argv; sys.argv = [sys.argv[0]]
import v5b
sys.argv = _a
name, first, count = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
out_name = sys.argv[4] if len(sys.argv) > 4 else name
cap = cv.VideoCapture(str(ROOT / 'gen' / 'video' / f'{name}.mp4')); F = []
while True:
    ok, f = cap.read()
    if not ok: break
    F.append(f)
out = ROOT / 'gen' / 'retimed' / out_name; out.mkdir(parents=True, exist_ok=True)
for p in out.glob('*.png'): p.unlink()
for t in range(count):
    im = F[min(first + t, len(F) - 1)].astype(np.float32) / 255
    im = cv.resize(cv.cvtColor(im, cv.COLOR_BGR2RGB), (1920, 1080), interpolation=cv.INTER_CUBIC)
    im = v5b.grade(np.clip(im, 0, 1), soften=False)
    cv.imwrite(str(out / f'{t:03d}.png'), cv.cvtColor(v5b.to8(im), cv.COLOR_RGB2BGR))
print(f'{name}: frames {first}-{first+count-1} of {len(F)} -> {out}')
