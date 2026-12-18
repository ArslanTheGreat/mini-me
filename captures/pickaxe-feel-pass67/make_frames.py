"""Generate pass 67 proof frame mockups and notes (TEST ONLY, source-based, not live Play screenshots)."""
from __future__ import annotations
from pathlib import Path
import math

ROOT = Path("captures/pickaxe-feel-pass67")
FRAMES = ROOT / "frames"
FRAMES.mkdir(parents=True, exist_ok=True)

HEAD = """<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="360" viewBox="0 0 1100 360">
  <rect width="1100" height="360" fill="#171a21"/>
  <text x="24" y="34" fill="#f3ead7" font-family="Arial, sans-serif" font-size="19" font-weight="700">{title}</text>
  <text x="24" y="56" fill="#9aa4b2" font-family="Arial, sans-serif" font-size="12">{sub}</text>
  <g font-family="Arial, sans-serif" font-size="12" fill="#dbe2ea">
"""
TAIL = "  </g>\n</svg>\n"
NOTE = '<text x="24" y="340" fill="#ffd27a" font-family="Arial, sans-serif" font-size="12">Look for: {note}</text>'


def card(x, title, body, label):
    return (f'    <g transform="translate({x} 78)">\n'
            f'      <rect width="330" height="238" rx="10" fill="#202633" stroke="#3a4658"/>\n'
            f'      <text x="12" y="22" fill="#ffd27a" font-weight="700">{title}</text>\n'
            f'{body}      <text x="12" y="218" fill="#9aa4b2">{label}</text>\n'
            f'    </g>\n')


def panel():
    return '      <rect x="20" y="52" width="290" height="124" rx="8" fill="#10141b"/>\n'


def rock(x=120, y=62, w=94, h=80, fill="#3a3f49"):
    return f'      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="#565d6a"/>\n'


def line(x, y, text, color="#9aa4b2"):
    return f'      <text x="{x}" y="{y}" fill="{color}" font-size="12">{text}</text>\n'


def flake(cx, cy, w, h, fill, rot=0, opacity=1.0):
    return f'      <rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w}" height="{h}" rx="3" fill="{fill}" opacity="{opacity}" transform="rotate({rot} {cx} {cy})"/>\n'


def ball(cx, cy, r, color, opacity=1.0):
    return f'      <circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" opacity="{opacity}"/>\n'


def arc(cx, cy, r=56, color="#ffe7c2", width=10, bow=8, turn=False, lead=0, tail=0, start=205, sweep=130, opacity=0.9):
    out = ""
    n = 11
    for i in range(n):
        t = i / (n - 1)
        a = math.radians(start + sweep * t)
        rr = r + (lead if i == n - 1 else 0) - (tail if i == 0 else 0)
        ax = cx + math.cos(a) * rr
        ay = cy - math.sin(a) * rr
        off = math.sin(math.pi * t) * bow
        px = ax
        py = ay - off
        rot = 0 if not turn else -8 * math.cos(math.pi * t)
        wid = width / 2 + math.sin(math.pi * t) * 0.8 + (1 if i == 0 else 0)
        out += f'      <ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{wid:.1f}" ry="4.5" fill="{color}" opacity="{opacity}" transform="rotate({rot:.1f} {px:.1f} {py:.1f})"/>\n'
    return out


def side_arc(x, y, color="#ffe7c2", turn=False):
    out = f'      <line x1="{x}" y1="{y + 24}" x2="{x + 190}" y2="{y + 24}" stroke="#3a4658" stroke-width="1"/>\n'
    if not turn:
        out += f'      <path d="M{x} {y + 24} Q{x + 95} {y - 34} {x + 190} {y + 24}" stroke="{color}" stroke-width="8" fill="none"/>\n'
        out += line(x, y + 56, "segments stay flat, side looks skewed", "#ef7b7b")
    else:
        out += f'      <path d="M{x} {y + 24} Q{x + 95} {y - 34} {x + 190} {y + 24}" stroke="{color}" stroke-width="8" fill="none"/>\n'
        for i in range(7):
            t = i / 6
            px = x + 190 * t
            py = (1 - t) ** 2 * (y + 24) + 2 * (1 - t) * t * (y - 34) + t * t * (y + 24)
            ang = -8 * (1 - 2 * t)
            out += f'      <rect x="{px - 10:.1f}" y="{py - 2:.1f}" width="20" height="4" rx="2" fill="#fff1d4" transform="rotate({ang:.1f} {px:.1f} {py:.1f})"/>\n'
        out += line(x, y + 56, "segments turn with slope, curve reads smooth", "#8fd694")
    return out


