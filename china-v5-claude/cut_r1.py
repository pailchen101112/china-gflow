"""R1: Replication of zahT3's 《China》 V9.15 by 陈家小厨 (@pailchen101112) directing Google Antigravity (Gemini 4 Carbon)
with ego-browser + Google Flow (Nano Banana 2.1 + Gemini Omni 1.2 Flash).
Based on zahT3's 《China》 (https://github.com/zahT3/china); pacing and 'There's / more to / discover' borrowed from Anthropic's Claude Opus 5.5 launch film."""
import copy, cut_v915
SHOTS = copy.deepcopy(cut_v915.SHOTS)
TITLES = cut_v915.TITLES
START, END = cut_v915.START, cut_v915.END
CREDIT = dict(cut_v915.CREDIT, text='陈家小厨', track=.12, size=38, y=.895)
def at(k): return next(i for i, s in enumerate(SHOTS) if s['start'] == k)
# Reset original plate-specific dc offsets so every new plate's detected arc lands cleanly on 50.5%:
SHOTS[at(303)].pop('dc', None)   # shot 17 s15_fan
SHOTS[at(435)].pop('dc', None)   # shot 29 dunhuang2
SHOTS[at(376)]['xv'] = 0.50      # shot 23 drum3: drummer hands centered
SHOTS[at(191)]['dc'] = -0.105    # shot 9 luo_b: lock top brass rim onto 50.5%
SHOTS[at(216)]['dc'] = +0.025    # shot 11 horse: lock upper edge of terracotta ground arc onto 50.5%
SHOTS[at(466)]['dc'] = -0.025    # shot 35 tiangong_centred: lock bright upper atmosphere limb onto 50.5%
SHOTS[at(424)]['dc'] = -0.085    # shot 27 robe2: lock top wave crest onto 50.5% so 'discover' sits on bright yellow satin
SHOTS[at(376)]['shade'] = 0.35   # shot 23 v_drum: keep 'r' of 'discover' crisp against bright courtyard stone
# Video in-points and legacy vz cleanup (our first frames are already locked to 50.5%):
SHOTS[at(80)].pop('vz', None);  SHOTS[at(80)]['inp'] = 12   # shot 3 v03_wheel
SHOTS[at(105)].pop('vz', None); SHOTS[at(105)]['inp'] = 20  # shot 4 v04_kiln
SHOTS[at(179)]['inp'] = 36                                  # shot 8 v9b_huangshan
SHOTS[at(191)]['inp'] = 8                                   # shot 9 v911_luo
SHOTS[at(266)]['inp'] = 45                                  # shot 15 v98_go: white stone click at +1 frame
SHOTS[at(376)]['inp'] = 55                                  # shot 23 v_drum: sticks hit hide at +2 frames (exact audio boom at frame 378)
def schedule():
    rows = []
    for i, s in enumerate(SHOTS):
        b = SHOTS[i + 1]['start'] if i + 1 < len(SHOTS) else END
        rows.append(dict(s, shot=i + 1, end=b, frames=b - s['start'], in_seconds=round(s['start'] / 24, 3), out_seconds=round(b / 24, 3)))
    return rows
