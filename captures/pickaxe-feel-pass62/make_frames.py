"""Generate pass 62 proof frame mockups and notes (TEST ONLY, source-based, not live Play screenshots)."""
from __future__ import annotations
from pathlib import Path

ROOT = Path("captures/pickaxe-feel-pass62")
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


def ball(cx, cy, r, color, stroke="none"):
    return f'      <circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" stroke="{stroke}" stroke-width="2"/>\n'


def puff(cx, cy, r, color, dx=0, dy=0):
    return f'      <circle cx="{cx + dx}" cy="{cy + dy}" r="{r}" fill="{color}" opacity="0.85"/>\n'


def shade(cx, y, w, h, color):
    return f'      <rect x="{cx - w / 2}" y="{y}" width="{w}" height="{h}" rx="3" fill="{color}"/>\n'


def arc(cx, cy, r, color, width=14, a0=-70, a1=70):
    import math
    x0 = cx + r * math.cos(math.radians(a0))
    y0 = cy + r * math.sin(math.radians(a0))
    x1 = cx + r * math.cos(math.radians(a1))
    y1 = cy + r * math.sin(math.radians(a1))
    return f'      <path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 0 1 {x1:.0f} {y1:.0f}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" opacity="0.9"/>\n'


def arrow(x1, y1, x2, y2, color="#ffd27a"):
    return f'      <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2" stroke-dasharray="4 3"/>\n'


def write_frame(slug, title, sub, body, note, look_for, verdict):
    folder = FRAMES / slug
    folder.mkdir(parents=True, exist_ok=True)
    svg = HEAD.format(title=title, sub=sub) + body + NOTE.format(note=note) + TAIL
    (folder / "frame.svg").write_text(svg, encoding="utf-8")
    md = f"""# {title}

**What to look for:** {look_for}

**Looks right or off:** {verdict}

Source mockup drawn from the pass 62 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
"""
    (folder / "note.md").write_text(md, encoding="utf-8")
    return slug, title, look_for, verdict


rows = []

# R01 separate break dust pool
body = (
    card(24, "before pass 62 - one dust pool", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 105, 14, "#8f8577", dx=(i % 2) * 14, dy=(i // 2) * 12) for i in range(4))
         + "      <text x=\"20\" y=\"196\" fill=\"#ef7b7b\">4 HG_HitDust parts shared</text>\n",
         "impact and break use the same 4 parts")
    + card(384, "after pass 62 - two dust pools", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"120\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 96, 13, "#c9b08c", dx=(i % 2) * 10, dy=(i // 2) * 10) for i in range(4))
         + "      <text x=\"20\" y=\"184\" fill=\"#8fd694\">HG_HitDust x4 (plain impact)</text>\n"
         + "      <rect x=\"20\" y=\"192\" width=\"290\" height=\"42\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 214, 15, "#a89278") for i in range(4))
         + "      <text x=\"196\" y=\"209\" fill=\"#8fd694\">HG_BreakDust x4</text>\n",
         "made.breakDust stays separate in ensurePool")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Break dust pool is created once.</text>\n"
         "      <text x=\"18\" y=\"86\">Destroyed with the old pool on rebuild.</text>\n"
         "      <text x=\"18\" y=\"108\">Cleared on death or respawn.</text>\n"
         "      <text x=\"18\" y=\"130\">Guarded by poolIntact like the others.</text>\n"
         "      <text x=\"18\" y=\"152\">Pool size follows breakDustCount (4).</text>\n",
         "separate parts, no shared slots")
)
rows.append(write_frame("r01-break-dust-pool", "R01 break dust gets its own pool",
    "PickaxeJuiceClient ensurePool: HG_BreakDust x4 in made.breakDust, guarded by poolIntact, destroyed with old pool and reset by clearLook.",
    body, "four HG_HitDust parts and four separate HG_BreakDust parts exist",
    "Break dust no longer shares parts with plain impact dust; both pools are built, guarded, cleared and destroyed together.",
    "Looks right in the source mockup. Live Play check is still needed to confirm no leftover parts after respawn."))

