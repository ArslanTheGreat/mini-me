"""Generate pass 64 proof frame mockups and notes (TEST ONLY, source-based, not live Play screenshots)."""
from __future__ import annotations
from pathlib import Path
import math

ROOT = Path("captures/pickaxe-feel-pass64")
FRAMES = ROOT / "frames"
FRAMES.mkdir(parents=True, exist_ok=True)

HEAD = """<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="360" viewBox="0 0 1100 360">
  <rect width="1100" height="360" fill="#171a21"/>
  <text x="24" y="34" fill="#f3ead7" font-family="Arial, sans-serif" font-size="19" font-weight="700">{title}</text>
  <text x="24" y="56" fill="#9aa4b2" font-family="Arial, sans-serif" font-size="12">{sub}</text>
  <g font-family="Arial, sans-serif" font-size="12" fill="#dbe2ea">
"""
TAIL = """  </g>
</svg>
"""
NOTE = '<text x="24" y="340" fill="#ffd27a" font-family="Arial, sans-serif" font-size="12">Look for: {note}</text>'


def card(x, title, body, label, tint="#202633"):
    return f"""    <g transform="translate({x} 78)">
      <rect width="330" height="238" rx="10" fill="{tint}" stroke="#3a4658"/>
      <text x="12" y="22" fill="#ffd27a" font-weight="700">{title}</text>
      {body}
      <text x="12" y="218" fill="#9aa4b2">{label}</text>
    </g>
"""


def ball(cx, cy, r, color, stroke="none", opacity=1.0):
    return f'      <circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" stroke="{stroke}" stroke-width="2" opacity="{opacity}"/>\n'


def puff(cx, cy, r, color, opacity=0.85):
    return f'      <circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" opacity="{opacity}"/>\n'


def shade(cx, y, w, h, color, opacity=1.0):
    return f'      <rect x="{cx - w / 2}" y="{y}" width="{w}" height="{h}" rx="3" fill="{color}" opacity="{opacity}"/>\n'


def arrow(x1, y1, x2, y2, color="#ffd27a"):
    return f'      <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2" stroke-dasharray="4 3"/>\n'


def timeline(x, y, w, segments):
    out = f'      <rect x="{x}" y="{y}" width="{w}" height="16" rx="4" fill="#12161d"/>\n'
    cx = x
    for frac, color, label in segments:
        seg = w * frac
        out += f'      <rect x="{cx}" y="{y}" width="{seg:.0f}" height="16" fill="{color}" opacity="0.85"/>\n'
        out += f'      <text x="{cx + seg / 2:.0f}" y="{y + 32}" text-anchor="middle" fill="#9aa4b2" font-size="10">{label}</text>\n'
        cx += seg
    return out


def write_frame(slug, title, sub, body, note, look_for, verdict):
    folder = FRAMES / slug
    folder.mkdir(parents=True, exist_ok=True)
    svg = HEAD.format(title=title, sub=sub) + body + NOTE.format(note=note) + TAIL
    (folder / "frame.svg").write_text(svg, encoding="utf-8")
    md = f"""# {title}

**What to look for:** {look_for}

**Looks right or off:** {verdict}

Source mockup drawn from the pass 64 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
"""
    (folder / "note.md").write_text(md, encoding="utf-8")
    return slug, title, look_for, verdict


rows = []

