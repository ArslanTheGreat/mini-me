"""Generate pass 66 proof frame mockups and notes (TEST ONLY, source-based, not live Play screenshots)."""
from __future__ import annotations
from pathlib import Path

ROOT = Path("captures/pickaxe-feel-pass66")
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
    return '      <rect x="20" y="48" width="290" height="128" rx="8" fill="#10141b"/>\n'


def rock(x=120, y=70, w=90, h=90, fill="#3a3f49"):
    return f'      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="#565d6a"/>\n'


def ball(cx, cy, r, color, opacity=1.0):
    return f'      <circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" opacity="{opacity}"/>\n'


def line(x, y, text, color="#9aa4b2"):
    return f'      <text x="{x}" y="{y}" fill="{color}" font-size="12">{text}</text>\n'


def arc(cx, cy, r=58, color="#ffe7c2", start=205, sweep=130, width=10, bow=0, opacity=0.9):
    # Source mockup of the crescent bow: draw 3 arc pieces offset toward the viewer at the middle.
    import math
    out = ""
    n = 9
    for i in range(n):
        t = i / (n - 1)
        a = math.radians(start + sweep * t)
        ax = cx + math.cos(a) * r
        ay = cy - math.sin(a) * r
        off = math.sin(math.pi * t) * bow
        out += f'      <circle cx="{ax:.1f}" cy="{ay - off:.1f}" r="{width / 2 + math.sin(math.pi * t) * 0.6}" fill="{color}" opacity="{opacity}"/>\n'
    return out


def timeline(x, y, w, segments):
    out = f'      <rect x="{x}" y="{y}" width="{w}" height="16" rx="4" fill="#12161d"/>\n'
    cx = x
    total = sum(f for f, _, _ in segments)
    for frac, color, label in segments:
        seg = w * frac / total
        out += f'      <rect x="{cx:.0f}" y="{y}" width="{seg:.0f}" height="16" fill="{color}" opacity="0.85"/>\n'
        out += f'      <text x="{cx + seg / 2:.0f}" y="{y + 32}" text-anchor="middle" fill="#9aa4b2" font-size="10">{label}</text>\n'
        cx += seg
    return out


rows = []


def frame(slug, title, sub, body):
    folder = FRAMES / slug
    folder.mkdir(parents=True, exist_ok=True)
    note = title
    (folder / "frame.svg").write_text(HEAD.format(title=title, sub=sub) + body + NOTE.format(note=note) + TAIL, encoding="utf-8")
    look_for = sub
    verdict = "Looks right in the source mockup for " + slug + " (see LOOK-CHECK.md); confirm in Play on TahaLaptop."
    md = f"""# {title}

**What to look for:** {look_for}

**Looks right or off:** {verdict}

Source mockup drawn from the pass 66 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
"""
    (folder / "note.md").write_text(md, encoding="utf-8")
    rows.append((slug, title, look_for, verdict))


# R01 first seam chip
frame("r01-first-seam-chip", "R01 first seam hit shows a small warm chip",
      "PickaxeJuice CONFIG firstSeamChipSeconds 0.18, firstSeamChipSize 0.19; weakSpot count < needHits branch shows a small warm chip that fades and cleans up instead of hiding.",
      card(24, "before pass 66 - hit one no cue", panel() + rock() + line(30, 188, "count 1 < needHits: part hidden", "#ef7b7b") + line(30, 208, "first hit reads like a plain hit", "#9aa4b2"), "weak spot wait hidden on hit 1")
      + card(384, "after pass 66 - first-hit chip", panel() + rock() + ball(166, 112, 15, "#fff0d2") + ball(166, 112, 7, "#fffaf0") + line(30, 188, "small chip 0.19, fade 0.18 s", "#8fd694") + line(30, 208, "weak spot still starts on hit 2", "#ffd27a"), "count < needHits: chip 0.19 at hit point")
      + card(744, "look check", line(18, 64, "Smaller than weak spot 0.34.", "#dbe2ea") + line(18, 86, "Short life 0.18 s + 0.05 pad.", "#dbe2ea") + line(18, 108, "Clears before a fast second hit.", "#dbe2ea") + line(18, 130, "Weak spot count and hits kept.", "#dbe2ea") + line(18, 152, "Visual only, own pooled part.", "#dbe2ea"), "hit one reads stronger without stealing hit 2")
)