rows = []


def frame(slug, title, sub, body):
    folder = FRAMES / slug
    folder.mkdir(parents=True, exist_ok=True)
    note = title
    (folder / "frame.svg").write_text(HEAD.format(title=title, sub=sub) + body + NOTE.format(note=note) + TAIL, encoding="utf-8")
    md = f"""# {title}

**What to look for:** {sub}

**Looks right or off:** Looks right in the source mockup for {slug} (see LOOK-CHECK.md); confirm in Play on TahaLaptop.

Source mockup drawn from the pass 67 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
"""
    (folder / "note.md").write_text(md, encoding="utf-8")
    rows.append((slug, title, sub))


# R01 block flake
frame("r01-chip-block-shape", "R01 first-hit chip becomes a block flake, not a round dot",
      "Pass 67 round 01: weakSpot chip branch sets part.Shape = Enum.PartType.Block; after the branch, part.Shape = Enum.PartType.Ball restores the ball for the hit-two weak spot.",
      card(24, "pass 66 - ball chip looks like a dot", panel() + rock() + ball(166, 100, 13, "#fff0d2") + line(30, 164, "round ball can read as a stray dot", "#ef7b7b"), "single round ball")
      + card(384, "pass 67 - block flake then ball", panel() + rock() + flake(126, 100, 26, 16, "#fff0d2", 0) + ball(220, 100, 15, "#f6e8cf") + line(30, 164, "hit 1: Block flake; hit 2: Ball weak spot", "#8fd694") + line(30, 186, "pooled part shape restored after branch", "#ffd27a"), "Block for chip, Ball restored for weak spot")
      + card(744, "look check", line(18, 64, "Block shows width, height, depth.", "#dbe2ea") + line(18, 86, "Ball restore runs before hit 2.", "#dbe2ea") + line(18, 108, "Same pooled part and token.", "#dbe2ea") + line(18, 130, "No new pool or new part.", "#dbe2ea") + line(18, 152, "Weak spot size 0.34 unchanged.", "#dbe2ea"), "chip reads as a struck flake, not a dot")
)

# R02 wide
frame("r02-chip-wide", "R02 chip is wider so it reads as a flake",
      "PickaxeJuice CONFIG firstSeamChipWide 1.25; weakSpot sets chipFlake.X = chipDims.X * 1.25 (0.19 * 1.25 = 0.2375).",
      card(24, "pass 66 - square face 0.19", panel() + rock() + flake(166, 100, 24, 16, "#fff0d2", 20) + line(30, 164, "X = Z = 0.19", "#9aa4b2"), "no wide")
      + card(384, "pass 67 - wide 1.25", panel() + rock() + flake(166, 100, 30, 16, "#fff0d2", 20) + line(30, 164, "X 0.2375, Y 0.19, Z 0.1045", "#8fd694") + line(30, 186, "wider than tall and deeper", "#ffd27a"), "chipWide 1.25 on X")
      + card(744, "look check", line(18, 64, "Clamp 1 to 1.8.", "#dbe2ea") + line(18, 86, "Base size 0.19 kept.", "#dbe2ea") + line(18, 108, "Still smaller than weak spot.", "#dbe2ea") + line(18, 130, "Tween grows cube at fade.", "#dbe2ea") + line(18, 152, "Clear gap before hit 2 kept.", "#dbe2ea"), "flake reads wide, not round")
)