# R01 weak spot tier calm
body = (
    card(24, "before pass 64 - strong 14% tier mix", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#10141b\"/>\n"
         + ball(95, 108, 24, "#dcc8ff") + ball(175, 108, 24, "#f3ebff") + ball(250, 108, 24, "#f1f1ee")
         + "      <text x=\"20\" y=\"178\" fill=\"#9aa4b2\">obsidian leans purple; uranium leans grey</text>\n",
         "no calm after boost + edge")
    + card(384, "after pass 64 - 6% warm off-white calm", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#10141b\"/>\n"
         + ball(95, 108, 24, "#eadfff") + ball(175, 108, 24, "#f8f2ff") + ball(250, 108, 24, "#fbf8f1")
         + "      <text x=\"20\" y=\"178\" fill=\"#8fd694\">6% toward 255,244,226 tempers the tint</text>\n",
         "spotColour:Lerp(255,244,226, 0.06)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Runs after edgeWhite.</text>\n"
         "      <text x=\"18\" y=\"86\">Clamp 0 to 0.2.</text>\n"
         "      <text x=\"18\" y=\"108\">Keeps a readable tier hint.</text>\n"
         "      <text x=\"18\" y=\"130\">Reduces purple/grey cast.</text>\n"
         "      <text x=\"18\" y=\"152\">Still near white, still visual only.</text>\n",
         "tier hint stays but looks calmer on obsidian/uranium")
)
rows.append(write_frame("r01-weak-spot-tier-calm", "R01 weak spot tier mix calms toward warm off-white",
    "PickaxeJuice CONFIG weakSpotTierCalm 0.06; weakSpot mixes spotColour 6% toward 255,244,226 after edgeWhite to temper strong tier colours.",
    body, "weak spot keeps a faint obsidian/uranium tier hint but looks less purple or grey",
    "The 6% warm off-white calm tempers the ~14% tier mix, so obsidian and uranium hints stay subtle and the spot still reads near white.",
    "Looks right in the source mockup. Check obsidian purple and uranium white in Play to confirm the calm is enough."))

# R02 break shade tier calm
body = (
    card(24, "before pass 64 - 14% tier shade", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + shade(110, 70, 58, 90, "#3a2a48") + shade(165, 70, 58, 90, "#2f3a34") + shade(220, 70, 58, 90, "#343233")
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">shade can look purple or grey on dark rock</text>\n",
         "no dark neutral calm")
    + card(384, "after pass 64 - 8% dark neutral calm", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + shade(110, 70, 58, 90, "#302a2d") + shade(165, 70, 58, 90, "#2b2f2b") + shade(220, 70, 58, 90, "#2d2b2a")
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">8% toward 54,46,38 before ore gold warm</text>\n",
         "shadeCalm mix after shadeTierBoost")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Runs before oreWarm mix.</text>\n"
         "      <text x=\"18\" y=\"86\">Still dark shadow on dark rock.</text>\n"
         "      <text x=\"18\" y=\"108\">Tier hint stays faint.</text>\n"
         "      <text x=\"18\" y=\"130\">Ore gold warm still works on top.</text>\n"
         "      <text x=\"18\" y=\"152\">Same collapse shape and sink.</text>\n",
         "break shadow stays neutral dark with a light tier hint")
)
rows.append(write_frame("r02-break-shade-tier-calm", "R02 break shade tier mix calms toward dark neutral",
    "PickaxeJuice CONFIG breakShadeTierCalm 0.08; breakShade mixes shadeColour 8% toward 54,46,38 after shadeTierBoost and before oreWarm.",
    body, "break shadow keeps a light tier hint but is not strongly purple or grey",
    "The dark neutral calm pulls the shade back toward a dark grey-brown shadow after the tier boost. Ore gold warmth still applies after.",
    "Looks right in the source mockup. Confirm in Play the shade is still visible as shadow on obsidian and uranium."))

# R03 break dust tier calm
body = (
    card(24, "before pass 64 - tier tint stays strong", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 108, 15, "#cbb3d4") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">obsidian dust looks lavender</text>\n",
         "no calm back to base dust")
    + card(384, "after pass 64 - 4% base dust calm", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 108, 15, "#c2b2b2") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">4% back toward 150,138,122 base dust</text>\n",
         "dustColour:Lerp(150,138,122, 0.04)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Runs after tier tint and before ore/seam calm.</text>\n"
         "      <text x=\"18\" y=\"86\">Dust stays mostly warm grey-brown.</text>\n"
         "      <text x=\"18\" y=\"108\">Small tier hint remains.</text>\n"
         "      <text x=\"18\" y=\"130\">Clamp 0 to 0.2.</text>\n"
         "      <text x=\"18\" y=\"152\">Still separate HG_BreakDust pool.</text>\n",
         "break dust stays rock-coloured with a small tier hint")
)
rows.append(write_frame("r03-break-dust-tier-calm", "R03 break dust tier mix calms back toward base dust",
    "PickaxeJuice CONFIG breakDustTierCalm 0.04; breakDust mixes dustColour 4% back toward base dust 150,138,122 after the tier tint.",
    body, "break dust shows only a faint tier hint and stays rock-coloured on obsidian",
    "The 4% base-dust calm keeps break dust neutral while leaving a small held-tier hint from pass 63.",
    "Looks right in the source mockup. Check dust colour on obsidian and uranium in Play."))

