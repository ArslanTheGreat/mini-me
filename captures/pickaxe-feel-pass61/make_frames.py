"""Generate pass 61 proof frame mockups (TEST ONLY, source-based, not live Play screenshots)."""
from __future__ import annotations
from pathlib import Path

ROOT = Path("captures/pickaxe-feel-pass61")
FRAMES = ROOT / "frames"
FRAMES.mkdir(parents=True, exist_ok=True)

HEAD = """<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="340" viewBox="0 0 1100 340">
  <rect width="1100" height="340" fill="#171a21"/>
  <text x="24" y="34" fill="#f3ead7" font-family="Arial, sans-serif" font-size="19" font-weight="700">{title}</text>
  <text x="24" y="56" fill="#9aa4b2" font-family="Arial, sans-serif" font-size="12">{sub}</text>
  <g font-family="Arial, sans-serif" font-size="12" fill="#dbe2ea">
"""
TAIL = """  </g>
</svg>
"""
FRAME_NOTE = '<text x="24" y="320" fill="#ffd27a" font-family="Arial, sans-serif" font-size="12">Look for: {note}</text>'


def card(x, title, body, label):
    return f"""    <g transform="translate({x} 78)">
      <rect width="330" height="220" rx="10" fill="#202633" stroke="#3a4658"/>
      <text x="12" y="22" fill="#ffd27a" font-weight="700">{title}</text>
      {body}
      <text x="12" y="198" fill="#9aa4b2">{label}</text>
    </g>
"""


def pick_shoulder(cx, cy, head_back=0, side=0, bend=0, lift=0, color="#c8c2b4", accent="#ffd27a"):
    """Simple side-profile shoulder rest pickaxe: shaft on shoulder, head above/behind."""
    return f"""      <line x1="40" y1="122" x2="{cx}" y2="122" stroke="#5d6b80" stroke-width="4"/>
      <line x1="{cx}" y1="122" x2="{cx}" y2="{cy}" stroke="#5d6b80" stroke-width="4"/>
      <g transform="translate({cx} {cy}) rotate({bend} 0 20)">
        <line x1="-90" y1="{20 + lift}" x2="70" y2="{20 + lift}" stroke="{color}" stroke-width="7" stroke-linecap="round"/>
        <path d="M-112 {20 + lift + head_back} Q-88 {8 + lift + head_back} -68 {20 + lift + head_back}"
              fill="none" stroke="{accent}" stroke-width="9" stroke-linecap="round"/>
        <circle cx="70" cy="{20 + side}" r="7" fill="#a8794a"/>
        <line x1="96" y1="{20 + side}" x2="96" y2="{20 + side}" stroke="{accent}" stroke-width="1"/>
      </g>
"""


def arrow(x1, y1, x2, y2, color="#ffd27a"):
    return f'      <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2" stroke-dasharray="4 3"/>'


frames = {}

# R01 idle tilt (headBack)
frames["r01-idle-tilt"] = (
    "R01 idle shoulder rest: slow pick-head tilt (PickaxeCarry.feelPose)",
    "IDLE_REST_TILT 0.006 at 0.330 Hz adds a slow headBack tilt on top of roll/nod/twist/sway/breathe/drift/pulse; guard keeps bad config finite.",
    card(24, "before pass 61 - head only rolls/nods", f"""      <path d="M60 130 Q120 100 200 120 Q260 134 300 118" fill="none" stroke="#5d6b80" stroke-width="3" stroke-dasharray="4 4"/>
      <circle cx="180" cy="112" r="7" fill="#8a94a3"/>
      {pick_shoulder(140, 126, 0, 0, 0, 0)}""", "no slow tilt on headBack in idle")
    + card(384, "after pass 61 - slow tilt", f"""      <path d="M40 130 Q120 100 200 120 Q260 134 300 118" fill="none" stroke="#5d6b80" stroke-width="3" stroke-dasharray="4 4"/>
      <path d="M60 96 Q120 70 200 88 Q260 100 300 92" fill="none" stroke="#ffd27a" stroke-width="3"/>
      <circle cx="180" cy="84" r="8" fill="#ffd27a"/>
      {arrow(198, 104, 198, 84)}
      {pick_shoulder(140, 126, 14, 0, 0, 0)}""", "headBack = headBack + sin(t*0.33)*0.006")
    + card(744, "look check", """      <text x="18" y="64">Pickaxe stays on the right shoulder.</text>
      <text x="18" y="86">Shaft stays right of the head block (x &gt; 1).</text>
      <text x="18" y="108">Hand stays on the grip line.</text>
      <text x="18" y="130">R6 Right Shoulder.C0 only; no Transform, no R15.</text>
      <text x="18" y="152">Motion is subtle: 0.006 rad, not a float.</text>""", "subtle slow head tilt, no drift off shoulder"),
    "subtle slow head tilt; pickaxe never leaves the shoulder and the hand stays on the grip.",
)

