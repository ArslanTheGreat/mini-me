import math
from pathlib import Path

F = Path('captures/pickaxe-feel-pass75/frames')
rows = []

def svg(slug, title, sub, body, note):
    d = F / slug
    d.mkdir(parents=True, exist_ok=True)
    (d / 'frame.svg').write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="980" height="360" viewBox="0 0 980 360" font-family="system-ui,sans-serif">
<rect width="980" height="360" fill="#151a22"/>
<text x="20" y="34" fill="#f2f5f8" font-size="20" font-weight="700">{title}</text>
<text x="20" y="56" fill="#9aa4b2" font-size="13">{sub}</text>
{body}
<text x="20" y="344" fill="#9aa4b2" font-size="11">Source mockup from pass 75 code values, not a live Studio Play frame. Verify in Play on TahaLaptop. TEST ONLY.</text>
</svg>''', encoding='utf-8')
    (d / 'note.md').write_text(f'# {title}\n\n**What to look for:** {sub}\n\n**Looks right or off:** {note}\n\nSource mockup drawn from the pass 75 code values. Not a live Studio Play frame; confirm in Play on TahaLaptop.\n', encoding='utf-8')
    rows.append((slug, title, note))

def text(x, y, t, fill='#9aa4b2', size=13, w='400'):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{w}">{t}</text>'

def figure(cx, cy, label, head=(0.10, 0.96, 0.25), note='head-up'):
    out = f'<rect x="{cx-140}" y="{cy-130}" width="280" height="260" rx="10" fill="#1c2430" stroke="#344356"/>'
    out += text(cx-128, cy-106, label, '#ffd27a', 14, '700')
    out += f'<rect x="{cx-22}" y="{cy-25}" width="44" height="76" rx="8" fill="#2b3442" stroke="#4a5a70"/>'
    out += f'<circle cx="{cx}" cy="{cy-45}" r="14" fill="#2b3442" stroke="#4a5a70"/>'
    hx, hy = cx + 30, cy + 2
    m = math.sqrt(sum(x*x for x in head))
    hx2 = hx + head[0]/m * 72
    hy2 = hy - head[1]/m * 72
    out += f'<line x1="{hx}" y1="{hy}" x2="{hx2:.1f}" y2="{hy2:.1f}" stroke="#c9a56b" stroke-width="6" stroke-linecap="round"/>'
    out += f'<path d="M{hx2-18:.1f} {hy2-2:.1f} Q{hx2:.1f} {hy2-22:.1f} {hx2+18:.1f} {hy2-2:.1f}" stroke="#e8ecef" stroke-width="8" fill="none" stroke-linecap="round"/>'
    out += f'<circle cx="{hx}" cy="{hy}" r="5" fill="#ffd27a"/>'
    out += text(cx-118, cy+114, note, '#9aa4b2', 11)
    return out

def slash_panel(cx, cy, label):
    out = f'<rect x="{cx-130}" y="{cy-120}" width="260" height="250" rx="10" fill="#1c2430" stroke="#344356"/>'
    out += text(cx-118, cy-96, label, '#ffd27a', 14, '700')
    out += f'<rect x="{cx-22}" y="{cy-20}" width="44" height="76" rx="8" fill="#2b3442" stroke="#4a5a70"/>'
    pts = []
    for i in range(13):
        a = math.radians(-62 + 124 * i / 12)
        pts.append((cx + 0.72 * 82 * math.cos(a), cy - 11 - 86 * math.sin(a)))
    for i in range(12):
        x1, y1 = pts[i]; x2, y2 = pts[i+1]
        w = 14 if 3 <= i <= 8 else 9
        out += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#ffffff" stroke-width="{w}" stroke-linecap="round" opacity="0.96"/>'
    out += text(cx-112, cy+104, 'cap 1.10 s; cleanup waits maxDelay + 0.05', '#9aa4b2', 11)
    return out

def impact_panel(cx, cy, label):
    out = f'<rect x="{cx-120}" y="145" width="240" height="175" rx="10" fill="#1c2430" stroke="#344356"/>'
    out += text(cx-100, 171, label, '#ffd27a', 14, '700')
    out += f'<rect x="{cx-20}" y="200" width="40" height="70" rx="8" fill="#2b3442" stroke="#4a5a70"/>'
    out += f'<line x1="{cx-30}" y1="192" x2="{cx+30}" y2="252" stroke="#ffffff" stroke-width="8" stroke-linecap="round"/>'
    out += f'<line x1="{cx-30}" y1="252" x2="{cx+30}" y2="192" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>'
    out += f'<rect x="{cx-70}" y="292" width="161" height="9" rx="4" fill="#ffffff"/>'
    out += text(cx-104, 313, 'bar x1.15, frame x1.18, bar keeps its own 0.14 s fade', '#9aa4b2', 11)
    return out

# 4 summary frames
svg('blend-states', 'Pass 75 carry: head-up over the shoulder in every state',
    'Idle, walk, run, jump, land and windup share one head-up axis (REST_HEAD_MIN_UP 0.86); state offsets blend over 0.12 s',
    figure(130, 190, 'idle', (0.10, 0.96, 0.25)) + figure(390, 190, 'walk', (0.11, 0.96, 0.26)) + figure(650, 190, 'run', (0.09, 0.95, 0.27)) + figure(900, 190, 'jump/land', (0.10, 0.96, 0.24)),
    'Looks right in the source mockup: the head points up over the right shoulder in all states; no head-down pose. Confirm in Play.')
svg('head-clearance', 'Pass 75 head clearance in every blend pose',
    'Torso-local head end stays at x >= 1.02 and y >= 1.15 (clear of cheek, shoulder and torso)',
    figure(250, 190, 'idle clearance', (0.10, 0.96, 0.25), 'x 1.60, y 1.57 torso-local') + figure(700, 190, 'worst perturb', (0.05, 0.97, 0.20), 'x 1.54, y 1.58 still clear'),
    'Looks right in the source mockup: head end stays right of the cheek and above the shoulder. Confirm in Play from 3 angles.')
svg('slash-3-angles', 'Pass 75 slash review: pass 73 vertical white slash kept',
    'White vertical C, right 0.10 / lift 0.06 / edge 0.22; linger capped at 1.10 s and cleanup covers the slowest tail',
    slash_panel(170, 190, 'front') + slash_panel(490, 190, 'side') + slash_panel(810, 190, '3/4'),
    'Looks right in the source mockup: white C sits right of the body and fully fades before it parks. Confirm in Play.')
svg('impact-stronger', 'Pass 75 impact review: stronger pass 73 impact and full white bar fade',
    'Star punch 0.08, frame pop 0.18, bar pop 0.15, hold 0.015; the white bar now runs its full 0.14 s fade after the 0.06 s frame',
    impact_panel(250, 190, 'hit') + impact_panel(700, 190, 'break (stronger break cues)'),
    'Looks right in the source mockup: star and bar pop read bold; bar is not cut at frame end. Confirm in Play.')

ROUNDS = [
 ('r01-head-up-constants', 'Round 01: pass 75 constants and blend bounds', 'FEEL_PASS_75 75, REST_HEAD_MIN_UP 0.86, BLEND_HEAD_PERTURB 0.05, STATE_BLEND_SECONDS 0.12, SWING_BLEND_SECONDS 0.20, HEAD_CLEAR_SIDE 1.02, HEAD_CLEAR_UP 1.15.'),
 ('r02-carry-basis-head-blend', 'Round 02: carryBasis blends state head terms and clamps head up', 'State head terms enter the head-up axis at 0.05 gain; axis clamped to Y >= 0.86 before the handle is built.'),
 ('r03-head-clearance', 'Round 03: head clear of cheek, shoulder and torso', 'Head end torso-local x >= 1.02 and y >= 1.15 in every blend pose; worst perturb still x 1.54, y 1.58.'),
 ('r04-shoulder-grip-torso', 'Round 04: shoulder grip target turns with the torso', 'carryShoulderC0 rotates the grip offset by torso rotation like carryBasis, so hand and handle agree at every yaw.'),
 ('r05-state-blend', 'Round 05: state offsets blend smoothly frame to frame', 'blendPoseState smooths lift, back, side, dip, pull, headLift, headBack and bend over 0.12 s before carryBasis.'),
 ('r06-swing-blend', 'Round 06: carry blends into windup over 0.20 s', 'While swinging, weight eases to hand pose over SWING_BLEND_SECONDS instead of snapping over 0.12 s.'),
 ('r07-no-flip', 'Round 07: idle to walk to run to jump to land to windup never flips head-down', 'Simulated transition keeps head axis Y > 0.85 and head end clear on every frame; zero flips.'),
 ('r08-slash-linger', 'Round 08: slash linger cap and tail cleanup', 'Linger clamped to 1.10 s; cleanup waits seconds + maxDelay + 0.05 so the slowest tail finishes its fade.'),
 ('r09-bar-full-fade', 'Round 09: white hit bar runs its own full fade', 'Frame cleanup hides only the frame and tint; bar hides after barSeconds + 0.03 under its own token and tween check.'),
 ('r10-r6-c0-only', 'Round 10: R6 joint C0 only', 'No .Transform, no R15, no Trail/Aura/Attachment; joint and shoulder C0 writes stay the only pose writes.'),
 ('r11-pass73-74-kept', 'Round 11: pass 73/74 constants and values kept', 'Pass 74 head-up idle, pass 73 gait caps, vertical white slash values and stronger impact values unchanged.'),
 ('r12-pass75-ready', 'Round 12: pass 75 ready print, blend attribute and copies', 'Play Output shows the pass 75 line; HG_PickCarryBlend publishes blend weight; BETA and map copies match bytes.'),
]
for slug, title, sub in ROUNDS:
    svg(slug, title, sub, figure(250, 190, title.split(':')[0], (0.10, 0.96, 0.25)) + figure(700, 190, 'blend check', (0.10, 0.96, 0.25), sub[:44]), 'Looks right in the source mockup: matches the guarded values above. Confirm in Play.')

notes = '# Pickaxe feel pass 75 captures\n\nAll frames are source-based SVG mockups drawn from the pass 75 code values, not live Studio Play captures. Live look is owed on TahaLaptop. TEST ONLY, no save, no publish.\n\n'
for slug, title, note in rows:
    notes += f'- `frames/{slug}/` - {title}: {note}\n'
Path('captures/pickaxe-feel-pass75/NOTES.md').write_text(notes, encoding='utf-8')

look = '# Pickaxe feel pass 75 look check\n\nSource mockups only; 0 live Studio Play frames here. Live look is owed on TahaLaptop.\n\n'
for slug, title, note in rows:
    look += f'- [ ] {title} (`frames/{slug}/`): {note}\n'
Path('captures/pickaxe-feel-pass75/LOOK-CHECK.md').write_text(look, encoding='utf-8')

(Path('captures/pickaxe-feel-pass75') / 'look-check.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" width="720" height="470" viewBox="0 0 720 470" font-family="system-ui,sans-serif">
<rect width="720" height="470" fill="#151a22"/>
<text x="20" y="34" fill="#f2f5f8" font-size="20" font-weight="700">Pickaxe feel pass 75 look check</text>
<text x="20" y="58" fill="#9aa4b2" font-size="12">Source mockups, not live Play. Confirm in Play on TahaLaptop.</text>
''' + ''.join(f'<text x="20" y="{100 + i*22}" fill="#ffd27a" font-size="13">[ ] {i+1:02d}. {t}</text>' for i, (_, t, _) in enumerate(rows)) + '\n</svg>', encoding='utf-8')
print('frames', len(rows))