# R03 flat
frame("r03-chip-flat", "R03 chip flattens in depth so its face turns to the player",
      "PickaxeJuice CONFIG firstSeamChipFlat 0.55; weakSpot sets chipFlake.Z = chipDims.Z * 0.55 (0.19 * 0.55 = 0.1045).",
      card(24, "pass 66 - depth 0.19", panel() + rock() + flake(166, 100, 26, 20, "#fff0d2", 20) + line(30, 164, "thick block reads cube-like", "#9aa4b2"), "no flat")
      + card(384, "pass 67 - flat depth 0.55", panel() + rock() + flake(166, 100, 30, 12, "#fff0d2", 20) + line(30, 164, "Z 0.1045 vs 0.19 thick", "#8fd694") + line(30, 186, "thin flake face reads flat", "#ffd27a"), "chipFlat 0.55 on Z")
      + card(744, "look check", line(18, 64, "Clamp 0.3 to 1.", "#dbe2ea") + line(18, 86, "Width 1.25 and tilt 20 kept.", "#dbe2ea") + line(18, 108, "Tween end still cubic.", "#dbe2ea") + line(18, 130, "No rotation warp at start.", "#dbe2ea") + line(18, 152, "Visible as chip, not dot.", "#dbe2ea"), "flat chip face turns to player")
)

# R04 tilt
frame("r04-chip-tilt", "R04 chip sits tilted so it looks struck, not flat",
      "PickaxeJuice CONFIG firstSeamChipTilt 20; weakSpot rotates chip CFrame by CFrame.Angles(0, 0, rad(20)) after lift placement.",
      card(24, "no tilt - flat axis", panel() + rock() + flake(166, 100, 30, 12, "#fff0d2", 0) + line(30, 164, "aligned to screen", "#9aa4b2"), "0 deg")
      + card(384, "tilt 20 deg", panel() + rock() + flake(166, 100, 30, 12, "#fff0d2", 20) + line(30, 164, "part.CFrame *= Angles(0, 0, 20 deg)", "#8fd694") + line(30, 186, "reads angled, not stamped", "#ffd27a"), "chipTilt 20 after lift")
      + card(744, "look check", line(18, 64, "Clamp 0 to 45 deg.", "#dbe2ea") + line(18, 86, "Lift 0.06 applied before tilt.", "#dbe2ea") + line(18, 108, "Spin 45 tween runs after.", "#dbe2ea") + line(18, 130, "No CFrame NaN fallback needed.", "#dbe2ea") + line(18, 152, "Chip only, weak spot no tilt.", "#dbe2ea"), "chip reads tilted and struck")
)

# R05 edge
frame("r05-chip-warm-edge", "R05 chip keeps a 4% warm off-white edge",
      "PickaxeJuice CONFIG firstSeamChipEdge 0.04; weakSpot chip mixes 4% toward 255,244,226 after the 30% white core and before the dark tier hint.",
      card(24, "before pass 67 - white core only", panel() + rock(fill="#2a2e37") + flake(166, 100, 30, 12, "#f2e5ce", 20) + line(30, 164, "core can look plain", "#9aa4b2"), "no edge mix")
      + card(384, "after pass 67 - +4% 255,244,226", panel() + rock(fill="#2a2e37") + flake(166, 100, 30, 12, "#f6ead6", 20) + line(30, 164, "chipColour:Lerp(255,244,226, 0.04)", "#8fd694") + line(30, 186, "matches weak spot edge palette", "#ffd27a"), "chipEdge 0.04 after white")
      + card(744, "look check", line(18, 64, "Clamp 0 to 0.2.", "#dbe2ea") + line(18, 86, "Before dark tier hint.", "#dbe2ea") + line(18, 108, "Dark hint stays 5% only.", "#dbe2ea") + line(18, 130, "Warm edge stays subtle.", "#dbe2ea") + line(18, 152, "Weak spot edge white 0.04.", "#dbe2ea"), "chip edge stays warm and subtle")
)