# R02 chip tint
frame("r02-chip-hit-tint", "R02 first-hit chip picks up the hit colour",
      "PickaxeJuice CONFIG firstSeamChipTint 0.12; weakSpot first-hit chip mixes 12% toward the hit colour.",
      card(24, "before pass 66 - no hit colour", panel() + rock() + ball(166, 112, 15, "#fff8e6") + line(30, 188, "plain warm chip", "#9aa4b2"), "no tint")
      + card(384, "after pass 66 - 12% hit colour", panel() + rock() + ball(166, 112, 15, "#ffeacb") + line(30, 188, "chipColour:Lerp(colour, 0.12)", "#8fd694") + line(30, 208, "takes the seam hit tone", "#ffd27a"), "chipTint 0.12 before white core")
      + card(744, "look check", line(18, 64, "Clamp 0 to 0.4.", "#dbe2ea") + line(18, 86, "Colour guard kept.", "#dbe2ea") + line(18, 108, "Weak spot tint 0.12 matches.", "#dbe2ea") + line(18, 130, "Only when colour is Color3.", "#dbe2ea") + line(18, 152, "Small hint, not a colour wash.", "#dbe2ea"), "chip matches the hit colour softly")
)

# R03 chip white
frame("r03-chip-white-core", "R03 first-hit chip keeps a white core",
      "PickaxeJuice CONFIG firstSeamChipWhite 0.30; weakSpot first-hit chip mixes 30% toward white after hit tint.",
      card(24, "before pass 66 - chip can look dim", panel() + rock(fill="#2a2e37") + ball(166, 112, 15, "#e4cfa8") + line(30, 188, "dim on dark rock", "#ef7b7b"), "no white core")
      + card(384, "after pass 66 - 30% white core", panel() + rock(fill="#2a2e37") + ball(166, 112, 15, "#f7ead4") + ball(166, 112, 7, "#fffdf7") + line(30, 188, "chipColour:Lerp(white, 0.30)", "#8fd694") + line(30, 208, "reads on dark rock and dark tiers", "#ffd27a"), "chipWhite 0.30 after tint")
      + card(744, "look check", line(18, 64, "Brighter than hit tint alone.", "#dbe2ea") + line(18, 86, "Still warmer than weak spot.", "#dbe2ea") + line(18, 108, "Clamp 0 to 0.6.", "#dbe2ea") + line(18, 130, "Runs before dark tier hint.", "#dbe2ea") + line(18, 152, "No blend or bloom added.", "#dbe2ea"), "chip reads clean on dark rock")
)

# R04 chip grow
frame("r04-chip-grow", "R04 first-hit chip pops larger as it fades",
      "PickaxeJuice CONFIG firstSeamChipGrow 1.55; weakSpot first-hit chip tween grows from 0.19 to 0.19 * 1.55 = 0.295 while fading out.",
      card(24, "start - size 0.19", panel() + rock() + ball(166, 112, 11, "#fff0d2") + line(30, 188, "near opaque start 0.06", "#9aa4b2"), "start shape")
      + card(384, "end - size 0.295, faded", panel() + rock() + ball(166, 112, 17, "#fff0d2", 0.35) + line(30, 188, "grows 1.55x while fading", "#8fd694") + line(30, 208, "reads as a struck flake", "#ffd27a"), "chipGrow 1.55 tween")
      + card(744, "look check", line(18, 64, "Pop is small, not a bloom.", "#dbe2ea") + line(18, 86, "Clamp 1 to 2.2.", "#dbe2ea") + line(18, 108, "Fades to transparency 1.", "#dbe2ea") + line(18, 130, "Pooled part reset on cleanup.", "#dbe2ea") + line(18, 152, "No weak spot size change.", "#dbe2ea"), "chip pops once and fades")
)

# R05 chip lift
frame("r05-chip-lift", "R05 first-hit chip sits slightly above the hit point",
      "PickaxeJuice CONFIG firstSeamChipLift 0.06; weakSpot first-hit chip is placed at at + Vector3.new(0, 0.06, 0) so it clears the seam face.",
      card(24, "at hit point - can sit in face", panel() + rock() + ball(166, 118, 13, "#fff0d2", 0.45) + line(30, 188, "chip can sink into seam face", "#ef7b7b"), "no lift")
      + card(384, "after pass 66 - lift 0.06", panel() + rock() + ball(166, 108, 13, "#fff0d2") + line(30, 188, "at + Vector3.new(0, 0.06, 0)", "#8fd694") + line(30, 208, "clears the seam face", "#ffd27a"), "chipLift 0.06")
      + card(744, "look check", line(18, 64, "Small lift, 0.06 studs.", "#dbe2ea") + line(18, 86, "Clamp 0 to 0.25.", "#dbe2ea") + line(18, 108, "Hit point unchanged.", "#dbe2ea") + line(18, 130, "No seam model moved.", "#dbe2ea") + line(18, 152, "Visual-only offset.", "#dbe2ea"), "chip clears the seam face")
)