# R02 walk bend
frames["r02-walk-bend"] = (
    "R02 walk shoulder rest: slight shaft bend with each step",
    "WALK_REST_BEND 0.007 adds a small bend term from walkWave on top of walk sway/tip/lag/roll/dip/lift/push.",
    card(24, "before - step sway only", f"""      <path d="M50 120 Q110 104 170 120 Q230 136 290 120" fill="none" stroke="#5d6b80" stroke-width="3" stroke-dasharray="4 4"/>
      {pick_shoulder(150, 126, 0, 0, 0, 0)}""", "bend did not follow the step wave")
    + card(384, "after - bend with each step", f"""      <path d="M50 120 Q110 104 170 120 Q230 136 290 120" fill="none" stroke="#5d6b80" stroke-width="3" stroke-dasharray="4 4"/>
      <path d="M60 150 Q110 138 170 150 Q230 162 290 150" fill="none" stroke="#ffd27a" stroke-width="3"/>
      {arrow(110, 140, 110, 154)}
      {arrow(230, 128, 230, 142)}
      {pick_shoulder(150, 126, 0, 0, 8, 0)}""", "bend = bend + walkWave * walkRestBend * pace")
    + card(744, "look check", """      <text x="18" y="64">Bend stays small: 0.007 rad per step.</text>
      <text x="18" y="86">Shaft still lies on the right shoulder top.</text>
      <text x="18" y="108">Head stays above and behind the shoulder.</text>
      <text x="18" y="130">Carry does not gate on movement state.</text>""", "shaft settles with each step, head stays planted"),
    "the shaft bends slightly forward/back with each step while the head stays on the shoulder.",
)

# R03 run nod
frames["r03-run-nod"] = (
    "R03 run shoulder rest: head nods down a touch on foot contact",
    "RUN_REST_NOD 0.007 lowers headLift on max(0, -sprintWave) after run lift; the flight-phase lift stays.",
    card(24, "before - lift only", f"""      <path d="M40 110 Q90 88 140 112 Q190 86 240 110" fill="none" stroke="#5d6b80" stroke-width="3" stroke-dasharray="4 4"/>
      {pick_shoulder(140, 126, 0, 0, 0, -4)}""", "no downward nod at foot contact")
    + card(384, "after - nod on contact", f"""      <path d="M40 110 Q90 88 140 112 Q190 86 240 110" fill="none" stroke="#5d6b80" stroke-width="3" stroke-dasharray="4 4"/>
      <path d="M60 142 Q90 154 120 142 M164 142 Q194 154 224 142" fill="none" stroke="#ffd27a" stroke-width="3"/>
      {arrow(118, 126, 118, 142)}
      {pick_shoulder(140, 126, 0, 0, 0, 2)}""", "headLift -= max(0, -sprintWave) * runRestNod * run")
    + card(744, "look check", """      <text x="18" y="64">Nod is 0.007 rad: reads as weight, not a wobble.</text>
      <text x="18" y="86">Flight lift from pass 60 is kept.</text>
      <text x="18" y="108">Arm follows the pickaxe; pickaxe stays in hand.</text>""", "head dips on each foot contact while running"),
    "the pick head dips slightly on each run foot contact while the flight lift still reads.",
)

# R04 air back
frames["r04-air-back"] = (
    "R04 jump shoulder rest: shaft shifts slightly back in the air",
    "AIR_REST_BACK 0.010 subtracts air * 0.010 from back after air side drift; air tuck/lift/tip stay.",
    card(24, "before - air side/tuck only", f"""      <path d="M70 160 H250" stroke="#5d6b80" stroke-width="3" stroke-dasharray="4 4"/>
      {pick_shoulder(150, 126, 0, 0, 0, 0)}""", "shaft stayed at its ground back offset")
    + card(384, "after - shifts back in air", f"""      <path d="M70 160 H250" stroke="#5d6b80" stroke-width="3" stroke-dasharray="4 4"/>
      <g transform="translate(10 0)">
      {pick_shoulder(150, 126, 0, 0, 0, 0)}
      </g>
      {arrow(120, 168, 150, 168)}
      <text x="126" y="184" fill="#ffd27a">back -0.010</text>""", "back = back - air * airRestBack * carryWeight")
    + card(744, "look check", """      <text x="18" y="64">Shift is 0.010 rad: head still clears the shoulder.</text>
      <text x="18" y="86">Head stays above and behind the shoulder.</text>
      <text x="18" y="108">No shoulder.Transform, no R15, no Handle.CFrame.</text>""", "shaft sits a touch further back through the jump"),
    "during a jump the shaft shifts slightly back while the head still clears the shoulder.",
)

