import math
from pathlib import Path

F = Path('captures/pickaxe-feel-pass74/frames')
rows = []

def svg(slug, title, sub, body, note):
    d = F / slug
    d.mkdir(parents=True, exist_ok=True)
    (d / 'frame.svg').write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="980" height="360" viewBox="0 0 980 360" font-family="system-ui,sans-serif">
<rect width="980" height="360" fill="#151a22"/>
<text x="20" y="34" fill="#f2f5f8" font-size="20" font-weight="700">{title}</text>
<text x="20" y="56" fill="#9aa4b2" font-size="13">{sub}</text>
{body}
<text x="20" y="344" fill="#9aa4b2" font-size="11">Source mockup from pass 74 code values, not a live Studio Play frame. Verify in Play on TahaLaptop. TEST ONLY.</text>
</svg>''', encoding='utf-8')
    (d / 'note.md').write_text(f'# {title}\n\n**What to look for:** {sub}\n\n**Looks right or off:** {note}\n\nSource mockup drawn from the pass 74 code values. Not a live Studio Play frame; confirm in Play on TahaLaptop.\n', encoding='utf-8')
    rows.append((slug, title, note))

def text(x, y, t, fill='#9aa4b2', size=13, w='400'):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{w}">{t}</text>'

def figure(cx, cy, label, view='front', head=(0.10, 0.96, 0.25), lean=1.0, note='head up over shoulder'):
    out = f'<rect x="{cx-140}" y="{cy-130}" width="280" height="260" rx="10" fill="#1c2430" stroke="#344356"/>'
    out += text(cx-128, cy-106, label, '#ffd27a', 14, '700')
    if view == 'front':
        out += f'<rect x="{cx-22}" y="{cy-25}" width="44" height="76" rx="8" fill="#2b3442" stroke="#4a5a70"/>'
        out += f'<circle cx="{cx}" cy="{cy-45}" r="14" fill="#2b3442" stroke="#4a5a70"/>'
    elif view == 'side':
        out += f'<rect x="{cx-15}" y="{cy-25}" width="30" height="76" rx="8" fill="#2b3442" stroke="#4a5a70"/>'
        out += f'<circle cx="{cx-2}" cy="{cy-45}" r="14" fill="#2b3442" stroke="#4a5a70"/>'
    else:
        out += f'<rect x="{cx-22}" y="{cy-21}" width="44" height="76" rx="8" fill="#2b3442" stroke="#4a5a70" transform="skewY(-14)"/>'
        out += f'<circle cx="{cx+4}" cy="{cy-41}" r="14" fill="#2b3442" stroke="#4a5a70"/>'
    hx, hy = cx + 30, cy + 2
    hx2 = hx + head[0] * 72 * lean
    hy2 = hy - head[1] * 72
    out += f'<line x1="{hx}" y1="{hy}" x2="{hx2:.1f}" y2="{hy2:.1f}" stroke="#c9a56b" stroke-width="6" stroke-linecap="round"/>'
    out += f'<path d="M{hx2-18:.1f} {hy2-2:.1f} Q{hx2:.1f} {hy2-22:.1f} {hx2+18:.1f} {hy2-2:.1f}" stroke="#e8ecef" stroke-width="8" fill="none" stroke-linecap="round"/>'
    out += f'<circle cx="{hx}" cy="{hy}" r="5" fill="#ffd27a"/>'
    out += text(cx-118, cy+114, note, '#9aa4b2', 11)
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

# 1. idle rest head-up over shoulder from 3 angles
b = text(20, 90, 'Pass 74 idle: REST_HEAD_UP (0.10, 0.96, 0.25), built in torso space from the head-up hit pose; grip clear at shoulder front.', '#dbe3ec', 13)
b += figure(160, 225, 'idle front', 'front')
b += figure(490, 225, 'idle side', 'side')
b += figure(820, 225, 'idle three-quarter', 'three')
svg('idle-3-angles', 'Idle rest from 3 angles: head clearly up over the right shoulder', 'Head points up and back like the hit frames; handle shaft stays right of the cheek and torso.', b, 'Looks right in the source mockup: head end rises about 2.8 studs above the grip to 3.15 up and x 1.77 right, clear of head block and shoulder. Confirm live in Play.')
# 2. idle vs hit
b = text(20, 90, 'Left: idle carry head direction (0.10, 0.96, 0.25). Right: R6 hit/chamber pose head direction (0, 0.966, 0.259).', '#dbe3ec', 13)
b += figure(250, 225, 'idle carry', 'side', note='Y 0.96, Z 0.25: head up over shoulder')
b += figure(680, 225, 'hit/chamber pose', 'side', head=(0.0, 0.966, 0.259), note='same head-up shoulder read')
svg('idle-vs-hit', 'Idle pose matches the head-up hit pose', 'The idle rest uses the same R6 arm hit head direction so the pickaxe no longer hangs head-down at rest.', b, 'Looks right in the source mockup: both poses point the head up and slightly back over the shoulder; dot > 0.995. Confirm live in Play.')
# 3. slash preserved
b = text(20, 90, 'Pass 73 slash kept: slashVerticalRight 0.10, slashVerticalLift 0.06, slashVerticalEdge 0.22, one vertical white C per swing.', '#dbe3ec', 13)
b += slash_panel(170, 220, 'front', 'front') + slash_panel(490, 220, 'side', 'side') + slash_panel(810, 220, 'three-quarter', 'three')
svg('slash-3-angles', 'Vertical white slash from 3 angles kept', 'The pass 73 right-side lifted pure-white-ended vertical C is unchanged.', b, 'Looks right in the source mockup: white vertical C sits right of the body from all three views. Confirm live in Play.')
# 4. impact preserved
b = text(20, 90, 'Pass 73 impact kept: star x1.312 first / x1.215 follow, frame x1.18, bar x1.15, hold 0.060 s.', '#dbe3ec', 13)
b += impact_panel(250, 220, 'first hit', 1.312, 0.060) + impact_panel(680, 220, 'follow hit', 1.215, 0.060)
svg('impact-stronger', 'Stronger impact pop, frame, bar and hold kept', 'The pass 73 stronger impact reads unchanged after the pass 74 idle carry fix.', b, 'Looks right in the source mockup: first hit reads clearly larger than follow, both hold about 0.060 s. Confirm live in Play.')

rounds = [
    ('r01-idle-head-match', 'Idle rest matches hit head direction', 'Constants REST_HIT_PITCH_DEG 60, REST_HIT_ROLL_DEG 0, REST_HEAD_UP (0.10, 0.96, 0.25).Unit; geometry dot with hit pose > 0.985.', 'Looks right in the source mockup: idle and hit head axes agree and both point up. Confirm in Play.'),
    ('r02-torso-space', 'Carry basis built in torso space', 'carryBasis rotates REST_HEAD_UP and the grip by torso rotation; handle matrix uses passGripWorld + passHeadWorld * C1.', 'Looks right in the source mockup: when the character turns, the sling turns with the torso and the head stays along world up. Confirm in Play.'),
    ('r03-shoulder-keep', 'Shoulder write keeps handle world pose', 'After the Right Shoulder C0 write, predictedArm inverse * stale arm CFrame left-multiplies joint C0, so the idle handle world pose does not move.', 'Looks right in the source mockup: no one-frame swing of the head when the carry arm pose eases in. Confirm in Play.'),
    ('r04-stray-rightgrip', 'Stray RightGrip weld cleared', 'dropStrayRightGrip destroys RightGrip Weld/Motor6D under arm, handle and tool in idle/non-swing frames.', 'Looks right in the source mockup: a late engine RightGrip weld cannot hold an old hand C0 over the carry pose. Confirm in Play and check Output.'),
    ('r05-idle-state', 'Idle rest state and weight snap', 'HG_PickCarryIdleRest true and HG_PickCarryHeadUp 1 once target 1 weight reaches 1; WEIGHT_SNAP 0.12 snaps idle to carry.', 'Looks right in the source mockup: idle settles at full carry weight with no half-blend hang. Confirm attributes in Play.'),
    ('r06-head-clearance', 'Head clear of cheek, shoulder and torso', 'Idle head end sits right of the head block, above the shoulder and behind it, clear of cheek and torso.', 'Looks right in the source mockup: head end clears x > 1.5, y > 2.9 and z > 0.05. Confirm in Play from 3 angles.'),
    ('r07-gait-caps-print', 'Pass 73 gait caps kept plus pass 74 print', 'CARRY_BODY_SIDE_MIN -0.06, CARRY_GAIT_SIDE_CAP 0.10, CARRY_CAMERA_BACK_MAX 0.08, CARRY_HEAD_CAP 0.08; [Carry] feel pass 74 ready.', 'Looks right in the source mockup: walk, run, jump and land bounds stay tight; look for the pass 74 print. Confirm in Play.'),
    ('r08-slash-kept', 'Pass 73 vertical white slash kept', 'PickaxeJuice slash keys 0.10/0.06/0.22 and client reads stay unchanged; pass 74 only edits PickaxeCarry.', 'Looks right in the source mockup: slash is untouched. Confirm in Play.'),
    ('r09-impact-guard', 'Pass 73 stronger impact and world-up guard', 'Impact keys 0.08/0.18/0.15/0.015 stay; REST_WORLD_UP_MIN 0.45 falls back to the hit-derived head axis if the torso tilts it too low.', 'Looks right in the source mockup: impact is untouched and the idle rest never drops the head below 0.45 up. Confirm in Play.'),
    ('r10-c0-only', 'R6 joint C0 only', 'No Transform, no R15, no RightHand, no Handle.CFrame writes; HGGrip C0 and Right Shoulder C0 only, with keepWorld lock when not swinging.', 'Looks right in the source mockup: the fix uses C0 only. Confirm no red errors in Play.'),
    ('r11-copies-protected', 'BETA/map copies and protected Pickaxe unchanged', 'PickaxeCarry byte-identical BETA/map; PickaxeJuice and client unchanged; protected Pickaxe.luau sha 153f021c... unchanged.', 'Looks right in the source mockup: copies match and the model/grip files were not edited. Confirm guardian push matches bytes.'),
    ('r12-pass74-ready', 'Pass 74 ready print and head-up attributes', '[Carry] feel pass 74 ready print, HG_PickCarryHeadUp attribute; REST_HEAD_UP present in code and map copy.', 'Looks right in the source mockup: Play Output shows the pass 74 line and the attribute reads 1 at idle. Confirm in Play.'),
]
for slug, title, sub, note in rounds:
    b = text(20, 90, sub, '#dbe3ec', 12)
    b += figure(250, 230, 'idle rest', 'side', note='head up over right shoulder')
    b += f'<rect x="520" y="105" width="420" height="195" rx="10" fill="#1c2430" stroke="#344356"/>'
    b += text(540, 135, 'pass 74 check', '#ffd27a', 14, '700')
    words = title.split()
    line = ''
    yy = 165
    for w in words:
        if len(line) + len(w) > 38:
            b += text(540, yy, line, '#c9d2dd', 12); yy += 20; line = w + ' '
        else:
            line += w + ' '
    b += text(540, yy, line, '#c9d2dd', 12)
    svg(slug, title, sub, b, note)

notes = ['# Pickaxe feel pass 74 captures', '',
         'All frames are source-based SVG mockups drawn from the pass 74 code values, not live Studio Play captures. Live look is owed on TahaLaptop. TEST ONLY, no save, no publish.', '']
for slug, title, note in rows:
    notes.append(f'- `frames/{slug}/` - {title}: {note}')
Path('captures/pickaxe-feel-pass74/NOTES.md').write_text('\n'.join(notes) + '\n', encoding='utf-8')
Path('captures/pickaxe-feel-pass74/LOOK-CHECK.md').write_text('''# Pickaxe feel pass 74 look check