# R06 chip alpha
frame("r06-chip-alpha", "R06 first-hit chip starts close to opaque",
      "PickaxeJuice CONFIG firstSeamChipAlpha 0.06; weakSpot first-hit chip sets part.Transparency = chipAlpha at start.",
      card(24, "before pass 66 - faint start", panel() + rock() + ball(166, 112, 13, "#fff0d2", 0.25) + line(30, 188, "faint start can vanish on dark rock", "#ef7b7b"), "high transparency")
      + card(384, "after pass 66 - alpha 0.06", panel() + rock() + ball(166, 112, 13, "#fff0d2", 1.0) + line(30, 188, "part.Transparency = chipAlpha", "#8fd694") + line(30, 208, "starts near opaque", "#ffd27a"), "chipAlpha 0.06")
      + card(744, "look check", line(18, 64, "Clamp 0 to 0.5.", "#dbe2ea") + line(18, 86, "Fades to 1 over chipSeconds.", "#dbe2ea") + line(18, 108, "Near opaque only at start.", "#dbe2ea") + line(18, 130, "No flat white flash.", "#dbe2ea") + line(18, 152, "Weak spot alpha 0.05 kept.", "#dbe2ea"), "chip reads at start then fades")
)

# R07 chip gap cap
frame("r07-chip-gap-cap", "R07 first-hit chip and cleanup fit before a fast second hit",
      "PickaxeJuice CONFIG firstSeamChipPad 0.05, firstSeamChipMaxLife 0.55; weakSpot caps chipSeconds = min(firstSeconds, max(0.04, chipMaxLife - chipPad)) and delays cleanup by chipSeconds + chipPad.",
      card(24, "before pass 66 - long config can linger", panel() + timeline(32, 88, 260, [(0.4, "#ffd27a", "chip up to 0.40"), (0.05, "#4a5568", "pad")]) + line(30, 176, "total up to 0.45 s; cleanup late", "#ffd27a"), "uncapped from config")
      + card(384, "after pass 66 - total cap 0.55 s", panel() + timeline(32, 88, 260, [(0.18, "#ffd27a", "chip 0.18"), (0.05, "#4a5568", "pad")]) + line(30, 176, "default total 0.23 s; max 0.55 s", "#8fd694") + line(30, 198, "clear gap before 0.703 s swing", "#ffd27a"), "chipMaxLife 0.55 - chipPad 0.05")
      + card(744, "look check", line(18, 64, "Default total 0.23 s with pad.", "#dbe2ea") + line(18, 86, "Worst case 0.55 s with pad.", "#dbe2ea") + line(18, 108, "Under fastest 0.703 s gap.", "#dbe2ea") + line(18, 130, "0.153 s clearance worst case.", "#dbe2ea") + line(18, 152, "Cleanup cancels tween and parks part.", "#dbe2ea"), "chip clears before hit 2 even in fast mining")
)

# R08 chip dark hint
frame("r08-chip-dark-hint", "R08 first-hit chip carries a 5% dark tier hint",
      "PickaxeJuice CONFIG firstSeamChipDarkHint 0.05; weakSpot first-hit chip adds 5% profile glow on obsidian and uranium only, after the white core.",
      card(24, "other six tiers - warm chip", panel() + rock(fill="#2a2e37") + ball(166, 112, 15, "#f7ead4") + line(30, 188, "neutral warm chip, no tier mix", "#9aa4b2"), "isDarkTier() false")
      + card(384, "obsidian/uranium - +5% glow", panel() + rock(fill="#2a2e37") + ball(126, 112, 15, "#edd6f7") + ball(206, 112, 15, "#ececf2") + line(30, 188, "isDarkTier(): Lerp(glow, 0.05)", "#8fd694") + line(30, 208, "stays warm and smaller than weak spot", "#ffd27a"), "chipDarkHint 0.05 after white")
      + card(744, "look check", line(18, 64, "Only obsidian and uranium.", "#dbe2ea") + line(18, 86, "Runs after white core.", "#dbe2ea") + line(18, 108, "Hint stays a hint (pass 65).", "#dbe2ea") + line(18, 130, "Other tiers unchanged.", "#dbe2ea") + line(18, 152, "Weak spot hint separate.", "#dbe2ea"), "chip reads on dark tiers without a cast")
)