# R04 break shade hold cap
body = (
    card(24, "before pass 64 - 15% hold (0.030 s)", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + timeline(34, 92, 260, [(0.15, "#ffd27a", "hold 0.03"), (0.6, "#6b7a90", "height 0.12"), (0.4, "#4a5568", "width 0.08")])
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">total 0.25 s with cleanup pad</text>\n",
         "hold share 0.15")
    + card(384, "after pass 64 - cap 2% (0.004 s)", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + timeline(34, 92, 260, [(0.02, "#ffd27a", "hold 0.004"), (0.6, "#6b7a90", "height 0.12"), (0.4, "#4a5568", "width 0.08")])
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">shadeHoldMax 0.02 caps the share</text>\n",
         "hold = min(hold, shadeHoldMax)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Total stays about 0.254 s with pad.</text>\n"
         "      <text x=\"18\" y=\"86\">Well under fastest 0.703 s swing gap.</text>\n"
         "      <text x=\"18\" y=\"108\">Height then width order unchanged.</text>\n"
         "      <text x=\"18\" y=\"130\">Sink 0.06 and PARK reset kept.</text>\n"
         "      <text x=\"18\" y=\"152\">A tiny hold remains as a read beat.</text>\n",
         "shade clears well before a fast next swing")
)
rows.append(write_frame("r04-break-shade-hold-cap", "R04 break shade hold share is capped to 2%",
    "PickaxeJuice CONFIG breakShadeHoldMax 0.02; breakShade caps the hold share after the pass 63 hold value so the shade hold is at most about 0.004 s.",
    body, "break shade holds only a blink and finishes well before the fastest next swing",
    "The cap keeps a short read beat while shrinking shade hold from 0.03 s to 0.004 s, so it clears fast swings cleanly.",
    "Looks right in the source mockup. Confirm in Play that the short 0.004 s beat still reads."))

# R05 break dust hold cap
body = (
    card(24, "before pass 64 - 8% hold (0.034 s)", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + timeline(34, 92, 260, [(0.08, "#ffd27a", "hold 0.034"), (0.92, "#6b7a90", "fade 0.42")])
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">total 0.504 s with cleanup pad</text>\n",
         "hold share 0.08")
    + card(384, "after pass 64 - cap 5% (0.021 s)", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + timeline(34, 92, 260, [(0.05, "#ffd27a", "hold 0.021"), (0.95, "#6b7a90", "fade 0.42")])
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">dustHoldMax 0.05 caps the share</text>\n",
         "hold = min(hold, dustHoldMax)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Total drops to about 0.491 s with pad.</text>\n"
         "      <text x=\"18\" y=\"86\">Under fastest 0.703 s swing gap.</text>\n"
         "      <text x=\"18\" y=\"108\">Still holds before drifting.</text>\n"
         "      <text x=\"18\" y=\"130\">Separate pool and PARK reset kept.</text>\n"
         "      <text x=\"18\" y=\"152\">Plain impact dust not affected.</text>\n",
         "break puffs finish before the fastest next hit")
)
rows.append(write_frame("r05-break-dust-hold-cap", "R05 break dust hold share is capped to 5%",
    "PickaxeJuice CONFIG breakDustHoldMax 0.05; breakDust caps the hold share after the pass 63 hold value so the dust hold is at most about 0.021 s.",
    body, "break puffs hold a short beat and finish before the fastest next swing",
    "The cap cuts the hold from 0.034 s to 0.021 s and total life with cleanup pad to about 0.491 s, safely under the fastest 0.703 s swing gap.",
    "Looks right in the source mockup. Check in Play that the shorter hold still reads as a burst."))

