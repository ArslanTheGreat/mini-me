"""Generate pass 63 proof frame mockups and notes (TEST ONLY, source-based, not live Play screenshots)."""
from __future__ import annotations
from pathlib import Path
import math

ROOT = Path("captures/pickaxe-feel-pass63")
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


def arc(cx, cy, r, color, width=14, a0=-70, a1=70, opacity=0.9):
    x0 = cx + r * math.cos(math.radians(a0))
    y0 = cy + r * math.sin(math.radians(a0))
    x1 = cx + r * math.cos(math.radians(a1))
    y1 = cy + r * math.sin(math.radians(a1))
    return f'      <path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 0 1 {x1:.0f} {y1:.0f}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" opacity="{opacity}"/>\n'


def arrow(x1, y1, x2, y2, color="#ffd27a"):
    return f'      <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2" stroke-dasharray="4 3"/>\n'


def frame_row(cx, y, color, label):
    return f'      <rect x="{cx - 45}" y="{y}" width="90" height="40" rx="6" fill="{color}"/>\n      <text x="{cx}" y="{y + 58}" text-anchor="middle" fill="#9aa4b2">{label}</text>\n'


def write_frame(slug, title, sub, body, note, look_for, verdict):
    folder = FRAMES / slug
    folder.mkdir(parents=True, exist_ok=True)
    svg = HEAD.format(title=title, sub=sub) + body + NOTE.format(note=note) + TAIL
    (folder / "frame.svg").write_text(svg, encoding="utf-8")
    md = f"""# {title}

**What to look for:** {look_for}

**Looks right or off:** {verdict}

Source mockup drawn from the pass 63 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
"""
    (folder / "note.md").write_text(md, encoding="utf-8")
    return slug, title, look_for, verdict


rows = []

# R01 weak spot tier boost
body = (
    card(24, "before pass 63 - 8% tier tint", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#10141b\"/>\n"
         + ball(110, 112, 24, "#fff8dc")
         + ball(190, 112, 24, "#f1e6ff")
         + ball(260, 112, 24, "#ffffff")
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">obsidian hint is faint on dark Slate</text>\n",
         "weakSpotTierTint 0.08 only")
    + card(384, "after pass 63 - +6% tier boost", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#10141b\"/>\n"
         + ball(110, 112, 25, "#fff3cc")
         + ball(190, 112, 25, "#dcc8ff")
         + ball(260, 112, 25, "#ffffff")
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">total ~14% tier glow on weak spot</text>\n",
         "spotColour:Lerp(profileNow().glow, 0.06) added")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Runs after the 8% pass 62 hint.</text>\n"
         "      <text x=\"18\" y=\"86\">Boost clamp 0 to 0.2.</text>\n"
         "      <text x=\"18\" y=\"108\">Obsidian purple now shows a bit.</text>\n"
         "      <text x=\"18\" y=\"130\">Uranium glow is white, so no tint.</text>\n"
         "      <text x=\"18\" y=\"152\">Still a visual-only Ball part.</text>\n",
         "tier hint reads on dark tiers")
)
rows.append(write_frame("r01-weak-spot-tier-boost", "R01 weak spot tier hint gets a second mix",
    "PickaxeJuice CONFIG weakSpotTierBoost 0.06; weakSpot adds a second mix toward profileNow().glow after the pass 62 8% tier tint.",
    body, "weak spot shows a clearer held-tier hint on dark flat Slate tiers, mainly obsidian purple",
    "The weak spot now takes about 14% tier glow, so the obsidian hint is easier to see on dark Slate. Uranium glow is white, so it stays white.",
    "Looks right in the source mockup. Confirm on obsidian and uranium in Play that the weak spot is not too tinted."))