# R02 break dust writes own pool
body = (
    card(24, "before pass 62 - break replaces impact", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"110\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(70 + i * 52, 95, 15, "#a89278") for i in range(4))
         + "      <text x=\"20\" y=\"180\" fill=\"#ef7b7b\">plain puffs cancelled by breakDust</text>\n",
         "breakDust took made.dust slots")
    + card(384, "after pass 62 - both play", "      <rect x=\"20\" y=\"44\" width=\"290\" height=\"78\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(68 + i * 56, 74, 11, "#c9b08c") for i in range(4))
         + "      <text x=\"20\" y=\"116\" fill=\"#9aa4b2\">HG_HitDust: smaller plain impact puff</text>\n"
         + "      <rect x=\"20\" y=\"132\" width=\"290\" height=\"96\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(64 + i * 56, 172, 17, "#a89278") for i in range(4))
         + "      <text x=\"20\" y=\"214\" fill=\"#8fd694\">HG_BreakDust: wider break puff</text>\n",
         "breakDust now uses made.breakDust")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Plain impact dust keeps its tween.</text>\n"
         "      <text x=\"18\" y=\"86\">Break dust plays beside it, not over it.</text>\n"
         "      <text x=\"18\" y=\"108\">Same 0.42 s break fade and 0.36 s dust fade.</text>\n"
         "      <text x=\"18\" y=\"130\">onImpact still calls dust, then break dust.</text>\n"
         "      <text x=\"18\" y=\"152\">Weak spot still hides on the breaking blow.</text>\n",
         "no cancelled plain dust tween")
)
rows.append(write_frame("r02-break-dust-own-pool", "R02 break dust writes only its own pool",
    "PickaxeJuiceClient.breakDust: reads made.breakDust, count clamped to 4 break parts; plain impact dust is left alone in made.dust.",
    body, "plain puff and break puff both visible on a breaking blow",
    "The break puffs no longer replace the plain impact puffs. Each pool keeps its own tween and token.",
    "Looks right in the source mockup. Pass 60/61 pins still hold; live Play check on a breaking blow is owed."))

# R03 break dust tint
body = (
    card(24, "before pass 62 - flat grey dust", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(72 + i * 50, 110, 16, "#968a7a") for i in range(4))
         + "      <text x=\"20\" y=\"196\" fill=\"#9aa4b2\">seam break and ore break look the same</text>\n",
         "colour argument was ignored (_colour)")
    + card(384, "after pass 62 - tinted toward hit colour", "      <rect x=\"20\" y=\"50\" width=\"140\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(46 + (i % 2) * 44, 94 + (i // 2) * 38, 13, "#a39a8d") for i in range(4))
         + "      <text x=\"20\" y=\"196\" fill=\"#9aa4b2\">seam: soft neutral</text>\n"
         + "      <rect x=\"170\" y=\"50\" width=\"140\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(196 + (i % 2) * 44, 94 + (i // 2) * 38, 13, "#d7a65b") for i in range(4))
         + "      <text x=\"170\" y=\"196\" fill=\"#ffd27a\">ore: warm gold tint</text>\n",
         "dustColour = dustColour:Lerp(colour, 0.18)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Base dust colour stays 150,138,122.</text>\n"
         "      <text x=\"18\" y=\"86\">18% mix toward the hit colour.</text>\n"
         "      <text x=\"18\" y=\"108\">Bad or missing colour is skipped safely.</text>\n"
         "      <text x=\"18\" y=\"130\">Bounds: 0 to 0.5 clamp.</text>\n"
         "      <text x=\"18\" y=\"152\">Visual only, no game data.</text>\n",
         "subtle tint on ore, neutral on seam")
)
rows.append(write_frame("r03-break-dust-tint", "R03 break dust picks up the hit colour",
    "PickaxeJuice CONFIG breakDustTint 0.18; PickaxeJuiceClient.breakDust mixes dust colour toward the hit colour when it is a valid Color3.",
    body, "ore break dust leans warm gold, seam break stays neutral",
    "The break puff now carries the seam or ore colour a little, so it reads with the hit. No colour change for bad input.",
    "Looks right in the source mockup. Values are modest; confirm the ore warm tint is visible on dark rock in Play."))