# R06 weak spot hold cap
body = (
    card(24, "before pass 64 - 18% hold (0.099 s)", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + timeline(34, 92, 260, [(0.18, "#ffd27a", "hold 0.099"), (0.82, "#6b7a90", "fade 0.55")])
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">total 0.699 s with pad near 0.703 gap</text>\n",
         "weakSpotHold 0.18")
    + card(384, "after pass 64 - cap 15% (0.083 s)", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + timeline(34, 92, 260, [(0.15, "#ffd27a", "hold 0.083"), (0.85, "#6b7a90", "fade 0.55")])
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">spotHoldMax 0.15 caps the hold share</text>\n",
         "hold = min(hold, spotHoldMax)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Hold drops from 0.099 s to 0.083 s.</text>\n"
         "      <text x=\"18\" y=\"86\">Clamp 0 to 0.5.</text>\n"
         "      <text x=\"18\" y=\"108\">Growth and hue unchanged.</text>\n"
         "      <text x=\"18\" y=\"130\">Still hides on the breaking blow.</text>\n"
         "      <text x=\"18\" y=\"152\">Final life cap in R12.</text>\n",
         "weak spot keeps its hold but does not crowd the next hit")
)
rows.append(write_frame("r06-weak-spot-hold-cap", "R06 weak spot hold share is capped to 15%",
    "PickaxeJuice CONFIG weakSpotHoldMax 0.15; weakSpot caps the hold share after the pass 62 hold value, so 0.55 s life holds at most 0.083 s.",
    body, "weak spot holds a little less before fading so the next fast hit stays clear",
    "The cap trims weak spot hold from 0.099 s to 0.083 s. Whites, tier hint and grow are unchanged.",
    "Looks right in the source mockup. Confirm the shorter hold still reads on hit 2 in Play."))

# R07 ore flag hit start clear
body = (
    card(24, "before pass 64 - stale flag risk", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "      <text x=\"32\" y=\"80\" fill=\"#ffd27a\">ore hit</text>\n"
         + "      <text x=\"32\" y=\"104\" fill=\"#ffd27a\">seam hit next (bad early return)</text>\n"
         + "      <text x=\"32\" y=\"128\" fill=\"#ef7b7b\">flag could stay true if prior call exited</text>\n"
         + "      <text x=\"32\" y=\"158\" fill=\"#9aa4b2\">seam dust would look warm gold</text>\n",
         "no clear before validation/dedupe")
    + card(384, "after pass 64 - clearOreCue at top", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "      <text x=\"32\" y=\"76\" fill=\"#8fd694\">local function onImpact</text>\n"
         + "      <text x=\"32\" y=\"98\" fill=\"#8fd694\">1. clearOreCue()   // false</text>\n"
         + "      <text x=\"32\" y=\"120\" fill=\"#9aa4b2\">2. CONFIG / arg checks / duplicate</text>\n"
         + "      <text x=\"32\" y=\"142\" fill=\"#ffd27a\">3. set impactOreHit = oreHit</text>\n"
         + "      <text x=\"32\" y=\"164\" fill=\"#9aa4b2\">4. cues ... 5. clear after floatNumber</text>\n",
         "stale true cleared before any early return")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Seam hit right after ore stays neutral.</text>\n"
         "      <text x=\"18\" y=\"86\">Helper holds the single clear line.</text>\n"
         "      <text x=\"18\" y=\"108\">End clear after floatNumber kept.</text>\n"
         "      <text x=\"18\" y=\"130\">clearLook still clears on respawn.</text>\n"
         "      <text x=\"18\" y=\"152\">Tool swaps clear in R08.</text>\n",
         "no stale ore cue can leak to the next seam hit")
)
rows.append(write_frame("r07-ore-flag-hit-start-clear", "R07 ore flag is cleared at the top of onImpact",
    "PickaxeJuiceClient defines clearOreCue() setting state.impactOreHit = false and calls it at the top of onImpact before validation and duplicate checks; end-of-hit literal clear stays.",
    body, "a seam hit after an ore hit always starts with the ore flag false, even if the prior call exited early",
    "The flag is forced false before any early return or duplicate check, then set again only for ore hits. A seam hit cannot inherit a warm ore tint.",
    "Looks right in the source mockup. Check seam-after-ore in Play; existing pass 62/63 flag pins still pass."))

