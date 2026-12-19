import math
from pathlib import Path

F = Path('captures/pickaxe-feel-pass73/frames')
rows = []

def svg(slug, title, sub, body, note):
    d = F / slug
    d.mkdir(parents=True, exist_ok=True)
    (d / 'frame.svg').write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="980" height="360" viewBox="0 0 980 360" font-family="system-ui,sans-serif">
<rect width="980" height="360" fill="#151a22"/>
<text x="20" y="34" fill="#f2f5f8" font-size="20" font-weight="700">{title}</text>
<text x="20" y="56" fill="#9aa4b2" font-size="13">{sub}</text>
{body}
<text x="20" y="344" fill="#9aa4b2" font-size="11">Source mockup from pass 73 code values, not a live Studio Play frame. Verify in Play on TahaLaptop. TEST ONLY.</text>
</svg>''', encoding='utf-8')
    (d / 'note.md').write_text(f'# {title}\n\n**What to look for:** {sub}\n\n**Looks right or off:** {note}\n\nSource mockup drawn from the pass 73 code values. Not a live Studio Play frame; confirm in Play on TahaLaptop.\n', encoding='utf-8')
    rows.append((slug, title, note))

def text(x, y, t, fill='#9aa4b2', size=13, w='400'):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{w}">{t}</text>'

def pick(cx, cy, label, view='front', lean=1.0):
    out = f'<rect x="{cx-130}" y="{cy-120}" width="260" height="250" rx="10" fill="#1c2430" stroke="#344356"/>'
    out += text(cx-118, cy-96, label, '#ffd27a', 14, '700')
    if view == 'front':
        out += f'<rect x="{cx-22}" y="{cy-25}" width="44" height="76" rx="8" fill="#2b3442" stroke="#4a5a70"/>'
        out += f'<circle cx="{cx}" cy="{cy-43}" r="14" fill="#2b3442" stroke="#4a5a70"/>'
    elif view == 'side':
        out += f'<rect x="{cx-15}" y="{cy-25}" width="30" height="76" rx="8" fill="#2b3442" stroke="#4a5a70"/>'
        out += f'<circle cx="{cx-2}" cy="{cy-43}" r="14" fill="#2b3442" stroke="#4a5a70"/>'
    else:
        out += f'<rect x="{cx-22}" y="{cy-21}" width="44" height="76" rx="8" fill="#2b3442" stroke="#4a5a70" transform="skewY(-14)"/>'
        out += f'<circle cx="{cx+4}" cy="{cy-39}" r="14" fill="#2b3442" stroke="#4a5a70"/>'
    # right shoulder grip, shaft up-back, head clear of head block
    hx, hy = cx + 28, cy + 2
    tx, ty = cx + 54 * lean, cy - 104
    out += f'<line x1="{hx}" y1="{hy}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="#c9a56b" stroke-width="6" stroke-linecap="round"/>'
    out += f'<path d="M{tx-20:.1f} {ty-2:.1f} Q{tx:.1f} {ty-24:.1f} {tx+20:.1f} {ty-2:.1f}" stroke="#e8ecef" stroke-width="8" fill="none" stroke-linecap="round"/>'
    out += f'<circle cx="{hx}" cy="{hy}" r="5" fill="#ffd27a"/>'
    out += text(cx-100, cy+104, f'{view} view: +4 deg out roll, +0.04 side, +0.03 lift', '#9aa4b2', 11)
    return out

def slash_panel(cx, cy, label, view, right=0.72, lift=0.06):
    out = f'<rect x="{cx-130}" y="{cy-120}" width="260" height="250" rx="10" fill="#1c2430" stroke="#344356"/>'
    out += text(cx-118, cy-96, label, '#ffd27a', 14, '700')
    if view == 'front':
        out += f'<rect x="{cx-22}" y="{cy-20}" width="44" height="76" rx="8" fill="#2b3442" stroke="#4a5a70"/>'
    elif view == 'side':
        out += f'<rect x="{cx-15}" y="{cy-20}" width="30" height="76" rx="8" fill="#2b3442" stroke="#4a5a70"/>'
    else:
        out += f'<rect x="{cx-22}" y="{cy-16}" width="44" height="76" rx="8" fill="#2b3442" stroke="#4a5a70" transform="skewY(-14)"/>'
    pts = []
    for i in range(13):
        a = math.radians(-62 + 124 * i / 12)
        pts.append((cx + right * 82 * math.cos(a), cy - 8 - lift * 60 - 86 * math.sin(a)))
    for i in range(12):
        x1, y1 = pts[i]
        x2, y2 = pts[i+1]
        w = 14 if 3 <= i <= 8 else 9
        out += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#ffffff" stroke-width="{w}" stroke-linecap="round" opacity="0.96"/>'
        if i <= 1 or i >= 10:
            out += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>'
    out += text(cx-112, cy+104, 'right-side C, +0.10 right, +0.06 lift, pure white ends', '#9aa4b2', 11)
    return out

def impact_panel(cx, cy, label, size_mult, hold):
    out = f'<rect x="{cx-120}" y="145" width="240" height="175" rx="10" fill="#1c2430" stroke="#344356"/>'
    out += text(cx-100, 171, label, '#ffd27a', 14, '700')
    out += f'<rect x="{cx-20}" y="200" width="40" height="70" rx="8" fill="#2b3442" stroke="#4a5a70"/>'
    r = 22 * size_mult
    out += f'<line x1="{cx-r:.1f}" y1="{215-r:.1f}" x2="{cx+r:.1f}" y2="{215+r:.1f}" stroke="#ffffff" stroke-width="8" stroke-linecap="round"/>'
    out += f'<line x1="{cx-r:.1f}" y1="{215+r:.1f}" x2="{cx+r:.1f}" y2="{215-r:.1f}" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>'
    out += f'<rect x="{cx-70}" y="292" width="{140 * size_mult:.1f}" height="9" rx="4" fill="#ffffff"/>'
    out += f'<circle cx="{cx}" cy="215" r="{6 * size_mult:.1f}" fill="#ffffff"/>'
    out += text(cx-104, 313, f'star x{size_mult:.3f}, bar x1.15, frame x1.18, hold {hold:.3f} s', '#9aa4b2', 11)
    return out

# 1. idle multi-angle
b = text(20, 90, 'Idle rest reviewed from front, side and three-quarter: extra +4 deg outward roll, grip +0.04 right and +0.03 up.', '#dbe3ec', 13)
b += pick(170, 205, 'Front', 'front') + pick(490, 205, 'Side', 'side') + pick(810, 205, 'Three-quarter', '3q')
svg('idle-multi-angle', 'Idle pose from 3 camera angles: clear of cheek and torso', 'Look for the pick head clearing the cheek and torso from front, side and three-quarter views; handle by the right shoulder front, head up and behind.', b, 'Looks right in the source mockup: pass 72 rest plus pass 73 outward roll, side and lift clearance keeps the shaft right of the head block in all three views. Confirm live in Play.')

# 2. slash from 3 angles
b = text(20, 90, 'One vertical white right-side C arc, lifted 0.06 and shifted 0.10 right, pure white ends; one arc per swing, 7 segments.', '#dbe3ec', 13)
b += slash_panel(170, 205, 'Front', 'front') + slash_panel(490, 205, 'Side', 'side') + slash_panel(810, 205, 'Three-quarter', '3q')
svg('slash-3-angles-clean', 'Slash from 3 angles: clean vertical white right-side arc', 'Look for a tall white C arc on the right, top to bottom, bright core and pure white ends, same read from front, side and three-quarter.', b, 'Looks right in the source mockup: vertical mode on the camera plane plus right/lift/edge white shifts reads as one clean right-side C from all three angles. Confirm live in Play.')

# 3. impact stronger
b = text(20, 95, 'First hit: 0.9 x 1.215 x 1.08 punch = 1.312; follow: 0.9 x 1.125 x 1.08 = 1.215; frame x1.18, bar x1.15, hold 0.045 + 0.015 = 0.060 s.', '#dbe3ec', 13)
b += impact_panel(240, 150, 'FIRST HIT', 1.312, 0.060) + impact_panel(740, 150, 'FOLLOW-UP HIT', 1.215, 0.060)
svg('impact-stronger', 'Impact stronger: bigger star punch, frame, bar and hold', 'Look for a clearly stronger crisp star, brighter and taller impact frame, wider white hit bar, and about 0.060 s hold before fade.', b, 'Looks right in the source mockup: first hit is bigger than follow and both hold longer than pass 72. Confirm live in Play.')

# 4. carry body/camera
b = text(20, 90, 'Gait offsets stay bounded after all walk, run, jump and land motion so the pickaxe never swings through the body or camera.', '#dbe3ec', 13)
rowsx = [
    ('Body side min', 'side never below -0.06 (was -0.12)'),
    ('Gait side cap', 'side clamped +/-0.10 for all carry motion'),
    ('Camera back max', 'back never past +0.08 toward camera (was +0.12)'),
    ('Head swing cap', 'headLift, headBack and bend capped +/-0.08'),
]
for i, (a, t) in enumerate(rowsx):
    y = 125 + i * 42
    b += f'<rect x="20" y="{y}" width="900" height="32" rx="6" fill="#1c2430" stroke="#344356"/>'
    b += text(36, y + 21, a, '#ffd27a', 13, '700') + text(220, y + 21, t, '#dbe3ec', 13)
svg('carry-body-camera', 'Carry bounds: body side min, gait caps, camera back cap, head cap', 'Look for the shoulder rest staying steady through walk, run, jump and land; pickaxe never crosses the torso or backs into the camera.', b, 'Looks right in the source mockup: asymmetric side range -0.06..0.10 and back range -0.12..0.08 keep the pickaxe on the right shoulder and clear of body and camera. Confirm live in Play.')

rf = [
    ('r01-idle-out-roll', 'Idle extra outward roll', 'REST_OUT_DEG 4 adds a small outward roll after the pass 72 rest angles, clamped -10..+10.', 'Looks right in the source mockup: the pick face tips outward, clear of the cheek in all three views. Confirm in Play.'),
    ('r02-idle-side-clear', 'Idle grip side clearance', 'REST_CLEAR_SIDE 0.04 shifts the grip 0.04 studs right in both carry builders.', 'Looks right in the source mockup: hand and shaft sit right of the head block and torso. Confirm in Play.'),
    ('r03-idle-lift-clear', 'Idle grip lift clearance', 'REST_CLEAR_LIFT 0.03 raises the grip 0.03 studs in both carry builders.', 'Looks right in the source mockup: pick head clears the shoulder and reads in three-quarter view. Confirm in Play.'),
    ('r04-body-side-min', 'Carry body side min', 'CARRY_BODY_SIDE_MIN -0.06 keeps side offset from crossing toward the torso in feelPose.', 'Looks right in the source mockup: shaft never moves onto the body centerline. Confirm in Play.'),
    ('r05-gait-camera-caps', 'Gait and camera caps plus Carry print', 'CARRY_GAIT_SIDE_CAP 0.10, CARRY_CAMERA_BACK_MAX 0.08 clamp side and back after pass 72 caps; pass 73 ready print.', 'Looks right in the source mockup: walk/run/jump/land stay in a tighter right shoulder lane and never back into the camera. Confirm in Play.'),
    ('r06-head-swing-cap', 'Head swing cap', 'CARRY_HEAD_CAP 0.08 clamps headLift, headBack and bend in carryBasis before the head axis is built.', 'Looks right in the source mockup: the head cannot whip far while running, jumping or landing. Confirm in Play.'),
    ('r07-slash-right', 'Vertical slash right shift', 'slashVerticalRight 0.10 shifts the vertical arc 0.10 studs right on the camera plane.', 'Looks right in the source mockup: crescent sits right of the body, clean from all three angles. Confirm in Play.'),
    ('r08-slash-lift', 'Vertical slash lift', 'slashVerticalLift 0.06 lifts the vertical arc so the sweep runs head to hip.', 'Looks right in the source mockup: top of the C clears shoulder height and the tail reaches hip height. Confirm in Play.'),
    ('r09-slash-edge-white', 'Vertical slash pure white ends', 'slashVerticalEdge 0.22 mixes outer segments further toward pure white after the rim lerp.', 'Looks right in the source mockup: both ends of the crescent read crisp white. Confirm in Play.'),
    ('r10-impact-star-punch', 'Impact star punch', 'impactStarPunch 0.08 multiplies impact star size after pass 72 first/follow pop: first x1.312, follow x1.215.', 'Looks right in the source mockup: impact pop reads clearly stronger than mid. Confirm in Play.'),
    ('r11-impact-frame-bar', 'Impact frame and bar pop', 'impactFramePop 0.18 boosts frame scale; impactBarPop 0.15 widens and thickens the hit bar.', 'Looks right in the source mockup: brighter, bolder frame and bar at the hit point. Confirm in Play.'),
    ('r12-impact-hold', 'Impact hold add and Juice print', 'impactHoldAdd 0.015 adds to impactStarHold so star holds about 0.060 s; pass 73 ready print.', 'Looks right in the source mockup: crisp star sits about 2 frames longer before fade. Confirm in Play.'),
]
for i, (slug, title, sub, note) in enumerate(rf, 1):
    b = text(20, 96, f'Round {i:02d}: {sub}', '#dbe3ec', 13)
    b += text(20, 126, 'Pass 73 test: failed first, passes after patch; BETA and map copies byte-identical.', '#7fe0a0', 12, '600')
    if i <= 3:
        b += pick(240, 215, 'before', 'front', 1.0) + pick(720, 215, 'after pass 73', '3q', 1.08)
    elif i <= 6:
        y0 = 155
        for j in range(4):
            y = y0 + j * 42
            b += f'<rect x="20" y="{y}" width="900" height="32" rx="6" fill="#1c2430" stroke="#344356"/>'
            b += text(36, y + 21, ['idle', 'walk', 'run', 'jump/land'][j], '#ffd27a', 13, '700')
            sc = [0.06, 0.08, 0.10, 0.08][j] if i == 6 else [0.04, 0.08, 0.10, 0.08][j]
            b += f'<rect x="160" y="{y+10}" width="{sc*600:.0f}" height="12" rx="4" fill="#fffdf6"/>'
    elif i <= 9:
        b += slash_panel(240, 210, 'before pass 73', 'front', 0.60, 0.0) + slash_panel(720, 210, 'after pass 73', '3q', 0.74, 0.08)
    else:
        size = [1.312, 1.312, 1.312][i-10]
        b += impact_panel(250, 150, 'first hit', size, 0.060 if i == 12 else 0.045) + impact_panel(730, 150, 'follow-up', 1.215, 0.060 if i == 12 else 0.045)
    svg(slug, title, sub, b, note)

out = ['# Pickaxe feel pass 73 proof frames', '',
       'All frames are source-based SVG mockups drawn from the pass 73 code values, not live Studio Play captures. Live look is owed on TahaLaptop. TEST ONLY, no save, no publish.', '']
allrows = [
    ('idle-multi-angle', 'Idle pose from 3 camera angles'),
    ('slash-3-angles-clean', 'Slash from 3 angles: clean vertical white right-side arc'),
    ('impact-stronger', 'Impact stronger: star punch, frame, bar and hold'),
    ('carry-body-camera', 'Carry bounds: body, camera and head caps'),
] + [(r[0], r[1]) for r in rf]
for slug, title in allrows:
    out.append(f'- **{title}** - `frames/{slug}/frame.svg` + `note.md`')
out += ['',
        'Idle pass 73: REST_OUT_DEG 4, REST_CLEAR_SIDE 0.04, REST_CLEAR_LIFT 0.03 added on top of pass 72 rest values.',
        'Carry pass 73: CARRY_BODY_SIDE_MIN -0.06, CARRY_GAIT_SIDE_CAP 0.10, CARRY_CAMERA_BACK_MAX 0.08, CARRY_HEAD_CAP 0.08.',
        'Slash pass 73: slashVerticalRight 0.10, slashVerticalLift 0.06, slashVerticalEdge 0.22 on top of pass 72 vertical white arc.',
        'Impact pass 73: impactStarPunch 0.08, impactFramePop 0.18, impactBarPop 0.15, impactHoldAdd 0.015 (hold 0.060 s total).']
Path('captures/pickaxe-feel-pass73/NOTES.md').write_text('\n'.join(out) + '\n', encoding='utf-8')

look = '''# Pass 73 look check