# R04 ore break dust warm
body = (
    card(24, "before pass 62 - ore break same as seam", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(72 + i * 50, 110, 15, "#b3a081") for i in range(4))
         + "      <text x=\"20\" y=\"196\" fill=\"#9aa4b2\">no ore flag reached breakDust</text>\n",
         "state.impactOreHit did not exist")
    + card(384, "after pass 62 - ore break warms", "      <rect x=\"20\" y=\"50\" width=\"140\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "      <text x=\"36\" y=\"74\" fill=\"#9aa4b2\">seam break</text>\n"
         + "".join(puff(50 + (i % 2) * 40, 104 + (i // 2) * 36, 12, "#b5a487") for i in range(4))
         + "      <rect x=\"170\" y=\"50\" width=\"140\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "      <text x=\"188\" y=\"74\" fill=\"#ffd27a\">ore break +gold</text>\n"
         + "".join(puff(200 + (i % 2) * 40, 104 + (i // 2) * 36, 12, "#ffd678") for i in range(4))
         + arrow(150, 124, 170, 124)
         + "      <text x=\"20\" y=\"196\" fill=\"#8fd694\">oreBreakDustWarm 0.12 toward 255,214,120</text>\n",
         "state.impactOreHit set around break block")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">onImpact sets impactOreHit = oreHit.</text>\n"
         "      <text x=\"18\" y=\"86\">Reset after break block and in clearLook.</text>\n"
         "      <text x=\"18\" y=\"108\">breakDust checks state.impactOreHit == true.</text>\n"
         "      <text x=\"18\" y=\"130\">Ore mix 0 to 0.4 clamp.</text>\n"
         "      <text x=\"18\" y=\"152\">Seams keep oreWarm at zero.</text>\n",
         "ore cue reads apart from seam")
)
rows.append(write_frame("r04-ore-break-dust-warm", "R04 ore break dust reads warm gold",
    "PickaxeJuice CONFIG oreBreakDustWarm 0.12; onImpact sets state.impactOreHit = oreHit around the break cue and breakDust mixes ore puffs toward gold.",
    body, "ore break puffs look warmer gold than seam break puffs",
    "The ore break cue now differs from a seam break in colour, and the flag is cleared after the break block and on clearLook.",
    "Looks right in the source mockup. Confirm on a real ore node vs a seam in Play; visual only."))

# R05 weak spot white core
body = (
    card(24, "before pass 62 - tinted ball only", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + ball(165, 112, 26, "#e8dcc0")
         + "      <text x=\"20\" y=\"196\" fill=\"#9aa4b2\">dim on dark obsidian/uranium Slate</text>\n",
         "no white core mix")
    + card(384, "after pass 62 - white core", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + ball(165, 112, 34, "#fffdf5", "#ffd27a")
         + "      <circle cx=\"165\" cy=\"112\" r=\"22\" fill=\"#ffffff\" opacity=\"0.9\"/>\n"
         + "      <text x=\"20\" y=\"196\" fill=\"#8fd694\">22% mix toward pure white</text>\n",
         "spotColour:Lerp(255,255,255, core = 0.22)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Stays a Neon Ball part.</text>\n"
         "      <text x=\"18\" y=\"86\">White core added after hit-colour tint.</text>\n"
         "      <text x=\"18\" y=\"108\">Clamp 0 to 0.6, default 0.22.</text>\n"
         "      <text x=\"18\" y=\"130\">Still hides on the breaking blow.</text>\n"
         "      <text x=\"18\" y=\"152\">Visual only, no damage change.</text>\n",
         "bright readable spot on dark rock")
)
rows.append(write_frame("r05-weak-spot-white", "R05 weak spot keeps a white core",
    "PickaxeJuice CONFIG weakSpotWhite 0.22; weakSpot mixes the spot colour 22% toward white after the hit-colour tint so it reads on dark or flat Slate rock.",
    body, "weak spot centre looks near white, not muddy, on dark rock",
    "The spot stays bright and distinct against dark obsidian/uranium Slate and against tinted ore. It is still a visual-only Ball part.",
    "Looks right in the source mockup. Live Play check on dark rock is owed."))

# R06 weak spot tier tint
body = (
    card(24, "before pass 62 - no tier colour", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + ball(165, 112, 28, "#fffdf5")
         + "      <text x=\"20\" y=\"196\" fill=\"#9aa4b2\">same spot on every tier</text>\n",
         "profileNow() not read in weakSpot")
    + card(384, "after pass 62 - 8% tier glow tint", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + ball(110, 112, 26, "#fff4c8")
         + ball(165, 112, 26, "#d9f7e2")
         + ball(220, 112, 26, "#cfe2ff")
         + "      <text x=\"20\" y=\"196\" fill=\"#8fd694\">wood / uranium / obsidian tier hints</text>\n",
         "spotColour:Lerp(profileNow().glow, 0.08)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Tier glow comes from pickNow() profile.</text>\n"
         "      <text x=\"18\" y=\"86\">8% mix keeps the spot near white.</text>\n"
         "      <text x=\"18\" y=\"108\">Clamp 0 to 0.3.</text>\n"
         "      <text x=\"18\" y=\"130\">Runs after the white core.</text>\n"
         "      <text x=\"18\" y=\"152\">No new asset, no Trail or Aura.</text>\n",
         "subtle tier hint, still bright")
)
rows.append(write_frame("r06-weak-spot-tier-tint", "R06 weak spot picks up the held tier glow",
    "PickaxeJuice CONFIG weakSpotTierTint 0.08; weakSpot mixes the spot colour 8% toward profileNow().glow after the white core.",
    body, "weak spot carries a slight held-tier hint but stays near white",
    "The spot stays readable and now relates to the held tier tint, including obsidian and uranium. Mix is small and clamped.",
    "Looks right in the source mockup. On very dark tier glow the 8% hint may be hard to see; confirm in Play."))

# R07 weak spot hold
body = (
    card(24, "before pass 62 - instant fade", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "      <line x1=\"40\" y1=\"180\" x2=\"290\" y2=\"180\" stroke=\"#5d6b80\"/>\n"
         "      <circle cx=\"70\" cy=\"130\" r=\"20\" fill=\"#fffdf5\" opacity=\"0.95\"/>\n"
         "      <circle cx=\"140\" cy=\"146\" r=\"14\" fill=\"#fffdf5\" opacity=\"0.5\"/>\n"
         "      <circle cx=\"210\" cy=\"160\" r=\"8\" fill=\"#fffdf5\" opacity=\"0.2\"/>\n"
         + "      <text x=\"20\" y=\"204\" fill=\"#9aa4b2\">time 0 -&gt; 0.55 s: fades from once</text>\n",
         "fade starts at once")
    + card(384, "after pass 62 - hold then fade", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "      <line x1=\"40\" y1=\"180\" x2=\"290\" y2=\"180\" stroke=\"#5d6b80\"/>\n"
         "      <rect x=\"40\" y=\"168\" width=\"52\" height=\"12\" fill=\"#ffd27a\" opacity=\"0.8\"/>\n"
         "      <text x=\"42\" y=\"202\" fill=\"#ffd27a\">hold ~0.10 s</text>\n"
         + "      <circle cx=\"70\" cy=\"130\" r=\"20\" fill=\"#fffdf5\" opacity=\"0.95\"/>\n"
         "      <circle cx=\"130\" cy=\"130\" r=\"20\" fill=\"#fffdf5\" opacity=\"0.95\"/>\n"
         "      <circle cx=\"200\" cy=\"144\" r=\"14\" fill=\"#fffdf5\" opacity=\"0.55\"/>\n"
         "      <circle cx=\"258\" cy=\"158\" r=\"8\" fill=\"#fffdf5\" opacity=\"0.2\"/>\n"
         + "      <text x=\"20\" y=\"218\" fill=\"#8fd694\">0.55 s fade delayed by 18% (0.099 s)</text>\n",
         "TweenInfo delayTime = seconds * hold")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Hold = 18% of weakSpotSeconds.</text>\n"
         "      <text x=\"18\" y=\"86\">Clamp 0 to 0.5.</text>\n"
         "      <text x=\"18\" y=\"108\">Cleanup waits seconds + holdDelay + 0.05.</text>\n"
         "      <text x=\"18\" y=\"130\">Total life 0.55 + 0.099 = 0.649 s.</text>\n"
         "      <text x=\"18\" y=\"152\">Short enough for ore/swing cadence.</text>\n",
         "spot holds bright, then fades")
)
rows.append(write_frame("r07-weak-spot-hold", "R07 weak spot holds before it fades",
    "PickaxeJuice CONFIG weakSpotHold 0.18; weakSpot delays the fade tween by seconds * hold (TweenInfo delayTime) and cleans up after seconds + holdDelay + 0.05.",
    body, "weak spot stays at full size and brightness briefly before fading",
    "The weak spot is easier to read because it holds for about 0.10 s at 0.55 s life, then fades in the same shape. Cleanup waits for the delayed tween.",
    "Looks right in the source mockup. Check that the held spot does not linger over the next swing in Play."))

# R08 break shade edge
body = (
    card(24, "before pass 62 - near-black shade", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + shade(165, 74, 92, 110, "#17130f")
         + "      <text x=\"20\" y=\"196\" fill=\"#ef7b7b\">shade blends into dark rock</text>\n",
         "shade colour 26,22,18")
    + card(384, "after pass 62 - warm grey edge", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + shade(165, 74, 92, 110, "#2c251d")
         + shade(165, 84, 70, 90, "#211b15")
         + "      <text x=\"20\" y=\"196\" fill=\"#8fd694\">12% toward 92,82,70 on the edge</text>\n",
         "shadeColour:Lerp(92,82,70, 0.12)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Still collapses height first, then width.</text>\n"
         "      <text x=\"18\" y=\"86\">Still sinks 0.06 as it shrinks.</text>\n"
         "      <text x=\"18\" y=\"108\">Edge mix clamp 0 to 0.4.</text>\n"
         "      <text x=\"18\" y=\"130\">Shade is darker than the rock around it.</text>\n"
         "      <text x=\"18\" y=\"152\">No opaque black box; alpha stays 0.35.</text>\n",
         "dark shade still reads as shadow, not a hole")
)
rows.append(write_frame("r08-break-shade-edge", "R08 break shade edge lifts off dark rock",
    "PickaxeJuice CONFIG breakShadeEdge 0.12; breakShade mixes its dark colour 12% toward warm grey 92,82,70 before it draws.",
    body, "dark break shade looks like a shadow on dark rock, not an invisible or black hole",
    "The shade has a slightly warmer grey tone so its edge separates from dark rock while staying a dark shadow.",
    "Looks right in the source mockup. Because the mix is small, confirm in Play that it still reads as shadow and not grey paint."))

# R09 break shade tier
body = (
    card(24, "before pass 62 - same shade for every tier", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + shade(165, 74, 92, 110, "#2c251d")
         + "      <text x=\"20\" y=\"196\" fill=\"#9aa4b2\">no held tier glow in the shade</text>\n",
         "shade colour only edged")
    + card(384, "after pass 62 - 10% tier glow tint", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + shade(110, 80, 62, 96, "#3a2e1c")
         + shade(165, 80, 62, 96, "#293322")
         + shade(220, 80, 62, 96, "#262d38")
         + "      <text x=\"20\" y=\"196\" fill=\"#8fd694\">wood / uranium / obsidian hints</text>\n",
         "shadeColour:Lerp(profileNow().glow, 0.10)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Runs after the warm grey edge mix.</text>\n"
         "      <text x=\"18\" y=\"86\">10% tier glow, clamp 0 to 0.3.</text>\n"
         "      <text x=\"18\" y=\"108\">Same collapse timing 0.20 s.</text>\n"
         "      <text x=\"18\" y=\"130\">Flat Slate obsidian/uranium now get a hint.</text>\n"
         "      <text x=\"18\" y=\"152\">Shade stays dark enough to read as shadow.</text>\n",
         "shade belongs to the held tier")
)
rows.append(write_frame("r09-break-shade-tier", "R09 break shade picks up the held tier glow",
    "PickaxeJuice CONFIG breakShadeTier 0.10; breakShade mixes 10% of profileNow().glow after the warm grey edge mix, so break shadow follows the held tier tint.",
    body, "break shade has a slight held-tier tint while staying a dark shadow",
    "The break shadow is no longer a flat black patch across all tiers; it picks up a subtle tier glow hint, which helps on flat Slate obsidian/uranium.",
    "Looks right in the source mockup. Check in Play that the shade still reads as shadow on flat Slate tiers."))

# R10 break dust white
body = (
    card(24, "before pass 62 - mid grey puff", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(72 + i * 50, 110, 15, "#9d8f7c") for i in range(4))
         + "      <text x=\"20\" y=\"196\" fill=\"#9aa4b2\">puff can sit close to dark rock</text>\n",
         "no warm white lift")
    + card(384, "after pass 62 - 6% warm white", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(72 + i * 50, 110, 16, "#b3a58f") for i in range(4))
         + "      <circle cx=\"122\" cy=\"110\" r=\"10\" fill=\"#c9bca8\" opacity=\"0.8\"/>\n"
         + "      <text x=\"20\" y=\"196\" fill=\"#8fd694\">6% toward 255,248,236</text>\n",
         "dustColour:Lerp(255,248,236, 0.06)")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Applied after hit-colour and ore warm.</text>\n"
         "      <text x=\"18\" y=\"86\">Clamp 0 to 0.3.</text>\n"
         "      <text x=\"18\" y=\"108\">Break dust stays 4 puffs, 0.42 s.</text>\n"
         "      <text x=\"18\" y=\"130\">Still drifts 0.22, lifts 0.10.</text>\n"
         "      <text x=\"18\" y=\"152\">No change to plain impact dust.</text>\n",
         "puff reads on dark obsidian/uranium rock")
)
rows.append(write_frame("r10-break-dust-white", "R10 break dust lifts toward warm white",
    "PickaxeJuice CONFIG breakDustWhite 0.06; breakDust mixes 6% toward warm white 255,248,236 after the hit colour and ore warm mixes.",
    body, "break puffs read a little brighter on dark rock",
    "Break dust now separates a bit better from dark rock and flat Slate while keeping its hit colour and ore warmth.",
    "Looks right in the source mockup. The 6% lift is small; check it is not lost in bright lighting in Play."))