# R02 weak spot edge white
body = (
    card(24, "before pass 63 - boost can dull white", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#10141b\"/>\n"
         + ball(165, 112, 28, "#dcc8ff")
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">14% purple can look lavender, not white</text>\n",
         "no white restore after boost")
    + card(384, "after pass 63 - 4% warm white edge", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#10141b\"/>\n"
         + ball(165, 112, 28, "#f6ebff")
         + ball(165, 112, 16, "#fffdf6")
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">4% toward 255,248,232 keeps core near white</text>\n",
         "spotColour:Lerp(255,248,232, 0.04)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Edge mix runs after the tier boost.</text>\n"
         "      <text x=\"18\" y=\"86\">Clamp 0 to 0.2.</text>\n"
         "      <text x=\"18\" y=\"108\">Spot still leans to the tier slightly.</text>\n"
         "      <text x=\"18\" y=\"130\">No change to grow or hold.</text>\n"
         "      <text x=\"18\" y=\"152\">Still hides on the breaking blow.</text>\n",
         "tier hint stays, spot still reads white")
)
rows.append(write_frame("r02-weak-spot-edge-white", "R02 weak spot keeps a near-white edge after the boost",
    "PickaxeJuice CONFIG weakSpotEdgeWhite 0.04; weakSpot mixes the boosted colour 4% toward warm white 255,248,232 so the spot stays near white.",
    body, "weak spot keeps a near-white centre on obsidian and other coloured tiers while keeping a hint of tier colour",
    "The 4% warm white edge stops the stronger tier hint from turning the whole spot lavender. It still keeps the tier hint from R01.",
    "Looks right in the source mockup. Check weak spot against bright crystal cyan and obsidian purple in Play."))

# R03 break shade tier boost
body = (
    card(24, "before pass 63 - 10% tier tint", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + shade(105, 74, 56, 86, "#2b2530")
         + shade(165, 74, 56, 86, "#262e2b")
         + shade(225, 74, 56, 86, "#2c2a2a")
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">shade hint is faint on dark rock</text>\n",
         "breakShadeTier 0.10 only")
    + card(384, "after pass 63 - +4% tier boost", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + shade(105, 74, 56, 86, "#352a40")
         + shade(165, 74, 56, 86, "#26352f")
         + shade(225, 74, 56, 86, "#34322f")
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">total ~14% tier glow in break shadow</text>\n",
         "shadeColour:Lerp(profileNow().glow, 0.04) added")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Runs after the 10% pass 62 tier tint.</text>\n"
         "      <text x=\"18\" y=\"86\">Clamp 0 to 0.2.</text>\n"
         "      <text x=\"18\" y=\"108\">Shade stays a dark shadow, not paint.</text>\n"
         "      <text x=\"18\" y=\"130\">Same 0.20 s collapse and 0.06 sink.</text>\n"
         "      <text x=\"18\" y=\"152\">Visual only, one pooled part.</text>\n",
         "break shadow relates to the held tier")
)
rows.append(write_frame("r03-break-shade-tier-boost", "R03 break shade tier hint gets a second mix",
    "PickaxeJuice CONFIG breakShadeTierBoost 0.04; breakShade adds a second mix toward profileNow().glow after the pass 62 10% tier tint.",
    body, "break shadow shows a small held-tier hint on dark rock and flat Slate",
    "Break shade now takes about 14% tier glow, so the held tier colour can read in the dark break flash. It stays darker than the surrounding rock.",
    "Looks right in the source mockup. Check in Play that the shade still reads as shadow on obsidian/uranium."))

# R04 break dust tier tint
body = (
    card(24, "before pass 63 - no tier tint in dust", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 112, 15, "#b3a58f") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">break puff keeps hit/ore/white only</text>\n",
         "break dust ignored tier glow")
    + card(384, "after pass 63 - 5% tier tint", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(64 + i * 50, 112, 15, "#c7adc9") for i in range(4))
         + puff(70, 100, 6, "#e6d0e8")
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">5% toward held tier glow after white</text>\n",
         "dustColour:Lerp(profileNow().glow, 0.05)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Runs after hit tint, ore warm and white.</text>\n"
         "      <text x=\"18\" y=\"86\">Clamp 0 to 0.2.</text>\n"
         "      <text x=\"18\" y=\"108\">Break puff stays warm grey-brown.</text>\n"
         "      <text x=\"18\" y=\"130\">Obsidian and uranium get a hint.</text>\n"
         "      <text x=\"18\" y=\"152\">Still 4 puffs, 0.42 s, separate pool.</text>\n",
         "break dust belongs to the held tier too")
)
rows.append(write_frame("r04-break-dust-tier-tint", "R04 break dust picks up a small tier glow hint",
    "PickaxeJuice CONFIG breakDustTierTint 0.05; breakDust mixes dust colour 5% toward profileNow().glow after the warm white mix.",
    body, "break puffs take a faint held-tier hint and still look like rock dust",
    "Break dust now follows the held tier a little, so the break flash reads with the tier on dark Slate. The mix is small enough to keep dust neutral.",
    "Looks right in the source mockup. Check that the 5% tint does not make dust look coloured on uranium in Play."))

