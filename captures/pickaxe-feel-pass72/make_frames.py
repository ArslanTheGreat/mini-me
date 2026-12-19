import math
from pathlib import Path
F=Path('captures/pickaxe-feel-pass72/frames')
rows=[]
def svg(slug,title,sub,body,note):
    d=F/slug; d.mkdir(parents=True,exist_ok=True)
    (d/'frame.svg').write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="980" height="360" viewBox="0 0 980 360" font-family="system-ui,sans-serif">
<rect width="980" height="360" fill="#151a22"/>
<text x="20" y="34" fill="#f2f5f8" font-size="20" font-weight="700">{title}</text>
<text x="20" y="56" fill="#9aa4b2" font-size="13">{sub}</text>
{body}
<text x="20" y="344" fill="#9aa4b2" font-size="11">Source mockup from pass 72 code values, not a live Studio Play frame. Verify in Play on TahaLaptop. TEST ONLY.</text>
</svg>''',encoding='utf-8')
    (d/'note.md').write_text(f'# {title}\n\n**What to look for:** {sub}\n\n**Looks right or off:** {note}\n\nSource mockup drawn from the pass 72 code values. Not a live Studio Play frame; confirm in Play on TahaLaptop.\n',encoding='utf-8')
    rows.append((slug,title,note))
def text(x,y,t,fill='#9aa4b2',size=13,w='400'):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{w}">{t}</text>'
def body_pick(cx,cy,gx,gy,dx,dy,label,col='#c9a56b'):
    # torso block and pickaxe line from grip along head direction
    out=f'<rect x="{cx-26}" y="{cy-30}" width="52" height="60" rx="8" fill="#2b3442" stroke="#4a5a70"/>'
    out+=f'<circle cx="{cx}" cy="{cy-48}" r="14" fill="#2b3442" stroke="#4a5a70"/>'
    out+=text(cx-70,cy+62,label,'#dbe3ec',13,'700')
    hx=cx+gx*46; hy=cy-gy*46+30
    tx=hx+dx*150; ty=hy-dy*150
    out+=f'<line x1="{hx}" y1="{hy}" x2="{tx}" y2="{ty}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
    out+=f'<path d="M{tx-22} {ty-4} Q{tx} {ty-26} {tx+22} {ty-4}" stroke="#e8ecef" stroke-width="8" fill="none" stroke-linecap="round"/>'
    out+=f'<circle cx="{hx}" cy="{hy}" r="5" fill="#ffd27a"/>'
    return out
def slash_panel(cx,cy,label,view):
    out=f'<rect x="{cx-130}" y="{cy-120}" width="260" height="250" rx="10" fill="#1c2430" stroke="#344356"/>'
    out+=text(cx-118,cy-96,label,'#ffd27a',14,'700')
    if view=='front':
        out+='<rect x="%d" y="%d" width="44" height="76" rx="8" fill="#2b3442" stroke="#4a5a70"/>'%(cx-22,cy-20)
        out+=text(cx-42,cy+78,'front view','#9aa4b2',12)
    elif view=='side':
        out+='<rect x="%d" y="%d" width="30" height="76" rx="8" fill="#2b3442" stroke="#4a5a70"/>'%(cx-15,cy-20)
        out+=text(cx-42,cy+78,'side view','#9aa4b2',12)
    else:
        out+='<rect x="%d" y="%d" width="44" height="76" rx="8" fill="#2b3442" stroke="#4a5a70" transform="skewY(-14)"/>'%(cx-22,cy-16)
        out+=text(cx-70,cy+78,'three-quarter view','#9aa4b2',12)
    # vertical C arc: right side of body, top to bottom, white core with hot rim segments
    pts=[]
    for i in range(13):
        a=math.radians(-62+124*i/12)
        pts.append((cx+74*math.cos(a), cy-8-82*math.sin(a)))
    for i in range(12):
        x1,y1=pts[i]; x2,y2=pts[i+1]
        out+=f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fffdf6" stroke-width="{14 if 3<=i<=8 else 9}" stroke-linecap="round" opacity="0.95"/>'
        if 3<=i<=8:
            out+=f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>'
    out+=f'<path d="M{pts[-1][0]:.1f} {pts[-1][1]:.1f} l-8 14 l14 -5 z" fill="#fffdf6"/>'
    out+=text(cx-114,cy+104,'top -> bottom sweep, white core 0.55, base white 0.82','#9aa4b2',11)
    return out
def status(x,y,t,fill='#7fe0a0'): return text(x,y,t,fill,12,'600')
# summary frames
b=body_pick(190,170,0.9,-0.4,-0.9,-0.15,'BEFORE: grip (1.5, 0.5, -1.32), reach 1.4115, shaft (0, 0.385, 0.923)', '#8a7a5c')
b+=body_pick(660,170,0.9,-0.2,0.12,0.78,'AFTER: grip (1.42, 0.32, -0.58), reach 0.78, shaft (0.08, 0.62, 0.78)', '#c9a56b')
b+=text(410,100,'hand stays near the right shoulder front; pickaxe leans back over the shoulder','#dbe3ec',12)
b+=text(410,124,'old: shaft near vertical, held out front; new: head up and behind, rest tilt 6 / yaw -4 / roll -8','#9aa4b2',12)
svg('idle-before-after','Idle rest on the shoulder: before vs after','Numbers: old grip (1.5, 0.5, -1.32), arm reach 1.4115, head dir (0, 0.55, 1.32); new grip (1.42, 0.32, -0.58), reach 0.78, head dir (0.08, 0.62, 0.78), rest tilt 6 yaw -4 roll -8.',b,'Looks right in the source mockup: the new shaft crosses the shoulder and the head ends up above and behind (head Y +2.13, Z +1.69 rel shoulder pivot). Confirm live in Play.')
b=text(20,90,'Idle: shoulder rest sits on the right shoulder, handle by the front of the chest, head up and behind, not twisted.','#dbe3ec',13)
b+=text(20,115,'Rest angles fixed in PickaxeCarry: REST_TILT_DEG 6, REST_YAW_DEG -4, REST_ROLL_DEG -8, each clamped +/-15.','#9aa4b2',13)
b+=slash_panel(170,210,'White arc','front')+slash_panel(490,210,'White arc','side')+slash_panel(810,210,'White arc','3q')
b=text(20,90,'Slash: one vertical white downward arc travels top to bottom, reads from front, side and three-quarter views.','#dbe3ec',13)
b+=text(20,115,'slashVertical 1, slashVerticalSpan 0.92, slashWhite 0.82, slashWhiteCore 0.55, slashWhiteRim 0.12; one arc per swing, existing 7 segments.','#9aa4b2',13)
b+=slash_panel(170,210,'Front view','front')+slash_panel(490,210,'Side view','side')+slash_panel(810,210,'Three-quarter view','3q')
svg('slash-front-side-three-quarter','Slash from 3 angles: vertical white downward arc','Look for a tall white C-shaped arc on the right of the character, running from top to bottom, bright white core and rim; head and rim stay white.',b,'Looks right in the source mockup: arc plane faces the camera so the vertical crescent reads from all three angles. Confirm live in Play.')
b=text(20,95,'First hit: star 0.9 x (1 + 0.15 pop + 0.20 first) = 1.215, pure white core mix +0.25, bar mix white 0.50, hold 0.045 s.','#dbe3ec',13)
b+=text(20,120,'Follow-up hit: star 0.9 x (1 + 0.15 pop + 0.10 follow) = 1.125, same white flash and short hold, smaller burst.','#9aa4b2',13)
for cx,lab,size in ((240,'FIRST HIT',1.215),(740,'FOLLOW-UP HIT',1.125)):
    b+=f'<rect x="{cx-120}" y="150" width="240" height="170" rx="10" fill="#1c2430" stroke="#344356"/>'
    b+=text(cx-100,176,lab,'#ffd27a',14,'700')
    b+=f'<rect x="{cx-22}" y="200" width="44" height="70" rx="8" fill="#2b3442" stroke="#4a5a70"/>'
    r=30*size
    b+=f'<line x1="{cx-r}" y1="{215-r}" x2="{cx+r}" y2="{215+r}" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>'
    b+=f'<line x1="{cx-r}" y1="{215+r}" x2="{cx+r}" y2="{215-r}" stroke="#fff4dd" stroke-width="6" stroke-linecap="round"/>'
    b+=f'<circle cx="{cx}" cy="215" r="{8*size:.1f}" fill="#ffffff"/>'
    b+=text(cx-96,300,f'size x{size:.3f}, hold 0.045 s, bar white 0.50','#9aa4b2',12)
svg('impact-first-vs-follow','Impact pop, white flash and short hold: first hit vs follow-up','Look for a crisp world-space star pop, bright white core and bar, a 0.045 s hold before fade, larger on the first hit and smaller on follow-ups.',b,'Looks right in the source mockup: first hit reads bigger and follow-ups stay snappy. Confirm live in Play.')
b=text(20,95,'Carry offsets are capped after the full feel pose: side +/-0.12, back +/-0.12. Walk, run, jump and land keep the same shoulder rest.','#dbe3ec',13)
rowsx=[('Idle','lift breath 0.012, side/back 0.12 cap'),('Walk','bob 0.035, sway 0.028, capped'),('Run','bob 0.055, lean 0.06, capped'),('Jump','tuck 0.10 down, head up 0.08, capped'),('Land','settle side 0.008, capped')]
for i,(a,t) in enumerate(rowsx):
    y=130+i*36
    b+=f'<rect x="20" y="{y}" width="900" height="28" rx="6" fill="#1c2430" stroke="#344356"/>'
    b+=text(36,y+19,a,'#ffd27a',13,'700')+text(150,y+19,t,'#dbe3ec',12)
svg('overall-walk-run-jump-land','Overall look: walk, run, jump and land carry bounds','Look for the pickaxe staying on the right shoulder through walk bob, run bounce/lean, jump tuck and landing settle; side and back offsets never pass +/-0.12.',b,'Looks right in the source mockup: offsets stay bounded so the pickaxe cannot swing off the shoulder. Confirm live in Play.')
for i,(slug,title) in enumerate([(r[0],r[1]) for r in rows]):
    pass
summary=list(rows)
# round frames
rf=[('r01-idle-grip','Idle grip and arm near shoulder','New grip (1.42, 0.32, -0.58) and arm reach 0.78 replace (1.5, 0.5, -1.32) and 1.4115; fallback paths match.','Looks right in the source mockup: hand sits near the right chest, not held far out front. Confirm in Play.'),
('r02-idle-head-dir','Idle head up and behind','Head direction (0.08, 0.62, 0.78) replaces (0, 0.55, 1.32); head ends above and behind the right shoulder.','Looks right in the source mockup: shaft leans back over the shoulder, head clears the head block (x > 1). Confirm in Play.'),
('r03-idle-rest-angles','Idle rest tilt, yaw and roll','REST_TILT_DEG 6, REST_YAW_DEG -4, REST_ROLL_DEG -8 clamp +/-15 and rotate the handle matrix once, before c1.','Looks right in the source mockup: small fixed angles keep the pick face outward, not twisted. Confirm in Play.'),
('r04-carry-caps','Carry side and back caps plus ready print','feelPose clamps side to +/-0.12 and back to +/-0.12 after all walk, run, jump and land offsets; pass 72 ready print added.','Looks right in the source mockup: the pickaxe stays on the shoulder through every gait. Confirm in Play.'),
('r05-slash-vertical','Slash vertical branch','In vertical mode radial uses (cos, sin) and the segment turns theta + 90 degrees, so the arc runs bottom to top on the right side, read top to bottom as a downward swing.','Looks right in the source mockup: crescent is tall and vertical, not a flat horizontal bowl. Confirm in Play.'),
('r06-slash-white-base','Slash white base colour','slashWhite 0.82 mixes safeColour toward pure white before any stage or hot colour mixing.','Looks right in the source mockup: arc base is bright white, not tier tinted. Confirm in Play.'),
('r07-slash-white-core','Slash white core','slashWhiteCore 0.55 mixes the centre band toward pure white after the warm core mix.','Looks right in the source mockup: centre line is bright clean white. Confirm in Play.'),
('r08-slash-white-rim','Slash white rim','slashWhiteRim 0.12 adds to rimWhite before the rim lerp, capped at 0.6.','Looks right in the source mockup: outer edge stays crisp and white. Confirm in Play.'),
('r09-slash-vertical-span','Slash vertical span','slashVerticalSpan 0.92 scales the span in vertical mode only, keeping a tall clean crescent.','Looks right in the source mockup: arc is slightly narrower and tall. Confirm in Play.'),
('r10-impact-pop','Impact crisp star pop, first vs follow','impactPopBoost 0.15 plus impactFirstPop 0.20 or impactFollowPop 0.10; star size 1.215 first hit vs 1.125 follow-up.','Looks right in the source mockup: first hit pops larger, follow-ups stay crisp and smaller. Confirm in Play.'),
('r11-impact-white','Impact white star core and hit bar','impactStarWhite 0.25 extra pure white on the star core; impactBarWhite 0.50 mixes the hit bar toward white.','Looks right in the source mockup: hit flash reads white at the hit point. Confirm in Play.'),
('r12-impact-hold','Impact short hold and ready print','impactStarHold 0.045 holds the star at full size before the fade tween, cleanup delayed by the same hold; pass 72 ready print added.','Looks right in the source mockup: crisp pop holds about 2-3 frames for a hit-stop feel. Confirm in Play.')]
for i,(slug,title,sub,note) in enumerate(rf,1):
    b=text(20,96,f'Round {i:02d} code change: {sub}','#dbe3ec',13)
    b+=status(20,126,'Pass 72 test: failed first, passes after patch; BETA and map copies byte-identical.')
    if i<=4:
        b+=body_pick(250,220,0.9,-0.4,-0.9,-0.15,'before', '#8a7a5c')+body_pick(720,220,0.9,-0.2,0.12,0.78,'after','#c9a56b')
    elif i<=9:
        b+=slash_panel(230,210,'before: flat arch','front')+slash_panel(730,210,'after: vertical white','3q')
    else:
        for cx,lab,size in ((250,'first',1.215),(730,'follow',1.125)):
            b+=f'<rect x="{cx-110}" y="150" width="220" height="160" rx="10" fill="#1c2430" stroke="#344356"/>'
            b+=text(cx-90,176,lab,'#ffd27a',14,'700')
            r=26*size
            b+=f'<line x1="{cx-r}" y1="{205-r}" x2="{cx+r}" y2="{205+r}" stroke="#ffffff" stroke-width="6"/><line x1="{cx-r}" y1="{205+r}" x2="{cx+r}" y2="{205-r}" stroke="#fff4dd" stroke-width="6"/>'
    svg(slug,title,sub,b,note)
out=['# Pickaxe feel pass 72 proof frames','',
'All frames are source-based SVG mockups drawn from the pass 72 code values, not live Studio Play captures. Live look is owed on TahaLaptop. TEST ONLY, no save, no publish.','']
for slug,title,note in summary+[r[:3] for r in []]:
    pass
allrows = [('idle-before-after','Idle rest on the shoulder: before vs after'),('slash-front-side-three-quarter','Slash from 3 angles: vertical white downward arc'),('impact-first-vs-follow','Impact pop, white flash and short hold: first hit vs follow-up'),('overall-walk-run-jump-land','Overall look: walk, run, jump and land carry bounds')]+[(r[0],r[1]) for r in rf]
for slug,title in allrows:
    out.append(f'- **{title}** - `frames/{slug}/frame.svg` + `note.md`')
out+=['','Idle before/after numbers: grip (1.5, 0.5, -1.32) -> (1.42, 0.32, -0.58); arm reach 1.4115 -> 0.78; head dir (0, 0.55, 1.32) -> (0.08, 0.62, 0.78); new rest tilt 6, yaw -4, roll -8.','Slash: vertical, white base 0.82, core 0.55, rim 0.12, vertical span 0.92, one arc per swing, existing 7 segments, no new parts.','Impact: star pop boost 0.15 + first 0.20 / follow 0.10; white core +0.25; bar white 0.50; hold 0.045 s.','Overall: side and back carry offsets capped at +/-0.12 through idle, walk, run, jump and land.']
Path('captures/pickaxe-feel-pass72/NOTES.md').write_text('\n'.join(out)+'\n',encoding='utf-8')
look='''# Pass 72 look check