# R11 slash rim white
body = (
    card(24, "before pass 62 - rim only hot colour", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#10141b\"/>\n"
         + arc(165, 132, 84, "#ffb45e", 16)
         + "      <text x=\"20\" y=\"196\" fill=\"#9aa4b2\">rim warms to hot colour only</text>\n",
         "no white on rim")
    + card(384, "after pass 62 - 4% white on rim", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#10141b\"/>\n"
         + arc(165, 132, 84, "#ffd79a", 18)
         + arc(165, 132, 84, "#fff8e8", 6, -62, 62)
         + "      <text x=\"20\" y=\"196\" fill=\"#8fd694\">rim * rimWhite 0.04 toward 255,248,232</text>\n",
         "outer rim mixes a touch toward white")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Crescent still lasts slashSeconds 1.0.</text>\n"
         "      <text x=\"18\" y=\"86\">Still one slash per swing.</text>\n"
         "      <text x=\"18\" y=\"108\">Rim only: uses rim = abs(t - 0.5) * 2.</text>\n"
         "      <text x=\"18\" y=\"130\">No Trail, Aura or Attachment.</text>\n"
         "      <text x=\"18\" y=\"152\">Core and lead whites stay separate.</text>\n",
         "outer edge reads on dark rock without a white blob")
)
rows.append(write_frame("r11-slash-rim-white", "R11 slash rim reads brighter on dark rock",
    "PickaxeJuice CONFIG slashRimWhite 0.04; slash mixes the outer rim 4% toward warm white 255,248,232 after the rim heat mix.",
    body, "slash outer edge is slightly brighter with a clear rim line on dark rock",
    "The rim keeps the tier colour and hot mix, with only a small white lift so the crescent edge holds against dark rock.",
    "Looks right in the source mockup. Confirm the rim does not look washed out on bright tiers in Play."))