# R05 ore break shade warm
body = (
    card(24, "before pass 63 - same dark shade on ore", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + shade(165, 74, 92, 104, "#302a22")
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">ore break shade had no gold cue</text>\n",
         "breakShade ignored impactOreHit")
    + card(384, "after pass 63 - 10% warm gold on ore", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + shade(165, 74, 92, 104, "#4a3b24")
         + shade(165, 86, 62, 84, "#3a2f1d")
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">10% toward 255,214,120 while impactOreHit</text>\n",
         "oreWarm applied inside breakShade")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Seam break shade stays neutral.</text>\n"
         "      <text x=\"18\" y=\"86\">Ore break reads warmer gold-brown.</text>\n"
         "      <text x=\"18\" y=\"108\">Clamp 0 to 0.3.</text>\n"
         "      <text x=\"18\" y=\"130\">Runs after edge and tier mixes.</text>\n"
         "      <text x=\"18\" y=\"152\">Still dark enough to read as shadow.</text>\n",
         "ore break flash has a warm cue")
)
rows.append(write_frame("r05-ore-break-shade-warm", "R05 ore break shade warms toward gold",
    "PickaxeJuice CONFIG oreBreakShadeWarm 0.10; breakShade checks state.impactOreHit and mixes 10% toward gold 255,214,120 for ore breaks.",
    body, "ore break shadow leans warm gold-brown while seam break shadow stays neutral",
    "Ore breaks now carry a warm cue in the break shade too, matching the pass 62 gold break dust, star, crack and ring. Seam breaks stay neutral.",
    "Looks right in the source mockup. Confirm the ore shade is warm but still shadow in Play."))

# R06 ore impact frame warm
body = (
    card(24, "before pass 63 - same impact frame on ore", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"110\" rx=\"8\" fill=\"#12161d\"/>\n"
         + frame_row(165, 70, "#fff6e4", "screen flash")
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">ore hit had no gold flash</text>\n",
         "impactFrameFlash did not read impactOreHit")
    + card(384, "after pass 63 - 6% ore gold", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"110\" rx=\"8\" fill=\"#12161d\"/>\n"
         + frame_row(165, 70, "#ffe6b8", "warm gold flash")
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">oreFlashWarm = 0.06 toward 255,214,120</text>\n",
         "BackgroundColor3 lerp after frame warm")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Seam hit keeps the same flash.</text>\n"
         "      <text x=\"18\" y=\"86\">Ore hit warms a little toward gold.</text>\n"
         "      <text x=\"18\" y=\"108\">Runs after frameWarm and hot mix.</text>\n"
         "      <text x=\"18\" y=\"130\">Clamp 0 to 0.25.</text>\n"
         "      <text x=\"18\" y=\"152\">Cap 3 frames per second unchanged.</text>\n",
         "whole ore flash reads warm")
)
rows.append(write_frame("r06-ore-impact-frame-warm", "R06 ore impact frame warms toward gold",
    "PickaxeJuice CONFIG oreImpactFrameWarm 0.06; impactFrameFlash reads state.impactOreHit and mixes the frame colour 6% toward gold 255,214,120.",
    body, "ore hit screen flash leans slightly warm gold, seam hit stays the same",
    "The ore screen flash now matches the warmer ore star/crack/ring/break cues. Seam hits are unchanged.",
    "Looks right in the source mockup. Screen flash is brief; check in Play that the 6% gold reads without being garish."))