# R08 ore flag tool swap clear
body = (
    card(24, "before pass 64 - flag could cross tool swap", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "      <text x=\"32\" y=\"84\" fill=\"#ffd27a\">ore hit -&gt; unequip pick -&gt; equip pick</text>\n"
         + "      <text x=\"32\" y=\"112\" fill=\"#ef7b7b\">no clear at equip / unequip boundary</text>\n"
         + "      <text x=\"32\" y=\"150\" fill=\"#9aa4b2\">stale flag survives tool swap</text>\n",
         "bindTool / releaseTool did not clear")
    + card(384, "after pass 64 - cleared on both", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "      <text x=\"32\" y=\"76\" fill=\"#8fd694\">bindTool(tool):</text>\n"
         + "      <text x=\"48\" y=\"98\" fill=\"#dbe2ea\">state.impactOreHit = false</text>\n"
         + "      <text x=\"32\" y=\"128\" fill=\"#8fd694\">releaseTool():</text>\n"
         + "      <text x=\"48\" y=\"150\" fill=\"#dbe2ea\">state.impactOreHit = false</text>\n",
         "both tool boundaries clear the ore flag")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Equip clears before ToolId checks.</text>\n"
         "      <text x=\"18\" y=\"86\">Unequip clears before token bumps.</text>\n"
         "      <text x=\"18\" y=\"108\">clearLook still clears on death.</text>\n"
         "      <text x=\"18\" y=\"130\">First hit after swap is neutral seam.</text>\n"
         "      <text x=\"18\" y=\"152\">No gameplay data touched.</text>\n",
         "no stale ore cue survives a tool swap")
)
rows.append(write_frame("r08-ore-flag-tool-swap-clear", "R08 ore flag is cleared on equip and unequip",
    "PickaxeJuiceClient: bindTool sets state.impactOreHit = false at its start and releaseTool sets it false before token bumps, so no stale ore cue crosses a tool swap.",
    body, "after equipping or unequipping a pick, the next seam hit starts with a clean ore flag",
    "Both the equip and unequip paths clear the flag; clearLook and onImpact top/end clears still hold.",
    "Looks right in the source mockup. Check a tool swap right after an ore break in Play."))

# R09 seam break dust calm
body = (
    card(24, "before pass 64 - seam dust can carry tint", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 108, 15, "#cda97e") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">seam puff stays slightly warm from tint</text>\n",
         "no seam calm branch")
    + card(384, "after pass 64 - seam 4% base dust calm", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 108, 15, "#bfad99") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">if impactOreHit ~= true: 4% to 150,138,122</text>\n",
         "seam branch returns dust toward neutral")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Runs only when flag is not true.</text>\n"
         "      <text x=\"18\" y=\"86\">Ore branch not touched.</text>\n"
         "      <text x=\"18\" y=\"108\">Clamp 0 to 0.2.</text>\n"
         "      <text x=\"18\" y=\"130\">Seam and ore break dust read apart.</text>\n"
         "      <text x=\"18\" y=\"152\">Still 4 puffs, 0.42 s, own pool.</text>\n",
         "seam break dust reads neutral after an ore break")
)
rows.append(write_frame("r09-seam-break-dust-calm", "R09 seam break dust returns a little to base dust",
    "PickaxeJuice CONFIG seamBreakDustCalm 0.04; breakDust runs a seam-only branch when state.impactOreHit is not true and mixes 4% toward base dust 150,138,122.",
    body, "seam break puffs stay neutral even right after an ore break",
    "The seam branch pulls break dust back toward base grey-brown when the ore flag is not set, keeping seam and ore breaks distinct. Ore breaks use the ore branch instead.",
    "Looks right in the source mockup. Check a seam break straight after an ore break in Play."))

# R10 impact dust calm
body = (
    card(24, "before pass 64 - plain dust can take colour", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 108, 13, "#c3b39b") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">plain puff after hit tint + white</text>\n",
         "no base dust calm on impactDust")
    + card(384, "after pass 64 - 3% base dust calm", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 108, 13, "#b5a793") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">safeColour:Lerp(dustColour, 0.03)</text>\n",
         "plain impact dust stays close to rock dust")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Runs after ore warm and white.</text>\n"
         "      <text x=\"18\" y=\"86\">3% back to base dust.</text>\n"
         "      <text x=\"18\" y=\"108\">Clamp 0 to 0.2.</text>\n"
         "      <text x=\"18\" y=\"130\">Still 4 puffs, 0.36 s, plain pool.</text>\n"
         "      <text x=\"18\" y=\"152\">No change to lift or drift.</text>\n",
         "plain impact dust stays rock-coloured on coloured tiers")
)
rows.append(write_frame("r10-impact-dust-calm", "R10 plain impact dust returns a little to base dust",
    "PickaxeJuice CONFIG impactDustCalm 0.03; impactDust mixes safeColour 3% back toward dustColour after the white lift.",
    body, "plain impact puffs stay close to natural rock dust and do not look painted on coloured tiers",
    "A 3% return to base dust keeps the plain impact puffs neutral after the white and ore/gold lifts.",
    "Looks right in the source mockup. Confirm in Play that ore dust still keeps its warm cue."))