# R12 slash lead white
body = (
    card(24, "before pass 62 - lead only hot colour", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#10141b\"/>\n"
         + arc(165, 132, 84, "#ffb45e", 16)
         + "      <circle cx=\"110\" cy=\"168\" r=\"10\" fill=\"#ffd27a\"/>\n"
         + "      <text x=\"20\" y=\"196\" fill=\"#9aa4b2\">leading tip heat mix only</text>\n",
         "no white on lead tip")
    + card(384, "after pass 62 - 5% white on lead tip", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#10141b\"/>\n"
         + arc(165, 132, 84, "#ffc980", 18)
         + "      <circle cx=\"110\" cy=\"168\" r=\"12\" fill=\"#fff8e8\"/>\n"
         + "      <text x=\"20\" y=\"196\" fill=\"#8fd694\">lead * leadWhite 0.05 toward 255,248,232</text>\n",
         "leading tip mixes a touch toward white")
    + card(744, "look check", "      <text x=\"18\" y=\"64\">Lead tip already stretches (tipGrow).</text>\n"
         "      <text x=\"18\" y=\"86\">Lead tip already flares (tipFlare).</text>\n"
         "      <text x=\"18\" y=\"108\">White lift 0.05, clamp 0 to 0.2.</text>\n"
         "      <text x=\"18\" y=\"130\">Runs before tail heat and core heat.</text>\n"
         "      <text x=\"18\" y=\"152\">Fade stays 1.0 s, no extra parts.</text>\n",
         "first edge of the swing reads clearly on dark rock")
)
rows.append(write_frame("r12-slash-lead-white", "R12 slash lead tip reads brighter on dark rock",
    "PickaxeJuice CONFIG slashLeadWhite 0.05; slash mixes the leading segment 5% toward warm white 255,248,232 after the lead heat mix.",
    body, "slash leading tip is a little brighter and leads the eye on dark rock",
    "The leading end of the crescent now has a small white lift on top of its heat, stretch and flare, so it reads first on dark rock.",
    "Looks right in the source mockup. Check that lead, rim and core whites together still read as one slash in Play."))