# R07 ore flag full flash
body = (
    card(24, "before pass 63 - flag only around break", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + puff(66, 92, 11, "#c9b08c")
         + puff(132, 92, 11, "#c9b08c")
         + puff(198, 92, 15, "#ffd678")
         + puff(262, 92, 15, "#ffd678")
         + "      <text x=\"20\" y=\"136\" fill=\"#ef7b7b\">dust, slash, frame, sound saw flag = false</text>\n"
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">set only after dust</text>\n",
         "impactOreHit set late and cleared early")
    + card(384, "after pass 63 - flag spans whole impact", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + puff(66, 90, 12, "#e7c68d")
         + puff(132, 90, 12, "#e7c68d")
         + puff(198, 90, 16, "#ffd678")
         + puff(262, 90, 16, "#ffd678")
         + frame_row(106, 134, "#ffe6b8", "frame")
         + frame_row(214, 134, "#ffd678", "shade")
         + arrow(290, 118, 290, 214)
         + "      <text x=\"20\" y=\"212\" fill=\"#8fd694\">set after oreHit; clear after floatNumber</text>\n",
         "every cue in onImpact sees the ore flag")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Set right after local oreHit.</text>\n"
         "      <text x=\"18\" y=\"86\">Covers star, dust, crack, ring, break, slash,</text>\n"
         "      <text x=\"18\" y=\"108\">sparks, impact frame, sound, shake, weak spot.</text>\n"
         "      <text x=\"18\" y=\"130\">Cleared after floatNumber at the end.</text>\n"
         "      <text x=\"18\" y=\"152\">clearLook still clears it on death/respawn.</text>\n",
         "no break cue sees a stale ore flag")
)
rows.append(write_frame("r07-ore-flag-full-flash", "R07 ore flag covers the whole impact flash",
    "PickaxeJuiceClient onImpact: state.impactOreHit = oreHit is set right after local oreHit, before star and dust, and cleared only at the end after floatNumber; clearLook also clears it.",
    body, "every ore cue in the hit sequence sees the ore flag true; seam cues see false",
    "The ore flag now spans the whole effect sequence, so the impact frame, impact dust, break shade, slash and sound helpers can all read it. It is cleared at the end of onImpact and in clearLook.",
    "Looks right in the source mockup. Check in Play that a seam hit right after an ore hit does not look warm."))

# R08 ore impact dust warm
body = (
    card(24, "before pass 63 - plain dust stayed grey on ore", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 112, 13, "#b9ad99") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">ore warm only in break dust and star</text>\n",
         "impactDust ignored ore flag")
    + card(384, "after pass 63 - 8% ore gold", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 112, 14, "#e3c48e") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">safeColour:Lerp(255,214,120, 0.08)</text>\n",
         "ore impact dust warms in the same hit")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Seam impact dust stays neutral grey.</text>\n"
         "      <text x=\"18\" y=\"86\">Ore impact dust gets 8% gold.</text>\n"
         "      <text x=\"18\" y=\"108\">Clamp 0 to 0.3.</text>\n"
         "      <text x=\"18\" y=\"130\">Runs after hit-colour 20% mix.</text>\n"
         "      <text x=\"18\" y=\"152\">Still 4 puffs, 0.36 s, plain pool.</text>\n",
         "ore hit reads warm from the first dust puff")
)
rows.append(write_frame("r08-ore-impact-dust-warm", "R08 ore impact dust warms toward gold",
    "PickaxeJuice CONFIG oreImpactDustWarm 0.08; impactDust checks state.impactOreHit (now set before dust) and mixes safeColour 8% toward gold 255,214,120.",
    body, "ore impact dust looks warm gold, seam impact dust stays neutral",
    "Plain impact dust now matches the warm ore star, crack, ring and break dust. It uses the earlier ore flag from R07.",
    "Looks right in the source mockup. Confirm ore dust is warm but not orange powder in Play."))