# R06 spin
frame("r06-chip-spin", "R06 chip twists 45 degrees as it fades",
      "PickaxeJuice CONFIG firstSeamChipSpin 45; weakSpot chip tween adds CFrame = part.CFrame * CFrame.Angles(0, 0, rad(45)) so the flake twists while fading.",
      card(24, "start - tilt 20, no spin", panel() + rock() + flake(166, 100, 30, 12, "#f6ead6", 20) + line(30, 164, "start angle 20 deg", "#9aa4b2"), "start")
      + card(384, "end - twist to 65 deg", panel() + rock() + flake(166, 100, 34, 12, "#f6ead6", 65, 0.35) + line(30, 164, "CFrame tween adds 45 deg", "#8fd694") + line(30, 186, "reads as struck spinning flake", "#ffd27a"), "chipSpin 45 in tween")
      + card(744, "look check", line(18, 64, "Clamp 0 to 90 deg.", "#dbe2ea") + line(18, 86, "Same tween as grow and fade.", "#dbe2ea") + line(18, 108, "Cleanup cancels tween.", "#dbe2ea") + line(18, 130, "Clear before fast hit 2.", "#dbe2ea") + line(18, 152, "No new part or pool.", "#dbe2ea"), "flake spins once and fades, not a dot")
)

# R07 turn
frame("r07-crescent-turn", "R07 slash segments turn with the bow slope so the curve reads smooth from the side",
      "PickaxeJuice CONFIG slashCrescentTurn 8; slash turns each segment around local Y by rad(8 * cos(pi * t)) after bow and belly.",
      card(24, "pass 66 - flat segments on bow", panel() + side_arc(48, 82, turn=False) + line(30, 190, "side view shows skewed flat pieces", "#ef7b7b"), "no tangent turn")
      + card(384, "pass 67 - turn follows slope", panel() + side_arc(48, 82, turn=True) + line(30, 190, "slope 8 deg * cos(pi * t)", "#8fd694") + line(30, 208, "curve reads smooth, not side-warped", "#ffd27a"), "slashCrescentTurn 8 after belly")
      + card(744, "look check", line(18, 64, "Clamp 0 to 20 deg.", "#dbe2ea") + line(18, 86, "0 at tips, max at ends? cos.", "#dbe2ea") + line(18, 108, "Runs after bow and belly.", "#dbe2ea") + line(18, 130, "Before lead and tail reach.", "#dbe2ea") + line(18, 152, "Ends stay on original CFrame.", "#dbe2ea"), "crescent reads curved from front and side")
)

# R08 bow soft
frame("r08-bow-soft", "R08 bowed centre softens 3% back toward base colour to stay subtle",
      "PickaxeJuice CONFIG slashBowSoft 0.03; slash mixes arc colour 3% back toward safeColour by bendBand * 0.03 after bowHeat.",
      card(24, "pass 66 - white 3% + heat 4%", panel() + arc(166, 106, 56, "#ffe2b2", width=11, bow=8, turn=True) + line(30, 190, "strong streak can push centre warm", "#ffd27a"), "no soft guard")
      + card(384, "pass 67 - pull back 3%", panel() + arc(166, 106, 56, "#ffe6b9", width=11, bow=8, turn=True) + line(30, 190, "Lerp(safeColour, bendBand * 0.03)", "#8fd694") + line(30, 208, "centre stays subtle on hit streaks", "#ffd27a"), "bowSoft 0.03 after bowHeat")
      + card(744, "look check", line(18, 64, "Clamp 0 to 0.15.", "#dbe2ea") + line(18, 86, "Base 3% + heat 4% - soft 3%.", "#dbe2ea") + line(18, 108, "Only centre band affected.", "#dbe2ea") + line(18, 130, "Ends and rim unchanged.", "#dbe2ea") + line(18, 152, "Warm centre stays subtle.", "#dbe2ea"), "warm centre stays subtle on streaks")
)