# NOTES.md
notes = "# Pickaxe feel pass 62 proof frames\n\nSource-based SVG mockups drawn from the pass 62 code values. Not live Studio Play screenshots.\n\n"
for slug, title, look_for, verdict in rows:
    notes += f"- `{slug}`: {look_for} - {verdict}\n"
(ROOT / "NOTES.md").write_text(notes, encoding="utf-8")

# look-check.svg
look_body = (
    card(24, "weak spot on dark/tier rock", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#10141b\"/>\n"
         + ball(110, 110, 24, "#fff8d8")
         + ball(190, 110, 24, "#d9f7e2")
         + ball(260, 110, 24, "#cfe2ff")
         + "      <text x=\"20\" y=\"166\" fill=\"#8fd694\">white core + 8% tier glow</text>\n"
         + "      <text x=\"20\" y=\"188\" fill=\"#9aa4b2\">holds ~0.10 s before fade</text>\n"
         + "      <text x=\"20\" y=\"210\" fill=\"#9aa4b2\">visual only, Ball part</text>\n",
         "reads on dark obsidian/uranium rock")
    + card(384, "impact and break dust handoff", "      <rect x=\"20\" y=\"44\" width=\"290\" height=\"72\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(64 + i * 56, 74, 10, "#c9b08c") for i in range(4))
         + "      <text x=\"20\" y=\"108\" fill=\"#9aa4b2\">HG_HitDust x4: plain impact puffs</text>\n"
         + "      <rect x=\"20\" y=\"124\" width=\"290\" height=\"84\" rx=\"8\" fill=\"#12161d\"/>\n"
         + "".join(puff(64 + i * 56, 160, 15, "#b39d7b") for i in range(4))
         + "      <text x=\"20\" y=\"198\" fill=\"#8fd694\">HG_BreakDust x4: wider break puff</text>\n",
         "both play on a breaking blow")
    + card(744, "break cues read clearly", "      <rect x=\"20\" y=\"50\" width=\"290\" height=\"130\" rx=\"8\" fill=\"#12161d\"/>\n"
         + shade(108, 78, 56, 86, "#332b20")
         + shade(165, 78, 56, 86, "#2a3324")
         + shade(222, 78, 56, 86, "#262d36")
         + "      <text x=\"20\" y=\"166\" fill=\"#8fd694\">shade edge warm grey + 10% tier glow</text>\n"
         + "      <text x=\"20\" y=\"188\" fill=\"#9aa4b2\">break dust takes hit tint, ore gold,</text>\n"
         + "      <text x=\"20\" y=\"210\" fill=\"#9aa4b2\">and 6% warm white</text>\n",
         "break shadow and puffs separate from dark rock")
)
(ROOT / "look-check.svg").write_text(
    HEAD.format(title="Pickaxe feel pass 62 look check", sub="Compare the code look against the expected pickaxe feel on dark rock and flat Slate tiers. Source mockup, not live Play.")
    + look_body
    + NOTE.format(note="weak spot, dust handoff and break cues read clearly; remaining weird items stay flagged in LOOK-CHECK.md")
    + TAIL,
    encoding="utf-8",
)