# R11 ore break dust calm
body = (
    card(24, "before pass 64 - ore dust can look gold paint", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 108, 15, "#ffd678") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">ore warm + tint + white + tier can saturate</text>\n",
         "no ore dust calm")
    + card(384, "after pass 64 - 3% warm dust calm", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 108, 15, "#e9c786") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">if impactOreHit == true: 3% to 188,166,130</text>\n",
         "ore branch returns dust toward warm dusty gold")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Runs after tier calm.</text>\n"
         "      <text x=\"18\" y=\"86\">Ore stays warm gold, just dustier.</text>\n"
         "      <text x=\"18\" y=\"108\">Clamp 0 to 0.2.</text>\n"
         "      <text x=\"18\" y=\"130\">Seam branch still separate.</text>\n"
         "      <text x=\"18\" y=\"152\">Visual only, own break pool.</text>\n",
         "ore dust stays gold but reads as dust, not paint")
)
rows.append(write_frame("r11-ore-break-dust-calm", "R11 ore break dust returns a little to warm dust",
    "PickaxeJuice CONFIG oreBreakDustCalm 0.03; breakDust mixes ore dust 3% toward warm dust 188,166,130 after the tier calm when state.impactOreHit is true.",
    body, "ore break dust stays warm gold but looks more like dusty rock dust than flat gold paint",
    "The 3% warm dust calm takes the edge off saturated gold on ore break while keeping the warm ore cue clear against neutral seam dust.",
    "Looks right in the source mockup. Check ore break dust beside seam break dust in Play."))

# R12 weak spot life cap
body = (
    card(24, "before pass 64 - weak spot total 0.699 s", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + timeline(34, 86, 260, [(0.099, "#ffd27a", "hold 0.099"), (0.55, "#6b7a90", "fade 0.55"), (0.05, "#4a5568", "pad")])
         + "      <text x=\"20\" y=\"176\" fill=\"#ef7b7b\">next contact can land while cleanup pad runs</text>\n",
         "0.55 + 0.099 + 0.05 = 0.699")
    + card(384, "after pass 64 - cap total 0.62 s + pad", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + timeline(34, 86, 260, [(0.07, "#ffd27a", "hold 0.07"), (0.55, "#6b7a90", "fade 0.55"), (0.05, "#4a5568", "pad")])
         + "      <text x=\"20\" y=\"176\" fill=\"#8fd694\">holdDelay capped so life = 0.62 s; total 0.67 s</text>\n",
         "holdDelay = min(holdDelay, spotMaxLife - seconds)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Max life 0.62 s, clamp 0.2 to 1.2.</text>\n"
         "      <text x=\"18\" y=\"86\">With 0.05 pad total is 0.67 s.</text>\n"
         "      <text x=\"18\" y=\"108\">Under fastest 0.703 s swing gap.</text>\n"
         "      <text x=\"18\" y=\"130\">Hold max 0.15 still caps first.</text>\n"
         "      <text x=\"18\" y=\"152\">Spot clears before the next hit.</text>\n",
         "weak spot lifetime stays under the fastest swing gap")
)
rows.append(write_frame("r12-weak-spot-life-cap", "R12 weak spot total life is capped at 0.62 s",
    "PickaxeJuice CONFIG weakSpotMaxLife 0.62; weakSpot caps holdDelay to max(0, spotMaxLife - seconds) so total life with 0.05 cleanup pad stays 0.67 s.",
    body, "weak spot fade and cleanup finish before the fastest next swing can land",
    "The life cap limits hold delay so the spot clears before the fastest 0.703 s swing gap even when config asks for a longer life.",
    "Looks right in the source mockup. Check fast uranium swings in Play to confirm the spot clears before the next hit."))

notes = "# Pickaxe feel pass 64 proof frames\n\nSource-based SVG mockups drawn from the pass 64 code values. Not live Studio Play screenshots.\n\n"
for slug, title, look_for, verdict in rows:
    notes += f"- `{slug}`: {look_for} - {verdict}\n"