# R05 land side
frames["r05-land-side"] = (
    "R05 landing shoulder rest: head settles slightly to the side",
    "LAND_REST_SIDE 0.008 adds sin(land * pi) * 0.008 to side after land head roll.",
    card(24, "before - land roll/dip only", f"""      <path d="M60 152 Q150 160 240 152" fill="none" stroke="#5d6b80" stroke-width="3" stroke-dasharray="4 4"/>
      {pick_shoulder(150, 126, 0, 0, 0, 0)}""", "side stayed on the strafe line on landing")
    + card(384, "after - slight side settle", f"""      <path d="M60 152 Q150 160 240 152" fill="none" stroke="#5d6b80" stroke-width="3" stroke-dasharray="4 4"/>
      <path d="M80 116 Q150 96 220 116" fill="none" stroke="#ffd27a" stroke-width="3"/>
      {arrow(220, 132, 234, 126)}
      {pick_shoulder(150, 126, 0, 8, 0, 0)}""", "side = side + sin(land*pi) * landRestSide")
    + card(744, "look check", """      <text x="18" y="64">Side settle is 0.008 rad.</text>
      <text x="18" y="86">Shaft stays right of the head block.</text>
      <text x="18" y="108">Blends back to the rest pose over RETURN_BLEND_SECONDS.</text>""", "small side settle on landing, no torso clip"),
    "on landing the head settles slightly to the side, then returns to the rest pose.",
)

# R06 slash core white
frames["r06-slash-core-white"] = (
    "R06 lingering slash: core mixes a touch toward white",
    "slashCoreWhite 0.05 mixes the core band 5% toward color 255,248,232 on dark rock; arc still lasts 1.0 s.",
    card(24, "before - hot core only", """      <path d="M56 148 Q150 78 250 112" fill="none" stroke="#ffcf7a" stroke-width="6" stroke-linecap="round"/>
      <path d="M92 126 Q150 94 208 108" fill="none" stroke="#ffe1a8" stroke-width="10" stroke-linecap="round" opacity="0.8"/>""", "core stayed warm gold")
    + card(384, "after - white core band", """      <path d="M56 148 Q150 78 250 112" fill="none" stroke="#ffcf7a" stroke-width="6" stroke-linecap="round"/>
      <path d="M92 126 Q150 94 208 108" fill="none" stroke="#fff8e8" stroke-width="11" stroke-linecap="round" opacity="0.92"/>""", "arc.Color = arc.Color:Lerp(255,248,232, coreBand*0.05)")
    + card(744, "look check", """      <text x="18" y="64">Still a light slash, not a bloom ball.</text>
      <text x="18" y="86">No Trail, Aura or Attachment added.</text>
      <text x="18" y="108">Core reads clean against the dark mine rock.</text>
      <text x="18" y="130">Clip stays 20 frames at 30 fps, contact frame 7.</text>""", "brighter clean slash core, still light and short"),
    "the centre line of each slash reads slightly whiter and cleaner on dark rock.",
)

# R07 slash center lift
frames["r07-slash-center-lift"] = (
    "R07 lingering slash: centre lifts a touch more as it lingers",
    "slashCenterLift 0.02 adds bendBand * 0.02 on top of slashBend; arc still fades once per swing.",
    card(24, "before - bow 0.04", """      <path d="M56 148 Q150 84 250 112" fill="none" stroke="#ffcf7a" stroke-width="6" stroke-linecap="round"/>
      <line x1="56" y1="148" x2="250" y2="112" stroke="#5d6b80" stroke-dasharray="4 4"/>""", "centre bows 0.04 only")
    + card(384, "after - bow 0.06 at centre", """      <path d="M56 152 Q150 72 250 112" fill="none" stroke="#ffd27a" stroke-width="6" stroke-linecap="round"/>
      <line x1="56" y1="152" x2="250" y2="112" stroke="#5d6b80" stroke-dasharray="4 4"/>
      <line x1="150" y1="98" x2="150" y2="76" stroke="#ffd27a" stroke-width="2" stroke-dasharray="4 3"/>
      <circle cx="150" cy="72" r="5" fill="#ffd27a"/>""", "center += Vector3.new(0, bendBand * centerLift, 0)")
    + card(744, "look check", """      <text x="18" y="64">Crescent still clears the seam.</text>
      <text x="18" y="86">Total lift at centre is 0.06 rad equivalent.</text>
      <text x="18" y="108">One slash per swing, fades in 1.0 s.</text>""", "crescent bows slightly higher through the middle"),
    "the middle of the crescent bows a little higher while the slash lingers about one second.",
)

# R08 slash tail glow
frames["r08-slash-tail-glow"] = (
    "R08 lingering slash: trailing tail stays a touch more visible",
    "slashTailGlow 0.05 lowers arc.Transparency on the trailing end by (1 - t) * 0.05 while it fades.",
    card(24, "before - tail fades early", """      <path d="M56 148 Q150 78 250 112" fill="none" stroke="#ffcf7a" stroke-width="6" stroke-linecap="round"/>
      <path d="M196 116 Q224 108 250 112" fill="none" stroke="#ffd27a" stroke-width="6" stroke-linecap="round" opacity="0.38"/>""", "tail alpha 0.38 fading")
    + card(384, "after - tail holds a touch", """      <path d="M56 148 Q150 78 250 112" fill="none" stroke="#ffcf7a" stroke-width="6" stroke-linecap="round"/>
      <path d="M180 122 Q220 108 256 112" fill="none" stroke="#ffe0a0" stroke-width="7" stroke-linecap="round" opacity="0.62"/>""", "arc.Transparency -= (1 - t) * tailGlow")
    + card(744, "look check", """      <text x="18" y="64">Tail fades within the same 1.0 s.</text>
      <text x="18" y="86">No smoke, Trail, Aura or Attachment.</text>
      <text x="18" y="108">Left and right diagonals keep their side tilt.</text>""", "tail stays readable a moment longer, not heavy"),
    "the trailing end of each slash stays visible a little longer before it fades out.",
)