# R09 slash bow
frame("r09-slash-crescent-bow", "R09 slash crescent bows toward the camera at its centre",
      "PickaxeJuice CONFIG slashCrescentBow 0.05; slash offsets each mid-arc segment toward the camera by sin(pi * t) * 0.05.",
      card(24, "before pass 66 - flat crescent", panel() + arc(166, 112, 58, "#ffe7c2", bow=0) + line(30, 188, "arc sits on one plane", "#9aa4b2"), "no camera-side bow")
      + card(384, "after pass 66 - bow 0.05", panel() + arc(166, 112, 58, "#ffe7c2", bow=8) + line(30, 188, "middle bows toward camera", "#8fd694") + line(30, 208, "crescent reads as a curve", "#ffd27a"), "sin(pi * t) * slashCrescentBow")
      + card(744, "look check", line(18, 64, "Clamp 0 to 0.2 studs.", "#dbe2ea") + line(18, 86, "Ends stay at original CFrame.", "#dbe2ea") + line(18, 108, "Centre moves 0.05 to camera.", "#dbe2ea") + line(18, 130, "Slash seconds and span kept.", "#dbe2ea") + line(18, 152, "No Trail/Aura/Attachment.", "#dbe2ea"), "crescent reads curved, not flat")
)

# R10 slash belly
frame("r10-slash-crescent-belly", "R10 slash crescent belly deepens at the centre",
      "PickaxeJuice CONFIG slashCrescentBelly 0.06; slash scales arc depth at mid-arc by 1 + sin(pi * t) * 0.06.",
      card(24, "before pass 66 - even depth", panel() + arc(166, 112, 58, "#ffe7c2", width=8, bow=8) + line(30, 188, "same depth along the arc", "#9aa4b2"), "no belly")
      + card(384, "after pass 66 - +6% centre depth", panel() + arc(166, 112, 58, "#ffe7c2", width=11, bow=8) + line(30, 188, "middle depth x1.06", "#8fd694") + line(30, 208, "crescent reads fuller", "#ffd27a"), "slashCrescentBelly 0.06")
      + card(744, "look check", line(18, 64, "Clamp 0 to 0.25.", "#dbe2ea") + line(18, 86, "Only Z depth changes.", "#dbe2ea") + line(18, 108, "Length, thin and tip kept.", "#dbe2ea") + line(18, 130, "Bow runs first.", "#dbe2ea") + line(18, 152, "No size growth in time.", "#dbe2ea"), "arc reads fuller at the centre")
)

# R11 slash bow white
frame("r11-slash-bow-white", "R11 bowed centre catches 3% warm white",
      "PickaxeJuice CONFIG slashBowWhite 0.03; slash mixes arc colour toward 255,248,232 by bendBand * 0.03 after the core white.",
      card(24, "before pass 66 - brow centre flat", panel() + arc(166, 112, 58, "#ffe0b0", width=11, bow=8) + line(30, 188, "centre same tone as rim", "#9aa4b2"), "no bow light")
      + card(384, "after pass 66 - +3% warm white", panel() + arc(166, 112, 58, "#ffe9c4", width=11, bow=8) + line(30, 188, "bendBand * 0.03 toward 255,248,232", "#8fd694") + line(30, 208, "bowed centre catches light", "#ffd27a"), "bowWhite 0.03 after coreWhite")
      + card(744, "look check", line(18, 64, "Clamp 0 to 0.2.", "#dbe2ea") + line(18, 86, "Runs after coreWhite.", "#dbe2ea") + line(18, 108, "Ends get no mix.", "#dbe2ea") + line(18, 130, "Core and rim cues kept.", "#dbe2ea") + line(18, 152, "Subtle lift, not a white bar.", "#dbe2ea"), "bowed centre catches light")
)