# R09 impact dust white
body = (
    card(24, "before pass 63 - plain dust can sit close to dark rock", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 112, 13, "#a89b87") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">no white lift on plain impact dust</text>\n",
         "safeColour only hit colour 20%")
    + card(384, "after pass 63 - 5% warm white", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 112, 14, "#bdb09b") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">safeColour:Lerp(255,248,236, 0.05)</text>\n",
         "plain puff reads on dark obsidian/uranium rock")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Runs after ore warm mix.</text>\n"
         "      <text x=\"18\" y=\"86\">Clamp 0 to 0.25.</text>\n"
         "      <text x=\"18\" y=\"108\">Dust keeps its hit-colour tint.</text>\n"
         "      <text x=\"18\" y=\"130\">Lift stays 0.08, drift 0.18.</text>\n"
         "      <text x=\"18\" y=\"152\">Plain and break puffs stay in separate pools.</text>\n",
         "plain impact puff is readable on dark rock")
)
rows.append(write_frame("r09-impact-dust-white", "R09 impact dust lifts toward warm white",
    "PickaxeJuice CONFIG impactDustWhite 0.05; impactDust mixes safeColour 5% toward warm white 255,248,236 after the ore warm mix.",
    body, "plain impact puffs read a little brighter on dark rock and flat Slate",
    "Plain impact dust now separates better from dark rock, matching the pass 62 break dust white lift, while keeping hit colour and ore warmth.",
    "Looks right in the source mockup. Check in bright and dim light in Play that the puff is not washed out."))

# R10 slash tail white
body = (
    card(24, "before pass 63 - tail stays only hot colour", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#10141b\"/>\n"
         + arc(165, 130, 84, "#ffb45e", 16)
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">trailing tail fades without a white lift</text>\n",
         "no white on tail")
    + card(384, "after pass 63 - 4% white on tail", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#10141b\"/>\n"
         + arc(165, 130, 84, "#ffc27a", 16)
         + arc(165, 130, 84, "#fff3df", 5, -70, -35)
         + "      <text x=\"20\" y=\"180\" fill=\"#8fd694\">(1 - t) * tailWhite 0.04 toward 255,248,232</text>\n",
         "trailing end reads on dark rock")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Tail white runs after tail heat.</text>\n"
         "      <text x=\"18\" y=\"86\">Clamp 0 to 0.2.</text>\n"
         "      <text x=\"18\" y=\"108\">Tail alpha and tail glow unchanged.</text>\n"
         "      <text x=\"18\" y=\"130\">Crescent still 1.0 s, one per swing.</text>\n"
         "      <text x=\"18\" y=\"152\">No Trail, Aura or Attachment.</text>\n",
         "tail reads on dark rock, not washed out")
)
rows.append(write_frame("r10-slash-tail-white", "R10 slash tail picks up a small white lift",
    "PickaxeJuice CONFIG slashTailWhite 0.04; slash mixes the trailing tail colour (1 - t) * 0.04 toward warm white 255,248,232 after the tail heat mix.",
    body, "trailing slash tail stays readable on dark rock as it lingers and fades",
    "The slash tail now has a small white lift after tail heat, so the fading end holds on dark rock. Rim, lead and core whites remain separate.",
    "Looks right in the source mockup. Check the four small white lifts together still read as one tier-coloured slash in Play."))

# R11 break shade hold
body = (
    card(24, "before pass 63 - shade collapses at once", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + shade(70, 78, 44, 78, "#332c22")
         + shade(130, 94, 38, 62, "#2c261d", 0.85)
         + shade(190, 110, 30, 46, "#251f18", 0.6)
         + shade(244, 124, 20, 30, "#1d1813", 0.35)
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">time 0 -&gt; 0.20 s: sinks and shrinks</text>\n",
         "no hold before collapse")
    + card(384, "after pass 63 - hold 15% first", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + shade(70, 78, 46, 80, "#332c22")
         + shade(124, 78, 46, 80, "#332c22")
         + shade(186, 104, 36, 58, "#2c261d", 0.8)
         + shade(242, 118, 26, 42, "#251f18", 0.55)
         + "      <rect x=\"40\" y=\"166\" width=\"58\" height=\"10\" fill=\"#ffd27a\" opacity=\"0.8\"/>\n"
         + "      <text x=\"104\" y=\"175\" fill=\"#ffd27a\">hold ~0.03 s</text>\n"
         + "      <text x=\"20\" y=\"194\" fill=\"#8fd694\">total 0.23 s, same height then width</text>\n",
         "TweenInfo delayTime = seconds * 0.15")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Hold = 15% of 0.20 s = 0.03 s.</text>\n"
         "      <text x=\"18\" y=\"86\">Clamp 0 to 0.5.</text>\n"
         "      <text x=\"18\" y=\"108\">Height tween waits for hold.</text>\n"
         "      <text x=\"18\" y=\"130\">Width tween and cleanup wait too.</text>\n"
         "      <text x=\"18\" y=\"152\">Still sinks 0.06 and resets to PARK.</text>\n",
         "shade holds visible a moment before collapse")
)
rows.append(write_frame("r11-break-shade-hold", "R11 break shade holds before it collapses",
    "PickaxeJuice CONFIG breakShadeHold 0.15; breakShade delays the height tween by seconds * hold via TweenInfo delayTime and delays the width step and cleanup by holdDelay.",
    body, "break shadow holds full size for a blink (about 0.03 s) before it sinks and collapses",
    "The break shadow is readable for one short beat before the height-then-width collapse starts. Life grows from 0.20 s to 0.23 s, still short for swing cadence.",
    "Looks right in the source mockup. Check in Play that the extra 0.03 s does not smear into the next quick swing."))