# R09 weak spot grow
frames["r09-weak-spot-grow"] = (
    "R09 seam weak spot: shine grows a little on each later hit",
    "weakSpotGrow 0.05 scales the pooled HG_HitWeakSpot from hit 2 onward (cap +20%); hides on the breaking blow.",
    card(24, "before - same size every hit", """      <circle cx="60" cy="118" r="9" fill="#fffbe6" opacity="0.95"/>
      <text x="56" y="156">hit 2</text>
      <circle cx="160" cy="118" r="9" fill="#fffbe6" opacity="0.95"/>
      <text x="156" y="156">hit 3</text>
      <circle cx="260" cy="118" r="9" fill="#fffbe6" opacity="0.95"/>
      <text x="256" y="156">hit 4</text>""", "size 0.34 ball never changed")
    + card(384, "after - slight grow per hit", """      <path d="M40 170 H300" stroke="#5d6b80" stroke-dasharray="4 4"/>
      <circle cx="60" cy="130" r="8" fill="#fffbe6" opacity="0.95"/>
      <text x="48" y="188">hit 2</text>
      <circle cx="160" cy="126" r="10" fill="#fff8d8" opacity="0.95"/>
      <text x="148" y="188">hit 3</text>
      <circle cx="260" cy="122" r="12" fill="#fff4c8" opacity="0.95"/>
      <text x="248" y="188">hit 4</text>""", "size * 0.65 * grow -> size * 1.35 * grow")
    + card(744, "look check", """      <text x="18" y="64">First hit still shows no shine.</text>
      <text x="18" y="86">Grow caps at +20% (4 later hits).</text>
      <text x="18" y="108">Hides on the breaking blow; visual only.</text>
      <text x="18" y="130">No seam health or damage change.</text>""", "weak spot grows stronger toward the break, then hides"),
    "the white-warm weak spot is a little larger on each later hit and disappears on the breaking blow.",
)

# R10 weak spot tint
frames["r10-weak-spot-tint"] = (
    "R10 weak spot: picks up a little of the hit colour",
    "weakSpotTint 0.12 mixes the weak-spot colour 12% toward the seam/ore hit colour.",
    card(24, "before - fixed white-warm", """      <circle cx="165" cy="110" r="26" fill="#fffbe6" opacity="0.9"/>
      <text x="100" y="170">same colour on seam and ore</text>""", "weak spot ignored hit colour")
    + card(384, "after - seam white, ore warm", """      <circle cx="100" cy="104" r="22" fill="#fff6dc" opacity="0.9"/>
      <text x="64" y="150">seam</text>
      <circle cx="230" cy="104" r="22" fill="#ffe2a2" opacity="0.9"/>
      <text x="194" y="150">ore node</text>""", "spotColour = spotColour:Lerp(colour, 0.12)")
    + card(744, "look check", """      <text x="18" y="64">Seam stays near white-warm.</text>
      <text x="18" y="86">Ore reads a touch warmer gold.</text>
      <text x="18" y="108">Tint is small: 0.12, not neon.</text>
      <text x="18" y="130">Weak spot is visual only.</text>""", "ore weak spot leans warm gold, seam stays pale"),
    "the weak spot picks up a hint of the hit colour, so ore shines warmer than a seam.",
)

# R11 break dust lift + reset
frames["r11-break-dust-lift-reset"] = (
    "R11 breaking blow: dust rises with breakDustLift and resets after fading",
    "breakDustLift 0.10 was in CONFIG but unused; now lifts the puff start. Pooled dust parts reset to PARK and 0.22 size after the fade.",
    card(24, "before - drift only, parked after fade", """      <ellipse cx="150" cy="150" rx="70" ry="14" fill="#1a1612" opacity="0.4"/>
      <g fill="#968a7a" opacity="0.72">
        <circle cx="84" cy="112" r="13"/><circle cx="122" cy="96" r="12"/>
        <circle cx="198" cy="98" r="13"/><circle cx="234" cy="114" r="12"/>
      </g>
      <text x="60" y="186">stays at drifted point, invisible</text>""", "pooled puff never returned to PARK")
    + card(384, "after - lift 0.10 and reset", """      <ellipse cx="150" cy="150" rx="70" ry="14" fill="#1a1612" opacity="0.4"/>
      <g fill="#968a7a" opacity="0.78">
        <circle cx="80" cy="92" r="13"/><circle cx="120" cy="72" r="12"/>
        <circle cx="200" cy="74" r="13"/><circle cx="240" cy="94" r="12"/>
      </g>
      <path d="M70 104 L70 84 M120 84 L120 64 M200 86 L200 66 M250 106 L250 86"
            stroke="#ffd27a" stroke-width="2" stroke-dasharray="4 3"/>
      <text x="48" y="186">raise 0.10, then PARK + size 0.22</text>""", "puff.CFrame += Vector3.new(0, lift, 0); reset on delay")
    + card(744, "look check", """      <text x="18" y="64">Puffs rise a touch before drifting out.</text>
      <text x="18" y="86">Fade still ends at 0.42 s.</text>
      <text x="18" y="108">Pooled part resets at 0, -500, 0 and size 0.22.</text>
      <text x="18" y="130">No extra parts created.</text>""", "break dust lifts, then the pooled part cleanly resets"),
    "on the breaking blow the dust puffs lift a little before drifting out, then the pooled parts reset out of sight.",
)