Checked against `docs/PICKAXE-SHAPE.md`, Master direction and lane rules.

- **Idle pose:** now rests on the right shoulder with the head up and behind, hand near the shoulder front, fixed rest tilt/yaw/roll. Looks right in source; live Play check owed.
- **Overall:** walk, run, jump and land stay on the shoulder under the new side/back caps. Nothing else in PickaxeCarry looks off in the pose math; live check owed for bounce and landing settle.
- **Slash:** one vertical white downward arc readable from front, side and three-quarter views; bright white core and rim; no Trail/Aura/Attachment/new parts. Looks right in source; live check owed.
- **Impact:** crisp pop, white star core and bar, 0.045 s hold, first hit larger than follow-up. Looks right in source; live check owed.
- **Still weird:** frames are source mockups, not live Studio Play; shared CC0 tier silhouette, flat Slate on obsidian/uranium and thin 0.285 stud CC0 edge remain content flags outside effect scripts. Main BETA map mine untouched.
'''
Path('captures/pickaxe-feel-pass72/LOOK-CHECK.md').write_text(look,encoding='utf-8')
Path('captures/pickaxe-feel-pass72/look-check.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="220"><rect width="900" height="220" fill="#151a22"/><text x="20" y="34" fill="#f2f5f8" font-size="20" font-weight="700">Pass 72 look check: idle, overall, slash, impact</text><text x="20" y="70" fill="#7fe0a0" font-size="14">Idle: shoulder rest, head up and behind, rest tilt 6 / yaw -4 / roll -8</text><text x="20" y="98" fill="#7fe0a0" font-size="14">Overall: walk/run/jump/land offsets capped +/-0.12 side and back</text><text x="20" y="126" fill="#7fe0a0" font-size="14">Slash: one vertical white downward arc, front/side/three-quarter</text><text x="20" y="154" fill="#7fe0a0" font-size="14">Impact: crisp pop, white flash, 0.045 s hold, first vs follow burst</text><text x="20" y="190" fill="#ffd27a" font-size="12">Source mockup checks; live Play look owed on TahaLaptop, no save/publish.</text></svg>',encoding='utf-8')
print('frames',len(rows))