(ROOT / "NOTES.md").write_text(notes, encoding="utf-8")

look_body = (
    card(24, "tier mixes calmed on obsidian/uranium", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#10141b\"/>\n"
         + ball(78, 104, 21, "#eadfff") + ball(146, 104, 21, "#fbf8f1")
         + shade(222, 72, 46, 74, "#302a2d")
         + "      <text x=\"20\" y=\"168\" fill=\"#8fd694\">weak spot 6% warm off-white calm</text>\n"
         + "      <text x=\"20\" y=\"188\" fill=\"#8fd694\">shade 8% dark neutral calm</text>\n"
         + "      <text x=\"20\" y=\"208\" fill=\"#9aa4b2\">dust 4% + ore 3% base/warm dust calm</text>\n",
         "tier hint stays faint, not purple or grey")
    + card(384, "holds and life capped for fast swings", "      <rect x=\"20\" y=\"44\" width=\"290\" height=\"150\" rx=\"8\" fill=\"#12161d\"/>\n"
         + timeline(34, 70, 260, [(0.02, "#ffd27a", "shade hold max 0.004 s"), (0.6, "#6b7a90", "height 0.12"), (0.4, "#4a5568", "width 0.08")])
         + timeline(34, 132, 260, [(0.05, "#ffd27a", "dust hold max 0.021 s"), (0.95, "#6b7a90", "fade 0.42")])
         + "      <text x=\"20\" y=\"208\" fill=\"#8fd694\">weak spot total life 0.62 s + 0.05 pad</text>\n",
         "all cues clear before the fastest 0.703 s swing gap")
    + card(744, "ore flag cleaned at hit start and tool swap", "      <rect x=\"20\" y=\"44\" width=\"290\" height=\"150\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "      <text x=\"32\" y=\"72\" fill=\"#8fd694\">onImpact: clearOreCue() first</text>\n"
         + "      <text x=\"32\" y=\"94\" fill=\"#dbe2ea\">seam hit after ore starts clean</text>\n"
         + "      <text x=\"32\" y=\"120\" fill=\"#8fd694\">bindTool / releaseTool / clearLook:</text>\n"
         + "      <text x=\"32\" y=\"142\" fill=\"#dbe2ea\">state.impactOreHit = false</text>\n"
         + "      <text x=\"32\" y=\"170\" fill=\"#9aa4b2\">seam break dust calm 4% keeps neutral</text>\n",
         "seam hit right after ore stays neutral")
)
(ROOT / "look-check.svg").write_text(
    HEAD.format(title="Pickaxe feel pass 64 look check", sub="Compare the code look against the expected pickaxe feel on dark tiers, ore/seam handoff and fast swings. Source mockup, not live Play.")
    + look_body
    + NOTE.format(note="calmer tier mixes on obsidian/uranium, holds and life capped for fast swings, ore flag cleaned on hit start and tool swaps")
    + TAIL,
    encoding="utf-8",
)