# R09 lead reach
frame("r09-lead-reach", "R09 leading slash tip reaches 0.06 outward",
      "PickaxeJuice CONFIG slashLeadReach 0.06; slash adds radial * (lead * 0.06) so the leading segment extends outward.",
      card(24, "pass 66 - lead tip at radius", panel() + arc(166, 106, 56, "#ffe7c2", width=10, bow=8, turn=True, lead=0) + line(30, 190, "tip stops at arc radius", "#9aa4b2"), "no reach")
      + card(384, "pass 67 - tip reaches 0.06", panel() + arc(166, 106, 56, "#ffe7c2", width=10, bow=8, turn=True, lead=10) + line(30, 190, "radial * (lead * 0.06)", "#8fd694") + line(30, 208, "swing reads eager", "#ffd27a"), "leadReach 0.06 on lead segment only")
      + card(744, "look check", line(18, 64, "Clamp 0 to 0.2 studs.", "#dbe2ea") + line(18, 86, "Only the lead segment moves.", "#dbe2ea") + line(18, 108, "Runs after crescent turn.", "#dbe2ea") + line(18, 130, "Before tail draw.", "#dbe2ea") + line(18, 152, "Slash seconds unchanged.", "#dbe2ea"), "leading tip reaches, swing reads eager")
)

# R10 tail draw
frame("r10-tail-draw", "R10 trailing slash tail draws 0.04 inward",
      "PickaxeJuice CONFIG slashTailDraw 0.04; slash subtracts radial * ((1 - t) * 0.04) so the tail pulls slightly inward.",
      card(24, "pass 66 - tail at radius", panel() + arc(166, 106, 56, "#ffe7c2", width=10, bow=8, turn=True, tail=0) + line(30, 190, "tail same reach as arc", "#9aa4b2"), "no draw")
      + card(384, "pass 67 - tail drawn 0.04", panel() + arc(166, 106, 56, "#ffe7c2", width=10, bow=8, turn=True, tail=7) + line(30, 190, "- radial * ((1 - t) * 0.04)", "#8fd694") + line(30, 208, "crescent tapers into the tail", "#ffd27a"), "tailDraw 0.04 on tail side")
      + card(744, "look check", line(18, 64, "Clamp 0 to 0.15.", "#dbe2ea") + line(18, 86, "Only trailing segments move.", "#dbe2ea") + line(18, 108, "Runs after lead reach.", "#dbe2ea") + line(18, 130, "Before tail lift and bend.", "#dbe2ea") + line(18, 152, "Arc stays a clean crescent.", "#dbe2ea"), "tail draws in, crescent tapers")
)

# R11 bow glint
frame("r11-bow-glint", "R11 bowed centre glints 0.02 brighter",
      "PickaxeJuice CONFIG slashBowGlint 0.02; slash lowers transparency at the centre by bendBand * 0.02 after crestGlint.",
      card(24, "pass 66 - same alpha along arc", panel() + arc(166, 106, 56, "#ffe6b9", width=10, bow=8, turn=True, opacity=0.68) + line(30, 190, "centre alpha same as body", "#9aa4b2"), "no glint")
      + card(384, "pass 67 - centre -0.02 alpha", panel() + arc(166, 106, 56, "#ffe6b9", width=11, bow=8, turn=True, opacity=0.88) + line(30, 190, "Transparency - bendBand * 0.02", "#8fd694") + line(30, 208, "curve reads clean without flash", "#ffd27a"), "bowGlint 0.02 after crestGlint")
      + card(744, "look check", line(18, 64, "Clamp 0 to 0.1.", "#dbe2ea") + line(18, 86, "Floor 0.02 keeps alpha safe.", "#dbe2ea") + line(18, 108, "Runs before lead glint.", "#dbe2ea") + line(18, 130, "Rim and core glints kept.", "#dbe2ea") + line(18, 152, "No new flash or bloom.", "#dbe2ea"), "centre glints subtly, curve reads clean")
)