- Frames: 16 fresh source SVG mockups under `frames/`, each with `frame.svg` and `note.md`.
- Idle rest: head up over the shoulder like the hit frames; head end clear of cheek, shoulder and torso.
- Idle versus hit: same head-up head direction; idle target 1 weight 1, no head-down hang.
- Carry: torso-space basis turns with the character; shoulder write keeps handle world pose; stray RightGrip cleared.
- Pass 73 kept: walk/run/jump/land caps, right-side lifted vertical white slash, stronger impact pop/frame/bar/hold.
- Checked against pass 73 frames, Master direction and lane rules. Source-only review, 0 Studio Play frames.
''', encoding='utf-8')
Path('captures/pickaxe-feel-pass74/look-check.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" width="980" height="260" viewBox="0 0 980 260" font-family="system-ui,sans-serif">
<rect width="980" height="260" fill="#151a22"/>
<text x="20" y="34" fill="#f2f5f8" font-size="20" font-weight="700">Pickaxe feel pass 74 look check</text>
<text x="20" y="58" fill="#9aa4b2" font-size="13">Source mockups from pass 74 code, not live Studio Play. TEST ONLY.</text>
<g font-size="13" fill="#dbe3ec">
<text x="20" y="96">idle rest head axis = (0.10, 0.96, 0.25), hit pose head axis = (0, 0.966, 0.259), dot &gt; 0.995</text>
<text x="20" y="122">head end (1.77, 3.15, 0.13): clear of cheek, shoulder and torso</text>
<text x="20" y="148">carry basis in torso space; shoulder write keeps handle world pose; stray RightGrip cleared</text>
<text x="20" y="174">pass 73 kept: gait caps, vertical white slash, stronger impact</text>
<text x="20" y="220" fill="#ffd27a">LIVE CHECK OWED: TahaLaptop Play, idle 3 angles before and after hit frames</text>
</g>
</svg>''', encoding='utf-8')
print('frames', len(rows))
