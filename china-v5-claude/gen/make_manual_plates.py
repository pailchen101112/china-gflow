"""AGENTS.md step 5: Build the 3 manual plates from lock.json:
  1) plates9/ind2_d_framed.png (shot 5): scale s around (0,0) then translate so arc vertex -> (0.5W, 0.505H)
  2) plates9/jade4_b_framed.png (shot 10): shift by round((0.505 - yv) * H) px, fill vacated rows with dark plate bg
  3) plates/tiangong_centred.png (shot 35): detect bright station cluster above Earth limb and centre it horizontally
"""
import json, sys
from pathlib import Path
import cv2 as cv, numpy as np
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT))
import lock

lk = json.loads((ROOT / 'lock.json').read_text())

# 1. ind2_d_framed
im = cv.imread(str(ROOT / 'plates9/ind2_d.png'))
H, W = im.shape[:2]
a = lk['plates9/ind2_d']['arc']
xv, yv = lock.vertex(a)
s = max(1.25, abs(0.5 - xv) * 2 + 1.05, abs(0.505 - yv) * 2 + 1.05)
s = min(s, 1.55)
tx = 0.5 * W - s * xv * W
ty = 0.505 * H - s * yv * H
M = np.float32([[s, 0, tx], [0, s, ty]])
out_ind = cv.warpAffine(im, M, (W, H), flags=cv.INTER_CUBIC, borderMode=cv.BORDER_REFLECT)
cv.imwrite(str(ROOT / 'plates9/ind2_d_framed.png'), out_ind)
print(f'ind2_d_framed: xv={xv:.3f} yv={yv:.3f} s={s:.4f} tx={tx:.1f} ty={ty:.1f}')

# 2. jade4_b_framed
im = cv.imread(str(ROOT / 'plates9/jade4_b.png'))
H, W = im.shape[:2]
xv, yv = lock.vertex(lk['plates9/jade4_b']['arc'])
dy = round((0.505 - yv) * H)
bg = np.median(im[:40, :], axis=(0, 1)) if dy >= 0 else np.median(im[-40:, :], axis=(0, 1))
out_jade = np.empty_like(im)
out_jade[:] = np.rint(bg).astype(np.uint8)
if dy > 0:
    out_jade[dy:, :] = im[:H - dy, :]
elif dy < 0:
    out_jade[:H + dy, :] = im[-dy:, :]
else:
    out_jade[:] = im
cv.imwrite(str(ROOT / 'plates9/jade4_b_framed.png'), out_jade)
print(f'jade4_b_framed: xv={xv:.3f} yv={yv:.3f} dy={dy:+d}px bg={np.rint(bg).tolist()}')

# 3. tiangong_centred
im = cv.imread(str(ROOT / 'plates/tiangong.png'))
H, W = im.shape[:2]
gray = cv.cvtColor(im, cv.COLOR_BGR2GRAY)
top_h = int(H * 0.44)
mask = (gray[:top_h] > 28).astype(np.uint8)
ys, xs = np.where(mask > 0)
out_tg = im.copy()
if len(xs) > 100:
    pad = 36
    x0, y0 = max(0, int(xs.min()) - pad), max(0, int(ys.min()) - pad)
    x1, y1 = min(W, int(xs.max()) + pad), min(top_h, int(ys.max()) + pad)
    cx = float(xs.mean())
    if abs(cx - W / 2) > 20:
        patch = im[y0:y1, x0:x1].copy()
        space_bg = np.median(im[:40, :40], axis=(0, 1)).astype(np.uint8)
        out_tg[y0:y1, x0:x1] = space_bg
        dx = round(W / 2 - cx)
        nx0 = int(np.clip(x0 + dx, 0, W - (x1 - x0)))
        out_tg[y0:y1, nx0:nx0 + (x1 - x0)] = patch
        print(f'tiangong_centred: moved whole station bbox ({x1-x0}x{y1-y0}, cx={cx:.1f} -> {cx+dx:.1f}, dx={dx:+d}px)')
    else:
        print(f'tiangong_centred: station already near centre (cx={cx:.1f})')
else:
    print('tiangong_centred: kept as-is')
cv.imwrite(str(ROOT / 'plates/tiangong_centred.png'), out_tg)