# LOOK-CHECK.md
look_md = """# Pickaxe feel pass 62 look check

Source-based look review against the pass 62 code, `docs/PICKAXE-SHAPE.md` and the tier look table. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Impact dust and break dust are separate.** `HG_HitDust` stays in `made.dust` and `HG_BreakDust` sits in `made.breakDust`, so a breaking blow plays plain impact puffs and break puffs together. The old flag (pass 61 item 5: break dust replaced plain impact puffs) is fixed.
- **Weak spot reads on dark / flat Slate tiers.** White core (`weakSpotWhite = 0.22`) after the 12% hit-colour tint, 8% held tier glow (`weakSpotTierTint = 0.08`), and a short hold (`weakSpotHold = 0.18` of the 0.55 s life) keep the spot bright on dark obsidian/uranium Slate. Visual only, still a `Neon` Ball part that hides on the breaking blow.
- **Break cues read on dark rock and tier tints.** Break dust picks up 18% hit colour (`breakDustTint`), 12% gold on ore (`oreBreakDustWarm`), and 6% warm white (`breakDustWhite`). The break shade lifts 12% toward warm grey (`breakShadeEdge`) and 10% toward the held tier glow (`breakShadeTier`) while keeping the 0.20 s height-then-width collapse and 0.06 sink.
- **Slash stays one arc, one second.** Rim white 4% (`slashRimWhite`) and lead white 5% (`slashLeadWhite`) lift the outer rim and leading tip against dark rock. Still `slashSeconds = 1.0`, one slash per swing, no Trail, Aura or Attachment.

## Still weird or worth a look (not changed in pass 62)

1. **All eight tiers share one CC0 silhouette.** `steel`, `titanium`, `obsidian` and `void` are still Option A copies of `starter`. Per-tier blades need Option C re-exports. This is model content, not fixable in the effect scripts.
2. **Obsidian and uranium still use `flat = true`.** That removes the cloned `SurfaceAppearance` and leaves flat `Slate` + trim. Pass 62 helps the cues read on flat Slate, but the tier texture difference from wood/crystal remains.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content, untouched.
4. **Pass 62 tints depend on runtime data.** `weakSpot` and `breakShade` read `profileNow().glow`; on a dark tier glow the 8%/10% hint can be very subtle. `state.impactOreHit` is a short-lived flag set in `onImpact` around the break block only and cleared right after. Confirm in Play that ore break dust warms and seam break stays neutral.
5. **Break dust and weak spot are visual only.** No damage, seam health, drops or protected `Pickaxe.luau` behaviour changed.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
"""
(ROOT / "LOOK-CHECK.md").write_text(look_md, encoding="utf-8")