# R12 break dust hold
body = (
    card(24, "before pass 63 - puffs drift at once", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + puff(80, 100, 15, "#b3a58f")
         + puff(140, 118, 15, "#b3a58f", 0.7)
         + puff(200, 132, 15, "#b3a58f", 0.45)
         + puff(250, 142, 15, "#b3a58f", 0.25)
         + "      <text x=\"20\" y=\"180\" fill=\"#9aa4b2\">time 0 -&gt; 0.42 s: drift starts at once</text>\n",
         "no hold before drift")
    + card(384, "after pass 63 - hold 8% first", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + puff(70, 100, 16, "#b3a58f")
         + puff(118, 104, 16, "#b3a58f")
         + puff(190, 122, 15, "#b3a58f", 0.7)
         + puff(250, 134, 14, "#b3a58f", 0.4)
         + "      <rect x=\"40\" y=\"156\" width=\"46\" height=\"10\" fill=\"#ffd27a\" opacity=\"0.8\"/>\n"
         + "      <text x=\"92\" y=\"165\" fill=\"#ffd27a\">hold ~0.034 s</text>\n"
         + "      <text x=\"20\" y=\"194\" fill=\"#8fd694\">total 0.454 s, then drift and fade</text>\n",
         "TweenInfo delayTime = seconds * 0.08")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Hold = 8% of 0.42 s = 0.034 s.</text>\n"
         "      <text x=\"18\" y=\"86\">Clamp 0 to 0.2.</text>\n"
         "      <text x=\"18\" y=\"108\">Cleanup and reset wait too.</text>\n"
         "      <text x=\"18\" y=\"130\">Separate HG_BreakDust pool kept.</text>\n"
         "      <text x=\"18\" y=\"152\">Plain impact dust not affected.</text>\n",
         "break puffs hold a beat before drifting")
)
rows.append(write_frame("r12-break-dust-hold", "R12 break dust holds before it drifts",
    "PickaxeJuice CONFIG breakDustHold 0.08; breakDust delays the drift/fade tween by seconds * hold via TweenInfo delayTime and delays cleanup/reset by holdDelay.",
    body, "break puffs stay near the hit point for a blink (about 0.034 s) before drifting out and fading",
    "Break dust gets a short hold so the four puffs read as a burst before the drift starts. Life grows from 0.42 s to 0.454 s, still short.",
    "Looks right in the source mockup. Confirm in Play that the hold reads as a puff, not a frozen frame."))

notes = "# Pickaxe feel pass 63 proof frames\n\nSource-based SVG mockups drawn from the pass 63 code values. Not live Studio Play screenshots.\n\n"
for slug, title, look_for, verdict in rows:
    notes += f"- `{slug}`: {look_for} - {verdict}\n"
(ROOT / "NOTES.md").write_text(notes, encoding="utf-8")