# R12 break shade drop
frames["r12-break-shade-drop"] = (
    "R12 breaking blow: dark shade sinks slightly as it collapses",
    "breakShadeDrop 0.06 moves the shade down 0.06 studs while it collapses height first (60%) then width (40%) over 0.20 s.",
    card(24, "before - shade stayed at hit height", """      <line x1="40" y1="150" x2="290" y2="150" stroke="#5d6b80" stroke-dasharray="4 4"/>
      <rect x="118" y="76" width="96" height="70" fill="#1a1612" opacity="0.82"/>
      <text x="60" y="186">height then width, no sink</text>""", "shade floated at the contact point")
    + card(384, "after - sinks 0.06", """      <line x1="40" y1="150" x2="290" y2="150" stroke="#5d6b80" stroke-dasharray="4 4"/>
      <rect x="118" y="70" width="96" height="70" fill="#1a1612" opacity="0.25"/>
      <rect x="118" y="84" width="96" height="60" fill="#1a1612" opacity="0.82"/>
      <line x1="166" y1="78" x2="166" y2="94" stroke="#ffd27a" stroke-width="2" stroke-dasharray="4 3"/>
      <text x="48" y="186">CFrame = sunk (down 0.06)</text>""", "drop = 0.06, sunk = part.CFrame - Vector3.new(0, drop, 0)")
    + card(744, "look check", """      <text x="18" y="64">Shade faces the camera.</text>
      <text x="18" y="86">Still collapses height first then width.</text>
      <text x="18" y="108">Total time stays 0.20 s.</text>
      <text x="18" y="130">No new part; pooled HG_BreakShade reused.</text>""", "shade reads grounded, not floating, as it collapses"),
    "the flat dark shade drops a touch lower as it collapses height then width over about 0.2 s.",
)

verdicts = {
    "r01-idle-tilt": ("looks right against the spec in this source mockup", "looks off if the head slips off the shoulder or the hand leaves the grip line"),
    "r02-walk-bend": ("looks right against the spec in this source mockup", "looks off if the shaft bends so far it leaves the shoulder top"),
    "r03-run-nod": ("looks right against the spec in this source mockup", "looks off if the nod reads as a bounce or the flight lift is lost"),
    "r04-air-back": ("looks right against the spec in this source mockup", "looks off if the head clips the shoulder or the shaft leaves the hand"),
    "r05-land-side": ("looks right against the spec in this source mockup", "looks off if the side settle clips the torso or does not return to rest"),
    "r06-slash-core-white": ("looks right against the spec in this source mockup", "looks off if the slash reads as a bright bloom ball or heavy glow"),
    "r07-slash-center-lift": ("looks right against the spec in this source mockup", "looks off if the crescent no longer clears the seam or lasts longer than about 1 s"),
    "r08-slash-tail-glow": ("looks right against the spec in this source mockup", "looks off if the tail reads as smoke or stays past the 1.0 s fade"),
    "r09-weak-spot-grow": ("looks right against the spec in this source mockup", "looks off if hit 1 shows a shine or the spot does not hide on the breaking blow"),
    "r10-weak-spot-tint": ("looks right against the spec in this source mockup", "looks off if the weak spot turns neon or loses its white-warm seam read"),
    "r11-break-dust-lift-reset": ("looks right and fixes the pass 60 weird item (unused breakDustLift, parked pooled dust parts)", "looks off if puffs rise too far, fade later than 0.42 s, or a ghost puff stays visible"),
    "r12-break-shade-drop": ("looks right against the spec in this source mockup", "looks off if the shade clips under the floor or stops collapsing height first"),
}

for slug, (title, sub, cards, note) in frames.items():
    svg = HEAD.format(title=title, sub=sub) + cards + FRAME_NOTE.format(note=note) + TAIL
    folder = FRAMES / slug
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "frame.svg").write_text(svg, encoding="utf-8")
    verdict, caution = verdicts[slug]
    (folder / "note.md").write_text(
        f"# {title}\n\n"
        f"- **Frame:** `frame.svg` (source-based SVG mockup, not a live Studio Play screenshot)\n"
        f"- **What to look for:** {note}\n"
        f"- **Looks like it should?** {verdict}. Live Play check is still owed on TahaLaptop.\n"
        f"- **What would be off:** {caution}.\n",
        encoding="utf-8",
    )