# R12 bow stage
frame("r12-bow-stage", "R12 later combo stages catch a touch more bow light, capped",
      "PickaxeJuice CONFIG slashBowStage 0.15; slash scales bowWhite by 1 + 0.15 on stage 2 and 3 before clamping back to 0.2; pass 67 ready print added.",
      card(24, "stage 1 - bowWhite 0.03", panel() + arc(166, 106, 56, "#ffe6b9", width=10, bow=8, turn=True) + line(30, 190, "bowWhite 0.03", "#9aa4b2"), "no stage boost")
      + card(384, "stage 2/3 - bowWhite 0.0345", panel() + arc(166, 106, 56, "#ffebc8", width=11, bow=8, turn=True) + line(30, 190, "x1.15 on stage 2 and 3", "#8fd694") + line(30, 208, "capped at 0.2, stays subtle", "#ffd27a"), "slashBowStage 0.15 before bowWhite mix")
      + card(744, "look check", line(18, 64, "Clamp 0 to 0.5.", "#dbe2ea") + line(18, 86, "Stage 1 unchanged.", "#dbe2ea") + line(18, 108, "Stage 2/3 slightly lifted.", "#dbe2ea") + line(18, 130, "bowSoft 3% still guards.", "#dbe2ea") + line(18, 152, "Prints pass 67 ready line.", "#dbe2ea"), "later hits bright centre a touch, still subtle")
)

notes = "# Pickaxe feel pass 67 proof frames\n\nSource-based SVG mockups drawn from the pass 67 code values. Not live Studio Play screenshots.\n\n"
for slug, title, look_for in rows:
    notes += f"- `{slug}`: {look_for}\n"
(ROOT / "NOTES.md").write_text(notes, encoding="utf-8")

look_body = (
    card(24, "first-hit chip reads as a struck flake", panel() + rock(90, 62, 80, 78) + flake(130, 100, 30, 12, "#f6ead6", 42) + ball(235, 100, 22, "#f6e8cf") + line(30, 164, "hit 1: block flake 0.2375 x 0.19 x 0.1045", "#8fd694") + line(30, 184, "tilt 20 deg, spins 45 deg while fading", "#8fd694") + line(30, 204, "hit 2: ball weak spot 0.34 restored", "#ffd27a"), "chip is a tilted spinning flake, not a stray dot")
    + card(384, "crescent curve and centre stay clean", panel() + side_arc(48, 82, turn=True) + line(30, 190, "turn 8 deg follows bow slope from side", "#8fd694") + line(30, 208, "lead +0.06, tail -0.04, glint 0.02", "#8fd694"), "crescent curved from side, subtle warm centre")
    + card(744, "pass 66 watch items still hold", line(18, 64, "Chip reads stronger, not stray dot.", "#8fd694") + line(18, 86, "Chip cap 0.55 s clears hit 2.", "#8fd694") + line(18, 108, "Crescent not warped from side.", "#8fd694") + line(18, 130, "Warm centre 3%+4%-3% subtle.", "#8fd694") + line(18, 152, "Chip dark hint 5% stays a hint.", "#8fd694") + line(18, 174, "Hints/beats/weak spot gap kept.", "#dbe2ea"), "pass 66 watch items checked and kept")
)
(ROOT / "look-check.svg").write_text(
    HEAD.format(title="Pickaxe feel pass 67 look check", sub="Compare pass 67 chip and crescent changes against how they should look and the pass 66 watch items. Source mockup, not live Play.")
    + look_body
    + NOTE.format(note="first-hit chip reads as a tilted spinning block flake; crescent turns with its bow and tapers; centre light stays subtle; pass 66 watch items hold")
    + TAIL, encoding="utf-8")