look_body = (
    card(24, "tier hints on dark tiers", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#10141b\"/>\n"
         + ball(78, 104, 21, "#f3e1ff")
         + ball(150, 104, 21, "#f6ebff")
         + shade(226, 72, 48, 74, "#352a40")
         + "      <text x=\"20\" y=\"168\" fill=\"#8fd694\">weak spot ~14% + 4% white edge</text>\n"
         + "      <text x=\"20\" y=\"188\" fill=\"#8fd694\">break shade ~14% tier, dust 5% tier</text>\n"
         + "      <text x=\"20\" y=\"208\" fill=\"#9aa4b2\">reads on flat Slate obsidian/uranium</text>\n",
         "tier hint is visible on dark tiers, spot stays white")
    + card(384, "ore flag covers whole flash", "      <rect x=\"20\" y=\"44\" width=\"290\" height=\"150\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "      <text x=\"32\" y=\"68\" fill=\"#8fd694\">set after oreHit -&gt;</text>\n"
         + "      <text x=\"32\" y=\"88\">star, dust, crack, ring, break dust,</text>\n"
         + "      <text x=\"32\" y=\"106\">break shade, slash, sparks, screen</text>\n"
         + "      <text x=\"32\" y=\"124\">frame, sound, shake, weak spot</text>\n"
         + "      <text x=\"32\" y=\"144\" fill=\"#8fd694\">-&gt; clear after floatNumber</text>\n"
         + "      <text x=\"32\" y=\"174\" fill=\"#9aa4b2\">clearLook also clears it</text>\n",
         "every cue sees the ore flag for the whole hit")
    + card(744, "ore cues warm, seam cues stay neutral", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"125\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "      <text x=\"32\" y=\"74\" fill=\"#9aa4b2\">seam:</text>\n"
         + puff(106, 68, 10, "#b6aa96") + puff(138, 68, 10, "#b6aa96")
         + shade(200, 50, 36, 42, "#2c2721")
         + frame_row(262, 52, "#fff6e4", "")
         + "      <text x=\"32\" y=\"132\" fill=\"#ffd27a\">ore:</text>\n"
         + puff(106, 126, 11, "#e3c48e") + puff(138, 126, 11, "#e3c48e")
         + shade(200, 108, 36, 42, "#4a3b24")
         + frame_row(262, 110, "#ffe6b8", "")
         + "      <text x=\"20\" y=\"190\" fill=\"#9aa4b2\">dust +8% gold, frame +6% gold, shade +10% gold</text>\n",
         "ore hit reads warm from first puff to break")
)
(ROOT / "look-check.svg").write_text(
    HEAD.format(title="Pickaxe feel pass 63 look check", sub="Compare the code look against the expected pickaxe feel on dark tiers and ore hits. Source mockup, not live Play.")
    + look_body
    + NOTE.format(note="tier hints read on dark tiers, ore flag covers the whole hit, ore cues warm and seam cues stay neutral")
    + TAIL,
    encoding="utf-8",
)