# proof.md
proof = """# Pickaxe feel pass 62 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. Separate `HG_BreakDust` pool (`made.breakDust`), guarded in `poolIntact`, destroyed with old pool, cleared in `clearLook`.
2. `breakDust` writes only `made.breakDust`, so plain impact dust is not cancelled.
3. `breakDustTint = 0.18` toward the hit colour.
4. `oreBreakDustWarm = 0.12` via `state.impactOreHit` set in `onImpact` around the break block and cleared after and in `clearLook`.
5. `weakSpotWhite = 0.22` white core after hit-colour tint.
6. `weakSpotTierTint = 0.08` toward `profileNow().glow`.
7. `weakSpotHold = 0.18` delay on fade tween, cleanup waits `seconds + holdDelay + 0.05`.
8. `breakShadeEdge = 0.12` toward warm grey 92,82,70.
9. `breakShadeTier = 0.10` toward `profileNow().glow`.
10. `breakDustWhite = 0.06` toward warm white 255,248,236.
11. `slashRimWhite = 0.04` on the outer rim.
12. `slashLeadWhite = 0.05` on the leading tip.

New print: `[Juice] feel pass 62 ready: separate break dust pool, break dust tint/warm/white, shade edge/tier, weak spot white/tier/hold, slash rim/lead white`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-break-dust-pool
- r02-break-dust-own-pool
- r03-break-dust-tint
- r04-ore-break-dust-warm
- r05-weak-spot-white
- r06-weak-spot-tier-tint
- r07-weak-spot-hold
- r08-break-shade-edge
- r09-break-shade-tier
- r10-break-dust-white
- r11-slash-rim-white
- r12-slash-lead-white

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass62.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass62_base.py` 3 tests OK first.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; focused pickaxe suite 1586 OK (skipped 211).
- Movement: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`, `test_locomotion_owner` 62 tests OK with pass 62 base.
- BETA and map copies byte-identical (`cmp`).
"""
(ROOT / "proof.md").write_text(proof, encoding="utf-8")
print("wrote", len(rows), "frames + notes, NOTES.md, look-check.svg, LOOK-CHECK.md, proof.md")