# R12 slash bow heat + print
frame("r12-slash-bow-heat", "R12 bowed centre warms 4% toward the hit colour",
      "PickaxeJuice CONFIG slashBowHeat 0.04; slash mixes arc colour toward hotColour by bendBand * 0.04 after bowWhite; pass 66 ready print added.",
      card(24, "before pass 66 - white only", panel() + arc(166, 112, 58, "#ffe9c4", width=11, bow=8) + line(30, 188, "light centre without heat", "#9aa4b2"), "no bow heat")
      + card(384, "after pass 66 - +4% hot colour", panel() + arc(166, 112, 58, "#ffe2b2", width=11, bow=8) + line(30, 188, "bendBand * 0.04 toward hotColour", "#8fd694") + line(30, 208, "bow reads warm and lit", "#ffd27a"), "bowHeat 0.04 after bowWhite")
      + card(744, "look check", line(18, 64, "Clamp 0 to 0.2.", "#dbe2ea") + line(18, 86, "Runs after bowWhite.", "#dbe2ea") + line(18, 108, "Transparency steps unchanged.", "#dbe2ea") + line(18, 130, "Stage 1/2/3 colours kept.", "#dbe2ea") + line(18, 152, "Prints pass 66 ready line.", "#dbe2ea"), "bowed centre reads warm and curved")
)

notes = "# Pickaxe feel pass 66 proof frames\n\nSource-based SVG mockups drawn from the pass 66 code values. Not live Studio Play screenshots.\n\n"
for slug, title, look_for, verdict in rows:
    notes += f"- `{slug}`: {look_for} - {verdict}\n"
(ROOT / "NOTES.md").write_text(notes, encoding="utf-8")

look_body = (
    card(24, "first seam hit reads stronger", panel() + rock(90, 62, 80, 78) + ball(130, 100, 15, "#f7ead4") + ball(130, 100, 7, "#fffdf7") + ball(232, 100, 22, "#f7ead4") + line(30, 164, "hit 1: small 0.19 chip, 0.18 s fade", "#8fd694") + line(30, 184, "hit 2: weak spot 0.34, tiered, 0.55 s", "#ffd27a") + line(30, 204, "chip total 0.23 s, cap 0.55 s < 0.703 gap", "#dbe2ea"), "hit one reads stronger, hit two keeps weak spot")
    + card(384, "swing arc reads as a curved crescent", panel() + arc(166, 100, 58, "#ffe6b8", width=11, bow=8) + line(30, 184, "bow 0.05 toward camera + belly 0.06", "#8fd694") + line(30, 204, "centre catches +3% white, +4% hot", "#ffd27a"), "arc curves toward camera and glows at centre")
    + card(744, "pass 64-65 watch items still hold", line(18, 64, "Hints subtle on obsidian/uranium.", "#8fd694") + line(18, 86, "Chip adds only 5% dark hint.", "#8fd694") + line(18, 108, "Beats: shade 0.02, dust 0.03 s.", "#8fd694") + line(18, 130, "Weak spot clears 0.063 s before gap.", "#8fd694") + line(18, 152, "Chip clears before hit 2.", "#8fd694") + line(18, 174, "No mine, model or movement change.", "#dbe2ea"), "all pass 64-65 watch items retained")
)
(ROOT / "look-check.svg").write_text(
    HEAD.format(title="Pickaxe feel pass 66 look check", sub="Compare the pass 66 code look against the first-hit and swing-arc goal plus pass 64-65 watch items. Source mockup, not live Play.")
    + look_body
    + NOTE.format(note="first seam hit shows a small warm chip, swing arc bows and catches light, hints stay subtle and weak spot still clears before fast swings")
    + TAIL, encoding="utf-8")