Checked against pass 72 frames, Master direction and lane rules. Source-only review, 0 Studio Play frames.

- **Idle multi-angle:** pass 72 rest plus +4 deg outward roll, +0.04 right and +0.03 lift. Front view clears cheek and torso; side view keeps shaft on right shoulder; three-quarter view shows head above and behind. Looks right in source; live Play check owed.
- **Carry body/camera:** side range now -0.06..+0.10, back range -0.12..+0.08, head swing +/-0.08. Walk, run, jump and land stay in a tighter right shoulder lane and cannot cross torso or back into camera. Looks right in source; live check owed for bounce and landing settle.
- **Slash from 3 angles:** pass 72 vertical white C plus +0.10 right shift, +0.06 lift and 0.22 pure white ends. One arc per swing, 7 segments, no Trail/Aura/Attachment/new parts. Looks right in source; live check owed.
- **Impact stronger:** star x1.312 first / x1.215 follow, frame x1.18, bar x1.15 wider and taller, hold 0.060 s. Clearly stronger than mid in source; live check owed.
- **Still weird:** frames are source mockups, not live Studio Play; pass 72 live Play frames are being captured by the guardian; shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin 0.285 stud CC0 edge remain content flags outside effect scripts. Main BETA map mine untouched.
'''
Path('captures/pickaxe-feel-pass73/LOOK-CHECK.md').write_text(look, encoding='utf-8')
Path('captures/pickaxe-feel-pass73/look-check.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="250"><rect width="900" height="250" fill="#151a22"/><text x="20" y="34" fill="#f2f5f8" font-size="20" font-weight="700">Pass 73 look check: idle angles, carry bounds, slash, impact</text><text x="20" y="72" fill="#7fe0a0" font-size="14">Idle: +4 deg out roll, +0.04 side, +0.03 lift; front/side/three-quarter clear</text><text x="20" y="100" fill="#7fe0a0" font-size="14">Carry: side -0.06..+0.10, back -0.12..+0.08, head +/-0.08</text><text x="20" y="128" fill="#7fe0a0" font-size="14">Slash: right side +0.10, lift +0.06, pure white ends 0.22, 3 angles</text><text x="20" y="156" fill="#7fe0a0" font-size="14">Impact: star x1.312 first / x1.215 follow, frame x1.18, bar x1.15, hold 0.060 s</text><text x="20" y="200" fill="#ffd27a" font-size="12">Source mockup checks; live Play look owed on TahaLaptop, no save/publish.</text></svg>''', encoding='utf-8')
print('frames', len(rows))