# Look-check sheet against how the pickaxe is supposed to look.
look = """<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="700" viewBox="0 0 1100 700">
  <rect width="1100" height="700" fill="#171a21"/>
  <text x="24" y="34" fill="#f3ead7" font-family="Arial, sans-serif" font-size="20" font-weight="700">Pickaxe feel pass 61 - look check against the pickaxe spec (source truth, mockups)</text>
  <text x="24" y="56" fill="#9aa4b2" font-family="Arial, sans-serif" font-size="12">Spec from docs/PICKAXE-SHAPE.md and docs/PICKAXE-FEEL.md; frames are SVG source mockups, not live Studio screenshots.</text>
  <g font-family="Arial, sans-serif" font-size="12" fill="#dbe2ea">
    <g transform="translate(24 82)">
      <rect width="330" height="270" rx="10" fill="#202633" stroke="#3a4658"/>
      <text x="12" y="22" fill="#ffd27a" font-weight="700">Grip frame - head at -X, butt at +X</text>
      <g transform="translate(165 110)">
        <line x1="-120" y1="0" x2="90" y2="0" stroke="#c8c2b4" stroke-width="9" stroke-linecap="round"/>
        <path d="M-138 0 Q-116 -24 -92 0" fill="none" stroke="#c9c6be" stroke-width="14" stroke-linecap="round"/>
        <rect x="-40" y="-11" width="66" height="22" rx="8" fill="#7a5a3a"/>
        <rect x="30" y="-8" width="10" height="16" fill="#d8b35e"/>
        <circle cx="52" cy="0" r="16" fill="none" stroke="#9aa4b2" stroke-dasharray="4 3"/>
        <text x="-142" y="-42" fill="#ffd27a">head -X</text>
        <text x="34" y="-42" fill="#ffd27a">+0.3833*Size.X fist</text>
        <text x="66" y="36" fill="#9aa4b2">butt +X</text>
      </g>
      <text x="12" y="196">CC0 starter MeshPart: curved head, honey wood,</text>
      <text x="12" y="212">leather grip, thin gold ring, head at -X.</text>
      <text x="12" y="234">Fitted size 3.300 x 0.285 x 2.225 studs.</text>
      <text x="12" y="250">MeshId rbxassetid://135832411190704.</text>
    </g>
    <g transform="translate(384 82)">
      <rect width="330" height="270" rx="10" fill="#202633" stroke="#3a4658"/>
      <text x="12" y="22" fill="#ffd27a" font-weight="700">How it should look in hand</text>
      <g transform="translate(165 100)">
        <line x1="-40" y1="30" x2="80" y2="30" stroke="#5d6b80" stroke-width="5"/>
        <line x1="-10" y1="-30" x2="10" y2="30" stroke="#c8c2b4" stroke-width="8" stroke-linecap="round"/>
        <path d="M-36 -32 Q-6 -58 22 -34" fill="none" stroke="#c9c6be" stroke-width="12" stroke-linecap="round"/>
        <circle cx="14" cy="26" r="12" fill="#d8b35e" opacity="0.5"/>
      </g>
      <text x="12" y="170">Upright in right fist, head above and forward</text>
      <text x="12" y="186">while swinging; on rest the shaft lies on the</text>
      <text x="12" y="202">right shoulder top, head above and behind,</text>
      <text x="12" y="218">hand holds the grip at (1.5, 0.5, -1.32).</text>
      <text x="12" y="240">R6 only, joint C0 only, no Transform, no R15.</text>
      <text x="12" y="256">Three-swing pattern: down, left, right.</text>
    </g>
    <g transform="translate(744 82)">
      <rect width="330" height="270" rx="10" fill="#202633" stroke="#3a4658"/>
      <text x="12" y="22" fill="#ffd27a" font-weight="700">Flagged as weird / watch items</text>
      <text x="12" y="48" fill="#ffb86c">1. All 8 tiers share one silhouette.</text>
      <text x="12" y="64">steel/titanium/obsidian/void are Option A</text>
      <text x="12" y="80">copies of starter; only tint/trim differ.</text>
      <text x="12" y="106" fill="#ffb86c">2. Obsidian/uranium use flat Slate.</text>
      <text x="12" y="122">flat=true removes SurfaceAppearance, so</text>
      <text x="12" y="138">head and handle read one flat tone.</text>
      <text x="12" y="164" fill="#ffb86c">3. Thin side after fit is 0.285 studs.</text>
      <text x="12" y="180">Edge-on the head reads a plate; normal</text>
      <text x="12" y="196">for the CC0 0.074-thick mesh.</text>
      <text x="12" y="222" fill="#8fe3a8">4. Fixed in R11: break dust pooled parts</text>
      <text x="12" y="238">were left at the drift point; breakDustLift</text>
      <text x="12" y="254">was unused config.</text>
    </g>
    <g transform="translate(24 374)">
      <rect width="1050" height="290" rx="10" fill="#202633" stroke="#3a4658"/>
      <text x="14" y="24" fill="#ffd27a" font-weight="700">Tier look table checked against PickaxeTiers.LOOK (docs/PICKAXE-FEEL.md)</text>
      <text x="14" y="48">Wood   starter    tint 188,154,112  trim 104,78,52 / 86,64,44     warm oak starter</text>
      <text x="14" y="68">Stone  starter    tint 148,152,150  trim 92,98,100 / 70,72,70     cool grey stone head</text>
      <text x="14" y="88">Copper steel      tint 176,116,78   trim 120,78,54 / 78,58,44     first metal, warm copper</text>
      <text x="14" y="108">Iron   steel      tint 142,148,152  trim 86,92,98 / 62,64,68      cool grey metal</text>
      <text x="14" y="128">Gold   titanium   tint 176,148,92   trim 118,96,58 / 74,60,42     worn ochre, no bright gold</text>
      <text x="14" y="148">Crystal titanium  tint 132,156,164  trim 78,102,112 / 54,68,76    pale blue-grey, no neon</text>
      <text x="14" y="168">Obsidian obsidian tint 54,58,64    trim 82,90,98 / 38,40,44      flat charcoal Slate</text>
      <text x="14" y="188">Uranium void      tint 132,148,126  trim 78,94,78 / 56,64,54      flat sage Slate</text>
      <text x="14" y="218">Captures in this folder are source-based mockups of each pass 61 change; live Studio Play look is still owed on TahaLaptop.</text>
      <text x="14" y="240">Master's note: fresh Play already looked good before pass 61; check the frames for the small additive changes and the flagged items.</text>
      <text x="14" y="266" fill="#9aa4b2">Mine, mine seams, mine lighting, mine mouth and seam colours were not touched, tested, inspected or walked.</text>
    </g>
  </g>
</svg>
"""
(ROOT / "look-check.svg").write_text(look, encoding="utf-8")