look_md = """# Pickaxe feel pass 67 look check

Source-based look review against the pass 67 code, `docs/PICKAXE-SHAPE.md` and the pass 66 watch items. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **First-hit chip reads as a struck flake, not a stray dot.** The pooled weak spot part was a Ball, so the pass 66 chip read as a round dot. Pass 67 sets `part.Shape = Enum.PartType.Block` in the chip branch, restores `part.Shape = Enum.PartType.Ball` after the branch so hit two still shows the ball weak spot, widens the flake 1.25x (`firstSeamChipWide`), flattens depth to 0.55x (`firstSeamChipFlat`), tilts it 20 degrees (`firstSeamChipTilt`) and adds a 45 degree twist while it fades (`firstSeamChipSpin`). A 4% warm off-white edge (`firstSeamChipEdge`) keeps the palette near the weak spot but still distinct.
- **Crescent reads curved from the side and tapers cleanly.** Pass 66's bow moved segments but left them flat on the arc plane, so side-on it could read skewed. Pass 67 turns each segment around local Y by `8 * cos(pi * t)` degrees (`slashCrescentTurn`), reaches the leading tip 0.06 outward (`slashLeadReach`), draws the trailing tail 0.04 inward (`slashTailDraw`) and adds a 0.02 centre glint (`slashBowGlint`).
- **Warm centre light stays subtle.** `slashBowSoft = 0.03` pulls the bowed centre 3% back toward base colour after the 3% white and 4% hot mixes. `slashBowStage = 0.15` lifts bow white only 15% on stage 2 and 3 (about 0.0345, clamp 0.2), so later hits read a little warmer without a flash.
- **Pass 66 watch items still hold.** Chip total stays 0.23 s default and 0.55 s worst case, clearing before a fast hit two. Dark hint stays 5% on obsidian and uranium only. Hints, 0.02 s shade beat, 0.03 s dust beat, 0.04 s weak spot hold and the 0.063 s weak spot gap before a fast uranium swing are unchanged.

## Still weird or worth a look (not changed in pass 67)

1. **All eight tiers still share one CC0 silhouette.** `steel`, `titanium`, `obsidian` and `void` are still Option A copies of `starter`. Per-tier blades need Option C re-exports. Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`.** That removes the cloned `SurfaceAppearance` and leaves flat `Slate` + trim. Pass 67 tunes effect scripts only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content, untouched.
4. **New watch items.** Check in Play that the first-hit chip reads as a small tilted flake and the hit-two weak spot is a round bloom again (ball shape restored); check the flake twist reads as a struck chip and not a spinning square; check the crescent curve looks smooth from the side and front and the lead/tail reach does not break the arc; check the centre glint and stage boost stay subtle; check the chip dark hint stays a hint on obsidian and uranium.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
"""
(ROOT / "LOOK-CHECK.md").write_text(look_md, encoding="utf-8")

proof = """# Pickaxe feel pass 67 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. Chip shape: `part.Shape = Enum.PartType.Block` in the first-hit chip branch; `part.Shape = Enum.PartType.Ball` restored after the branch for the hit-two weak spot.
2. `firstSeamChipWide = 1.25`: chip flake X size is 1.25x base (about 0.2375).
3. `firstSeamChipFlat = 0.55`: chip flake Z depth is 0.55x base (about 0.1045).
4. `firstSeamChipTilt = 20`: chip CFrame tilts 20 degrees so it reads angled.
5. `firstSeamChipEdge = 0.04`: chip mixes 4% toward 255,244,226 after white core and before dark hint.
6. `firstSeamChipSpin = 45`: chip tween adds a 45 degree CFrame twist while it fades.
7. `slashCrescentTurn = 8`: each slash segment turns around local Y by `rad(8 * cos(pi * t))` after bow/belly, so the curve reads smooth from the side.
8. `slashBowSoft = 0.03`: bowed centre pulls 3% back toward base colour after bowHeat, keeping it subtle.
9. `slashLeadReach = 0.06`: leading segment moves 0.06 outward along radial.
10. `slashTailDraw = 0.04`: trailing segments pull 0.04 inward along radial, tapering the crescent.
11. `slashBowGlint = 0.02`: bowed centre transparency lowers by bendBand * 0.02 after crestGlint.
12. `slashBowStage = 0.15`: bowWhite scales 1.15x on stage 2 and 3, clamped 0.2; pass 67 ready print added.

New print: `[Juice] feel pass 67 ready: first seam chip reads as a tilted spinning flake, crescent follows its curve with lead reach, tail draw and soft centre`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-chip-block-shape
- r02-chip-wide
- r03-chip-flat
- r04-chip-tilt
- r05-chip-warm-edge
- r06-chip-spin
- r07-crescent-turn
- r08-bow-soft
- r09-lead-reach
- r10-tail-draw
- r11-bow-glint
- r12-bow-stage

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass67.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass67_base.py` 3 tests OK first; focused movement 65 OK.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1701 OK (skipped 211).
- BETA and map copies byte-identical (`cmp`).
"""
(ROOT / "proof.md").write_text(proof, encoding="utf-8")
print("wrote", len(rows), "frames + notes, look-check, LOOK-CHECK, proof")