look_md = """# Pickaxe feel pass 63 look check

Source-based look review against the pass 63 code, `docs/PICKAXE-SHAPE.md` and the tier look table. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Tier hints read on dark flat Slate tiers.** Pass 62's 8%/10% tier mixes were small on dark obsidian/uranium Slate. Pass 63 adds a second mix: weak spot +6% (`weakSpotTierBoost = 0.06`, about 14% total) then a 4% warm white edge (`weakSpotEdgeWhite = 0.04`) so the spot keeps a near-white read; break shade +4% (`breakShadeTierBoost = 0.04`, about 14% total); break dust gets 5% tier glow (`breakDustTierTint = 0.05`).
- **`impactOreHit` covers the whole flash.** `state.impactOreHit = oreHit` now sits right after `local oreHit = _tier == "ore"`, before the impact star and dust. It is cleared only at the end of `onImpact` after `floatNumber`, and still in `clearLook`. Every cue helper in the sequence, including the impact frame, impact dust, break shade, slash, sound and shake, sees the correct ore state.
- **Ore cues read warm from the first puff to the break.** Impact dust warms 8% toward gold (`oreImpactDustWarm = 0.08`), impact frame warms 6% (`oreImpactFrameWarm = 0.06`), break shade warms 10% (`oreBreakShadeWarm = 0.10`). Seam hits stay neutral.
- **Plain impact dust reads on dark rock.** `impactDustWhite = 0.05` lifts plain puffs toward warm white, matching the pass 62 break dust lift. The two dust pools stay separate.
- **Slash tail reads on dark rock.** `slashTailWhite = 0.04` lifts the trailing tail after tail heat. Rim, lead, core and tail lifts stay small; the arc is still one per swing for 1.0 s with no Trail, Aura or Attachment.
- **Break cues hold one beat.** Break shade holds 15% of its 0.20 s (about 0.03 s) before its height-then-width collapse via TweenInfo delay time; break dust holds 8% of its 0.42 s (about 0.034 s) before drifting. Cleanup and reset delays include the hold.

## Still weird or worth a look (not changed in pass 63)

1. **All eight tiers share one CC0 silhouette.** `steel`, `titanium`, `obsidian` and `void` are still Option A copies of `starter`. Per-tier blades need Option C re-exports. Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`.** That removes the cloned `SurfaceAppearance` and leaves flat `Slate` + trim. Pass 63 tunes the effects to read on that surface but does not change it.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content, untouched.
4. **New watch items.** The stronger tier mixes (about 14% on weak spot and break shade) may look too purple on obsidian or too grey on uranium; check in Play. The ore flag now spans the whole `onImpact` call and is cleared at the end and in `clearLook`; confirm a seam hit straight after an ore hit does not look warm. Break holds add about 0.03 s to shade and 0.034 s to dust; confirm this does not smear into a fast next swing.
5. **Weak spot, break cues and ore flavours are visual only.** No damage, seam health, drops or protected `Pickaxe.luau` behaviour changed.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
"""
(ROOT / "LOOK-CHECK.md").write_text(look_md, encoding="utf-8")

proof = """# Pickaxe feel pass 63 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `weakSpotTierBoost = 0.06`: second tier glow mix after the pass 62 8% hint (about 14% total).
2. `weakSpotEdgeWhite = 0.04`: warm white edge after the tier boost so the spot stays near white.
3. `breakShadeTierBoost = 0.04`: second tier glow mix after the pass 62 10% hint (about 14% total).
4. `breakDustTierTint = 0.05`: break dust picks up 5% held tier glow after the warm white mix.
5. `oreBreakShadeWarm = 0.10`: ore break shade warms 10% toward gold while `state.impactOreHit` is set.
6. `oreImpactFrameWarm = 0.06`: ore impact frame warms 6% toward gold while `state.impactOreHit` is set.
7. `state.impactOreHit` lifecycle: set right after `local oreHit`, cleared at the end of `onImpact` after `floatNumber`, also cleared in `clearLook`; covers the whole impact flash.
8. `oreImpactDustWarm = 0.08`: impact dust warms 8% toward gold on ore.
9. `impactDustWhite = 0.05`: plain impact dust lifts 5% toward warm white.
10. `slashTailWhite = 0.04`: slash tail lifts 4% toward warm white after tail heat.
11. `breakShadeHold = 0.15`: break shade holds 15% of its 0.20 s before collapsing; width step and cleanup wait.
12. `breakDustHold = 0.08`: break dust holds 8% of its 0.42 s before drifting; cleanup and reset wait.

New print: `[Juice] feel pass 63 ready: weak spot tier boost/edge white, shade tier boost/ore warm/hold, break dust tier tint/hold, ore flag full flash, impact dust warm/white, slash tail white`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-weak-spot-tier-boost
- r02-weak-spot-edge-white
- r03-break-shade-tier-boost
- r04-break-dust-tier-tint
- r05-ore-break-shade-warm
- r06-ore-impact-frame-warm
- r07-ore-flag-full-flash
- r08-ore-impact-dust-warm
- r09-impact-dust-white
- r10-slash-tail-white
- r11-break-shade-hold
- r12-break-dust-hold

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass63.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass63_base.py` 3 tests OK first.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1621 OK (skipped 211).
- Movement: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`, `test_locomotion_owner` with pass 63 base 65 tests OK.
- BETA and map copies byte-identical (`cmp`).
"""
(ROOT / "proof.md").write_text(proof, encoding="utf-8")
print("wrote", len(rows), "frames + notes, NOTES.md, look-check.svg, LOOK-CHECK.md, proof.md")