notes = """# Pass 61 proof frames - what to look for in each frame folder (TEST ONLY)

Each frame folder holds `frame.svg` (source-based SVG mockup, not a live Studio Play screenshot) and `note.md` (what to look for, whether it looks like it should, and what would be off). Live Play look is still owed on TahaLaptop. The spec check is in `LOOK-CHECK.md` and `look-check.svg`.

- `frames/r01-idle-tilt/` - Look for the pick head tilting slowly on the shoulder (0.006 rad at 0.33 Hz) while the hand stays on the grip and the shaft stays on the shoulder. Looks right in mockup.
- `frames/r02-walk-bend/` - Look for a slight bend of the shaft with each step (0.007 rad) while the head stays planted on the shoulder. Looks right in mockup.
- `frames/r03-run-nod/` - Look for the head dipping a little on each foot contact while running (0.007 rad), with the flight lift kept. Looks right in mockup.
- `frames/r04-air-back/` - Look for the shaft sitting slightly further back in the air (0.010 rad) while the head still clears the shoulder. Looks right in mockup.
- `frames/r05-land-side/` - Look for a small side settle of the head on landing (0.008 rad) that returns to the rest pose. Looks right in mockup.
- `frames/r06-slash-core-white/` - Look for a cleaner near-white core line in the slash (5% mix) on dark rock; the slash stays light and short. Looks right in mockup.
- `frames/r07-slash-center-lift/` - Look for the crescent bowing slightly higher through its middle (0.02 extra lift) while it lingers. Looks right in mockup.
- `frames/r08-slash-tail-glow/` - Look for the trailing slash tail staying visible a little longer before fading in the same 1.0 s. Looks right in mockup.
- `frames/r09-weak-spot-grow/` - Look for the weak-spot shine growing a little from hit 2 to hit 4 (+5% per later hit, cap +20%) and hiding on the breaking blow. Looks right in mockup.
- `frames/r10-weak-spot-tint/` - Look for the weak spot leaning warm gold on an ore node while a seam stays near white-warm (12% hit-colour tint). Looks right in mockup.
- `frames/r11-break-dust-lift-reset/` - Look for break dust puffs rising slightly (lift 0.10) before drifting out, and the pooled parts resetting out of sight after 0.42 s. Looks right and fixes the pass 60 weird item.
- `frames/r12-break-shade-drop/` - Look for the dark shade sinking slightly (0.06 studs) while it collapses height first (60%) then width (40%) over 0.20 s. Looks right in mockup.
- `look-check.svg` + `LOOK-CHECK.md` - Look for the spec check (grip frame head at -X, shoulder rest, tier look table) and the flagged weird items (shared tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge, fixed R11 items, breaking-blow dust slot reuse).
"""
(ROOT / "NOTES.md").write_text(notes, encoding="utf-8")