look_md = """# Pickaxe feel pass 66 look check

Source-based look review against the pass 66 code, `docs/PICKAXE-SHAPE.md` and the pass 64-65 watch items. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **First hit on a seam reads stronger.** Before pass 66, the `weakSpot` branch `if count < needHits then` hid the pooled part on hit one, so hit one had no seam cue beyond the normal hit set. Pass 66 shows a small warm chip on that first seam hit: size 0.19 (`firstSeamChipSize`), fade 0.18 s (`firstSeamChipSeconds`), 12% hit colour (`firstSeamChipTint`), 30% white core (`firstSeamChipWhite`), 5% dark tier hint on obsidian/uranium (`firstSeamChipDarkHint`), 1.55x pop (`firstSeamChipGrow`), lift 0.06 (`firstSeamChipLift`), near-opaque start 0.06 (`firstSeamChipAlpha`), cleanup pad 0.05 (`firstSeamChipPad`) and life cap 0.55 s (`firstSeamChipMaxLife`). Default total is 0.23 s, worst case 0.55 s, leaving 0.153 s before the fastest 0.703 s swing gap. The weak spot itself still starts on hit two (`weakSpotHits = 2`), so the two cues read as a build: small chip then bigger tiered weak spot.
- **Swing arc reads as a curved crescent.** Pass 66 bows the middle of the slash toward the camera by 0.05 studs (`slashCrescentBow`), deepens the middle Z depth by 6% (`slashCrescentBelly`), and lets the bowed centre catch 3% warm white (`slashBowWhite`) and 4% hot hit colour (`slashBowHeat`). The end segments stay on the original CFrame; no new part, Trail, Aura or Attachment.
- **Pass 64-65 watch items still hold.** Dark tier hints stay subtle because the chip adds only 5% glow on obsidian/uranium. The short hold beats stay at 0.02 s shade and 0.03 s dust. The weak spot still clears 0.063 s before the fastest uranium swing. The chip clears before hit two even when a long chip seconds value is set.

## Still weird or worth a look (not changed in pass 66)

1. **All eight tiers still share one CC0 silhouette.** `steel`, `titanium`, `obsidian` and `void` are still Option A copies of `starter`. Per-tier blades need Option C re-exports. Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`.** That removes the cloned `SurfaceAppearance` and leaves flat `Slate` + trim. Pass 66 tunes effect scripts only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content, untouched.
4. **New watch items.** Check in Play that the first-hit chip reads as a stronger hit one and does not look like a second weak spot or a stray dot; check the chip clears before a fast second hit; check the bowed crescent reads curved and not warped from the side; check the warm centre light stays subtle on all stages and tiers; check the chip dark hint stays a hint on obsidian and uranium.
5. **Weak spot, chip, break cues and ore flavours are visual only.** No damage, seam health, drops or protected `Pickaxe.luau` behaviour changed.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
"""
(ROOT / "LOOK-CHECK.md").write_text(look_md, encoding="utf-8")

proof = """# Pickaxe feel pass 66 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `firstSeamChipSeconds = 0.18`, `firstSeamChipSize = 0.19`: the `count < needHits` branch in `weakSpot` shows a small warm chip on the first seam hit instead of hiding the pooled part.
2. `firstSeamChipTint = 0.12`: chip mixes 12% toward the hit colour.
3. `firstSeamChipWhite = 0.30`: chip mixes 30% toward white so it reads on dark rock.
4. `firstSeamChipGrow = 1.55`: chip pops to 1.55x size as it fades.
5. `firstSeamChipLift = 0.06`: chip sits 0.06 studs above the hit point.
6. `firstSeamChipAlpha = 0.06`: chip starts close to opaque.
7. `firstSeamChipPad = 0.05`, `firstSeamChipMaxLife = 0.55`: chip seconds capped to `min(firstSeconds, max(0.04, chipMaxLife - chipPad))`; cleanup delayed by `chipSeconds + chipPad` and cancels tween then parks the part. Worst case 0.55 s total, under the fastest 0.703 s swing gap.
8. `firstSeamChipDarkHint = 0.05`: obsidian and uranium add 5% glow after the white core.
9. `slashCrescentBow = 0.05`: slash mid-arc segments bow toward the camera.
10. `slashCrescentBelly = 0.06`: slash mid-arc depth grows 6%.
11. `slashBowWhite = 0.03`: bowed centre mixes 3% warm white after core white.
12. `slashBowHeat = 0.04`: bowed centre mixes 4% hot hit colour after bow white; pass 66 ready print added.

New print: `[Juice] feel pass 66 ready: first seam hit chip reads stronger, slash crescent bows and catches warm light at its centre`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-first-seam-chip
- r02-chip-hit-tint
- r03-chip-white-core
- r04-chip-grow
- r05-chip-lift
- r06-chip-alpha
- r07-chip-gap-cap
- r08-chip-dark-hint
- r09-slash-crescent-bow
- r10-slash-crescent-belly
- r11-slash-bow-white
- r12-slash-bow-heat

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass66.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass66_base.py` 3 tests OK first; focused movement 65 OK.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1686 OK (skipped 211).
- BETA and map copies byte-identical (`cmp`).
"""
(ROOT / "proof.md").write_text(proof, encoding="utf-8")
print("wrote", len(rows), "frames + notes, look-check, LOOK-CHECK, proof")