look_md = """# Pickaxe feel pass 64 look check

Source-based look review against the pass 64 code, `docs/PICKAXE-SHAPE.md` and the tier look table. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Tier mixes calmed on obsidian/uranium.** Pass 63's ~14% tier mixes could lean too purple on obsidian or too grey on uranium. Pass 64 adds calm mixes after them: weak spot 6% toward warm off-white `255,244,226` (`weakSpotTierCalm`), break shade 8% toward dark neutral `54,46,38` (`breakShadeTierCalm`) before the ore gold warm, and break dust 4% back toward base dust `150,138,122` (`breakDustTierCalm`). A small tier hint stays.
- **Seam hit after ore stays neutral.** `clearOreCue()` sets `state.impactOreHit = false` at the top of `onImpact`, before CONFIG/argument validation and duplicate checks, and the end-of-hit clear after `floatNumber` still runs. `bindTool` and `releaseTool` clear the flag too, so a tool swap cannot carry a stale ore cue. `clearLook` still clears on death/respawn. Seam-only break dust returns 4% toward base dust (`seamBreakDustCalm`).
- **Ore cues stay warm but dusty.** Ore break dust returns 3% toward warm dust `188,166,130` (`oreBreakDustCalm`); plain impact dust returns 3% toward base dust (`impactDustCalm`).
- **Holds and weak spot life fit fast swings.** Break shade hold share is capped to 2% (`breakShadeHoldMax`, about 0.004 s, total with pad about 0.254 s); break dust hold share capped to 5% (`breakDustHoldMax`, about 0.021 s, total with pad about 0.491 s); weak spot hold share capped to 15% (`weakSpotHoldMax`, about 0.083 s) and its total life capped to 0.62 s (`weakSpotMaxLife`, total with 0.05 pad 0.67 s). All clear inside the fastest 0.703 s swing gap.

## Still weird or worth a look (not changed in pass 64)

1. **All eight tiers share one CC0 silhouette.** `steel`, `titanium`, `obsidian` and `void` are still Option A copies of `starter`. Per-tier blades need Option C re-exports. Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`.** That removes the cloned `SurfaceAppearance` and leaves flat `Slate` + trim. Pass 64 only calms the effect tints that sit on that surface.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content, untouched.
4. **New watch items.** Check in Play that the calmed tier mixes still show a hint on obsidian and uranium and do not become plain white/grey; check a seam hit straight after an ore hit and after a tool swap stays neutral; check the shorter holds (shade about 0.004 s, dust about 0.021 s, weak spot hold cap) still read as beats and do not freeze; check the capped weak spot life (0.67 s with pad) clears before a fast uranium swing lands.
5. **Weak spot, break cues and ore flavours are visual only.** No damage, seam health, drops or protected `Pickaxe.luau` behaviour changed.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
"""
(ROOT / "LOOK-CHECK.md").write_text(look_md, encoding="utf-8")

proof = """# Pickaxe feel pass 64 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `weakSpotTierCalm = 0.06`: 6% mix toward warm off-white 255,244,226 after edge white, calming the ~14% tier hint.
2. `breakShadeTierCalm = 0.08`: 8% mix toward dark neutral 54,46,38 after shade tier boost and before ore warm.
3. `breakDustTierCalm = 0.04`: 4% mix back toward base dust 150,138,122 after break dust tier tint.
4. `breakShadeHoldMax = 0.02`: caps break shade hold share to about 0.004 s; total with pad about 0.254 s.
5. `breakDustHoldMax = 0.05`: caps break dust hold share to about 0.021 s; total with pad about 0.491 s.
6. `weakSpotHoldMax = 0.15`: caps weak spot hold share to about 0.083 s.
7. `clearOreCue()`: sets `state.impactOreHit = false`; called at the top of `onImpact` before validation, duplicate check and ore set; end clear after `floatNumber` kept.
8. `bindTool` and `releaseTool` clear `state.impactOreHit = false` at tool boundaries; `clearLook` still clears.
9. `seamBreakDustCalm = 0.04`: seam break dust returns 4% toward base dust when `state.impactOreHit ~= true`.
10. `impactDustCalm = 0.03`: plain impact dust returns 3% toward base dust after white lift.
11. `oreBreakDustCalm = 0.03`: ore break dust returns 3% toward warm dust 188,166,130 after tier calm.
12. `weakSpotMaxLife = 0.62`: caps weak spot hold delay so total life with 0.05 pad is 0.67 s, under the fastest 0.703 s swing gap.

New print: `[Juice] feel pass 64 ready: tier calm mixes, hold caps and weak spot life cap, ore flag cleared on hit start and tool swap, seam dust calm, ore dust calm`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-weak-spot-tier-calm
- r02-break-shade-tier-calm
- r03-break-dust-tier-calm
- r04-break-shade-hold-cap
- r05-break-dust-hold-cap
- r06-weak-spot-hold-cap
- r07-ore-flag-hit-start-clear
- r08-ore-flag-tool-swap-clear
- r09-seam-break-dust-calm
- r10-impact-dust-calm
- r11-ore-break-dust-calm
- r12-weak-spot-life-cap

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass64.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass64_base.py` 3 tests OK first.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1636 OK (skipped 211).
- Movement: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`, `test_locomotion_owner` with pass 64 base 65 tests OK.
- BETA and map copies byte-identical (`cmp`).
"""
(ROOT / "proof.md").write_text(proof, encoding="utf-8")
print("wrote", len(rows), "frames + notes, NOTES.md, look-check.svg, LOOK-CHECK.md, proof.md")