look_md = """# Pass 61 look check and flagged weird items (TEST ONLY, 0 Studio Play frames)

Checked against how the pickaxe is supposed to look in `docs/PICKAXE-SHAPE.md` (section 3 and 5)
and `docs/PICKAXE-FEEL.md` (passes 54-60, tier look table). This VM has no Studio bridge, so the
live BETA Edit datamodel and Play frames were not read; the facts below come from repo records and
source, and the SVG frames are mockups, not screenshots.

## What matches the spec

- Grip frame: the fitted CC0 `starter` MeshPart has its head at `-X` and butt at `+X`, matching
  `C1 = +0.3833 * Size.X` and the R6 right fist on the `+X` side of the handle.
- Shoulder rest: right arm points forward at shoulder height, hand holds the grip at
  `(1.5, 0.5, -1.32)` in torso space, shaft lies on the right shoulder top about
  `(1.5, 1.05, 0)` and head sits above and behind at about `(1.5, 1.62, 1.37)`. The pass 61
  carry terms are additive and small (0.006-0.010 rad); they keep the shaft right of the head
  block and do not gate on movement state.
- Swing: still the 20-frame, 30 fps clip, contact frame 7 (0.233 s), three-swing pattern (down,
  left diagonal, right diagonal), one hit per click, bare hand refused. Upright in the right
  fist with the head above and forward while swinging.
- R6 rules: `Right Shoulder.C0` only, no `Right Shoulder.Transform`, no R15, no `Handle.CFrame`
  write; protected `Pickaxe.luau` unchanged (`153f021c...`).
- Slash: light arc lasting `slashSeconds = 1.0`, draws once per swing, fades out, no Trail, Aura
  or Attachment, no automatic screen shake (`/shake` only), old bloom ball stays off.
- Impact: light star, forked crack, ring, dust, sparks, chips, impact frame, layered tick and
  break knock; ore keeps its warmer gold 1.15x read. Weak spot is visual only.

## Flagged as weird or worth a look

1. **All eight tiers share one silhouette.** Guardian is adding `steel`, `titanium`, `obsidian`
   and `void` as copies of the CC0 `starter` MeshPart (Option A in `docs/PICKAXE-SHAPE.md` 5.5).
   Every tier therefore shows the same curved pick head; they read apart only by tint, wrap,
   collar, pommel and flat Slate on obsidian/uranium. Per-tier blade shapes need Option C
   single-material head-at-`-X` re-exports and uploads.
2. **Obsidian and uranium strip the texture.** `PickaxeTiers.LOOK` sets `flat = true` for
   obsidian and uranium; `Tools.applyPickaxeLook` removes the cloned `SurfaceAppearance` and uses
   `Slate` with tint. Their head and handle read as one flat tone with the trim parts, not the
   CC0 colour map. Expected for the dim hazy look, but it is a visible difference from wood to
   crystal.
3. **The CC0 mesh is thin from the edge.** Its authored Y side is `0.074`, scaled by
   `Pickaxe.fit` to `0.285` studs thick. From the side or edge-on the pickaxe can read as a thin
   plate; that is the true mesh, not a flat placeholder. Raw Size `0.857 x 0.074 x 0.578`,
   empty `TextureID`, grey `Plastic` and the child `SurfaceAppearance` maps are all normal.
4. **Fixed in pass 61 round 11:** `breakDustLift = 0.10` was in `PickaxeJuice.CONFIG` but never
   read by `PickaxeJuiceClient.breakDust`, and the pooled `HG_HitDust` parts were left at their
   drifted position (transparent) after fading. Pass 61 now uses `breakDustLift` as a start lift
   and resets the pooled part to `PARK` and sized `0.22` after the fade.
5. **Watch in Play:** on a breaking blow `onImpact` runs `impactDust` and then `breakDust` in the
   same frame; `breakDust` reuses the same pooled dust slots, so the plain impact puffs are
   replaced by the four break puffs rather than shown together. This is existing pass 60
   behavior (left unchanged to keep pass 60 pins) and is worth a look in Play.

## Not checked here

- Live BETA Studio Edit contents (`ToolMeshes` children, `SurfaceAppearance` map ids) and real
  Play frames. Guardian/Master own those checks; the mine, seams, mine lighting, mine mouth and
  seam colours were not touched, tested, inspected or walked.
"""
(ROOT / "LOOK-CHECK.md").write_text(look_md, encoding="utf-8")

proof = """# Pickaxe feel pass 61 repo-side proof (TEST ONLY)

- Base check first (known-good v794-base carry build + pre-feel movement): `test_pickaxe_feel_pass61_base.py` Ran 3 tests OK; focused movement `test_move_pose`, `test_move_stride`, `test_move_pose_runner`, `test_locomotion_owner` Ran 62 tests OK.
- Failing-first before patch: 12 pass 61 round tests Ran 12 tests FAILED (failures=12).
- After fix: `test_pickaxe_feel_pass61_*.py` Ran 15 tests OK.
- Focused pickaxe suite: Ran 1551 tests OK (skipped=211).
- BETA/map copies of `PickaxeCarry.luau`, `PickaxeJuice.luau`, `PickaxeJuiceClient.luau` byte-identical with `cmp`.
- Proof frames: `frames/r01-idle-tilt/frame.svg` .. `frames/r12-break-shade-drop/frame.svg`, each folder with `note.md` (what to look for + looks right / off), plus `NOTES.md`; look check `look-check.svg` + `LOOK-CHECK.md`.
- 0 Studio Play frames; no save, no publish. Play checklist owed on TahaLaptop.
"""
(ROOT / "proof.md").write_text(proof, encoding="utf-8")
print("frames written:", len(frames))
