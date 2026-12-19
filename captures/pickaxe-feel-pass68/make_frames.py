"""Generate pass 68 proof frame mockups and notes (TEST ONLY, source-based, not live Play screenshots)."""
from __future__ import annotations
from pathlib import Path
import math

ROOT = Path("captures/pickaxe-feel-pass68")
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
rows = []


def card(x, title, body, label):
    return (f'    <g transform="translate({x} 78)">\n'
            f'      <rect width="330" height="238" rx="10" fill="#202633" stroke="#3a4658"/>\n'
            f'      <text x="12" y="22" fill="#ffd27a" font-weight="700">{title}</text>\n'
            f'{body}      <text x="12" y="218" fill="#9aa4b2">{label}</text>\n'
            f'    </g>\n')


def panel(x=20, y=50, w=290, h=126):
    return f'      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#10141b"/>\n'


def line(x, y, text, color="#9aa4b2"):
    return f'      <text x="{x}" y="{y}" fill="{color}" font-size="12">{text}</text>\n'


def flake(cx, cy, w, h, fill, rot=0, opacity=1.0, skew_y=0.0):
    tr = f"rotate({rot} {cx} {cy})" + (f" skewY({skew_y})" if skew_y else "")
    return f'      <rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w}" height="{h}" rx="3" fill="{fill}" opacity="{opacity}" transform="{tr}"/>\n'


def rock(x=120, y=62, w=94, h=84, fill="#3a3f49"):
    return f'      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="#565d6a"/>\n'


def arc(cx, cy, r=52, color="#ffe7c2", width=9, bow=9, lead=0, tail=0, lead_follow=0, tail_follow=0, rim=False, opacity=0.9):
    out = ""
    n = 11
    for i in range(n):
        t = i / (n - 1)
        a = math.radians(205 + 130 * t)
        rr = r
        if i == n - 1:
            rr += lead
        elif i == n - 2:
            rr += lead_follow
        if i == 0:
            rr -= tail
        elif i == 1:
            rr -= tail_follow
        px = cx + math.cos(a) * rr
        py = cy - math.sin(a) * rr - math.sin(math.pi * t) * bow
        wid = width / 2 + math.sin(math.pi * t) * 1.2
        col = "#fff7e6" if (rim and i in (0, n - 1)) else color
        out += f'      <ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{wid:.1f}" ry="4.5" fill="{col}" opacity="{opacity}"/>\n'
        out += f'      <circle cx="{px:.1f}" cy="{py:.1f}" r="1.3" fill="#9aa4b2" opacity="0.6"/>\n'
    return out


def frame(slug, title, sub, body, verdict="Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop."):
    folder = FRAMES / slug
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "frame.svg").write_text(HEAD.format(title=title, sub=sub) + body + NOTE.format(note=title) + TAIL, encoding="utf-8")
    (folder / "note.md").write_text(
        f"# {title}\n\n**What to look for:** {sub}\n\n**Looks right or off:** {verdict}\n\n"
        "Source mockup drawn from the pass 68 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.\n",
        encoding="utf-8")
    rows.append((slug, title, sub))


VT = "Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop."

frame("r01-chip-pitch", "R01 chip pitches off plane so the twist reads struck, not square",
      "PickaxeJuice CONFIG firstSeamChipPitch 12; weakSpot adds CFrame.Angles(rad(chipPitch), 0, 0) after the 20 deg tilt and before chipColour.",
      card(24, "pass 67 - flat in-plane spin", panel() + rock() + flake(160, 106, 30, 18, "#fff0d2", 20) + line(30, 162, "square face turns in plane only", "#ef7b7b"), "can read as a spinning square")
      + card(384, "pass 68 - pitched flake", panel() + rock() + flake(160, 104, 30, 12, "#fff0d2", 20, 1.0, -10) + line(30, 162, "12 deg pitch shows thickness and angle", "#8fd694") + line(30, 184, "adds to 20 deg tilt, pooled part kept", "#ffd27a"), "flips off plane, reads rock chip")
      + card(744, "look check", line(18, 64, "Pitch adds to tilt, does not replace it.") + line(18, 86, "Clamp 0..30, default 12.") + line(18, 108, "Runs before colour and tween.") + line(18, 130, "Hit-two Ball restore unchanged.") + line(18, 152, "Twist stays 45 deg in plane."), "struck flake, not square")
)

frame("r02-lead-follow", "R02 next segment follows the lead reach so arc stays joined",
      "PickaxeJuice CONFIG slashLeadFollow 0.03; slash leadOrder == 1 segment moves radial * 0.03 after lead reach (0.06 on lead).",
      card(24, "pass 67 - only lead moves", panel() + arc(165, 128, lead=14) + line(30, 164, "lead steps out; next segment left behind", "#ef7b7b"), "small notch in forward arc")
      + card(384, "pass 68 - next segment follows", panel() + arc(165, 128, lead=14, lead_follow=6) + line(30, 164, "lead 0.06 out, next 0.03 out", "#8fd694") + line(30, 186, "forward arc stays one smooth curve", "#ffd27a"), "no kink at the lead")
      + card(744, "look check", line(18, 64, "leadOrder == 1 only, clamp 0..0.15.") + line(18, 86, "Runs after lead reach, before tail.") + line(18, 108, "Count 8 segments; lead still longest.") + line(18, 130, "Span and radius unchanged.") + line(18, 152, "No new part or tween."), "arc stays joined")
)

frame("r03-tail-follow", "R03 segment before tail follows the draw so back arc stays joined",
      "PickaxeJuice CONFIG slashTailFollow 0.02; slash leadOrder == count - 2 segment moves radial * 0.02 after tail draw (0.04 max on tail).",
      card(24, "pass 67 - only tail pulls in", panel() + arc(165, 128, tail=10) + line(30, 164, "tail steps in; next segment left out", "#ef7b7b"), "small notch in back arc")
      + card(384, "pass 68 - next segment follows", panel() + arc(165, 128, tail=10, tail_follow=5) + line(30, 164, "tail 0.04 in, next 0.02 in", "#8fd694") + line(30, 186, "back arc tapers as one curve", "#ffd27a"), "no kink at the tail")
      + card(744, "look check", line(18, 64, "Runs only when count >= 3.") + line(18, 86, "Clamp 0..0.12, default 0.02.") + line(18, 108, "Runs after tail draw, before lift.") + line(18, 130, "Tail still thinnest via tailThin.") + line(18, 152, "Breaking breakTail adds on top."), "arc tapers smoothly")
)

frame("r04-bow-glint-cap", "R04 centre glint is capped so it stays subtle",
      "PickaxeJuice CONFIG slashBowGlintCap 0.03; slash caps bowGlint with math.min after CONFIG.slashBowGlint clamp 0.1.",
      card(24, "old clamp - up to 0.10 glint", panel() + '<rect x="50" y="86" width="230" height="16" rx="8" fill="#2c3442"/>' + '<rect x="50" y="86" width="230" height="16" rx="8" fill="#ffe7c2" opacity="0.1"/>' + line(30, 146, "config could lower alpha 0.10 at centre", "#ef7b7b"), "could read as a flash")
      + card(384, "pass 68 - capped at 0.03", panel() + '<rect x="50" y="86" width="230" height="16" rx="8" fill="#2c3442"/>' + '<rect x="50" y="86" width="230" height="16" rx="8" fill="#ffe7c2" opacity="0.03"/>' + line(30, 146, "default 0.02, max 0.03", "#8fd694") + line(30, 168, "after crestGlint, before lead glint", "#ffd27a"), "subtle centre glint")
      + card(744, "look check", line(18, 64, "Cap clamp 0..0.1, default 0.03.") + line(18, 86, "bendBand weights centre only.") + line(18, 108, "Does not touch rim or lead glint.") + line(18, 130, "Transparency floor 0.02 kept.") + line(18, 152, "Stage bow white separate and capped."), "glint stays subtle")
)

frame("r05-bow-white-max", "R05 stage bow white is capped so later hits stay subtle",
      "PickaxeJuice CONFIG slashBowWhiteMax 0.045; slash caps bowWhite after the stage 2/3 1.15x scale and before the bow white colour mix.",
      card(24, "old clamp - up to 0.20 white", panel() + '<rect x="60" y="100" width="52" height="30" rx="6" fill="#ffe7c2" opacity="0.2"/>' + line(30, 160, "strong config could wash centre white", "#ef7b7b"), "too bright on stage 2/3")
      + card(384, "pass 68 - capped at 0.045", panel() + '<rect x="60" y="100" width="52" height="30" rx="6" fill="#ffe7c2" opacity="0.045"/>' + line(30, 160, "stage 1: 0.03; stage 2/3: 0.0345", "#8fd694") + line(30, 182, "cap 0.045 leaves headroom", "#ffd27a"), "warm lift stays soft")
      + card(744, "look check", line(18, 64, "Default bowWhite 0.03 * 1.15 = 0.0345.") + line(18, 86, "Cap clamp 0..0.2, default 0.045.") + line(18, 108, "Cap runs before colour mix.") + line(18, 130, "Stage 1 unchanged at 0.03.") + line(18, 152, "bowSoft and bowGlint cap follow."), "stage boost subtle")
)

frame("r06-chip-dark-cap", "R06 dark tier chip hint is capped so it stays a hint",
      "PickaxeJuice CONFIG firstSeamChipDarkCap 0.06; weakSpot caps darkHint with math.min after CONFIG.firstSeamChipDarkHint clamp 0.2 on dark tiers only.",
      card(24, "old clamp - up to 0.20 tier mix", panel() + rock(fill="#34333c") + flake(166, 106, 30, 18, "#9b8bd6", 20) + line(30, 164, "chip could drift far from weak spot palette", "#ef7b7b"), "too much tier colour")
      + card(384, "pass 68 - capped at 0.06", panel() + rock(fill="#34333c") + flake(166, 106, 30, 18, "#f4e8d6", 20, 0.94) + flake(166, 106, 30, 18, "#9b8bd6", 20, 0.05) + line(30, 164, "default 5% mix, max 6%, dark tiers only", "#8fd694") + line(30, 186, "obsidian and uranium only", "#ffd27a"), "hint stays a hint")
      + card(744, "look check", line(18, 64, "Cap clamp 0..0.2, default 0.06.") + line(18, 86, "Runs inside isDarkTier() block only.") + line(18, 108, "Six other tiers get no tier mix.") + line(18, 130, "Warm edge runs before dark hint.") + line(18, 152, "Weak spot hit-two hint unchanged."), "dark hint stays hint")
)

frame("r07-break-span", "R07 breaking blow widens the arc a little",
      "PickaxeJuice CONFIG slashBreakSpan 0.08; slash multiplies span by 1.08 when state.impactBreaking == true after hitStreakSpan.",
      card(24, "normal hit - span set", panel() + arc(165, 128) + line(30, 164, "span = base * feel * arc * hitStreak", "#9aa4b2"), "base arc width")
      + card(384, "breaking blow - span + 8%", panel() + arc(158, 128, r=56) + line(30, 164, "span = span * 1.08", "#8fd694") + line(30, 186, "clamp 0..0.25, default 0.08", "#ffd27a"), "final hit reads wider and stronger")
      + card(744, "look check", line(18, 64, "Only state.impactBreaking == true.") + line(18, 86, "Runs after hitStreakSpan and before tilt.") + line(18, 108, "Stage tilt and jitter unchanged.") + line(18, 130, "Shared span for every segment.") + line(18, 152, "No new part, tween or trail."), "last hit reads distinct")
)

frame("r08-break-bow", "R08 breaking blow bows the crescent a little deeper",
      "PickaxeJuice CONFIG slashBreakBow 0.03; slash multiplies slashCrescentBow by 1.03 when breaking, clamped 0.2, before the bow CFrame step.",
      card(24, "normal hit - bow 0.05", panel() + arc(165, 128, bow=9) + line(30, 164, "bow = slashCrescentBow 0.05", "#9aa4b2"), "baseline bow")
      + card(384, "breaking blow - bow 0.0515", panel() + arc(165, 128, bow=10) + line(30, 164, "bow * 1.03, clamp 0..0.2", "#8fd694") + line(30, 186, "belly and turn add after", "#ffd27a"), "curve feels fuller, still gentle")
      + card(744, "look check", line(18, 64, "Only breaking blow, clamp 0..0.15.") + line(18, 86, "Scales bow before bow CFrame line.") + line(18, 108, "Belly 0.06 and turn 8 unchanged.") + line(18, 130, "Break lead 0.03 / tail 0.02 add on.") + line(18, 152, "Centre white and rim lift subtle."), "deep bow reads full")
)

frame("r09-break-lead", "R09 breaking blow reaches the lead tip a little further",
      "PickaxeJuice CONFIG slashBreakLead 0.03; slash adds 0.03 to leadReach when breaking, clamped 0.25, before the lead radial move.",
      card(24, "normal hit - lead 0.06", panel() + arc(165, 128, lead=14) + line(30, 164, "leadReach = 0.06", "#9aa4b2"), "normal lead reach")
      + card(384, "breaking blow - lead 0.09", panel() + arc(162, 128, lead=21) + line(30, 164, "leadReach = 0.06 + 0.03", "#8fd694") + line(30, 186, "next segment follows via leadFollow", "#ffd27a"), "lead reads eager without kink")
      + card(744, "look check", line(18, 64, "Only breaking blow, clamp 0..0.15.") + line(18, 86, "leadReach clamp 0..0.25 after add.") + line(18, 108, "leadFollow 0.03 still follows.") + line(18, 130, "tipGrow and tipFlare unchanged.") + line(18, 152, "No new part."), "tip reaches, arc joined")
)

frame("r10-break-white", "R10 breaking blow adds a small warm white lift at the bowed centre",
      "PickaxeJuice CONFIG slashBreakWhite 0.03; slash mixes arc colour toward 255,248,232 by bendBand * 0.03 when breaking, after bowSoft.",
      card(24, "normal hit - soft centre", panel() + '<rect x="120" y="96" width="70" height="30" rx="8" fill="#ffe7c2" opacity="0.72"/>' + line(30, 160, "white 0.03 + hot 0.04 - soft 0.03", "#9aa4b2"), "warm centre subtle")
      + card(384, "breaking blow - small lift", panel() + '<rect x="120" y="96" width="70" height="30" rx="8" fill="#fff4df" opacity="0.79"/>' + line(30, 160, "+ bendBand * 0.03 toward warm white", "#8fd694") + line(30, 182, "runs before core transparency", "#ffd27a"), "breaking centre reads brighter, not flashy")
      + card(744, "look check", line(18, 64, "Only breaking blow, clamp 0..0.15.") + line(18, 86, "Runs after bowSoft, before crestGlint.") + line(18, 108, "Warm white 255,248,232 matches core.") + line(18, 130, "bowSoft still pulls base 3%.") + line(18, 152, "Glint cap 0.03 unchanged."), "warm lift stays subtle")
)

frame("r11-break-tail", "R11 breaking blow draws the tail in a little more",
      "PickaxeJuice CONFIG slashBreakTail 0.02; slash adds 0.02 to tailDraw when breaking, clamped 0.2, before the tail radial move.",
      card(24, "normal hit - tail 0.04", panel() + arc(165, 128, tail=10) + line(30, 164, "tailDraw = 0.04 max", "#9aa4b2"), "normal tail draw")
      + card(384, "breaking blow - tail 0.06", panel() + arc(165, 128, tail=15, tail_follow=5) + line(30, 164, "tailDraw + 0.02, clamp 0..0.2", "#8fd694") + line(30, 186, "next segment follows via tailFollow", "#ffd27a"), "tail tapers deeper, arc stays joined")
      + card(744, "look check", line(18, 64, "Only breaking blow, clamp 0..0.1.") + line(18, 86, "Runs before tail draw CFrame.") + line(18, 108, "tailFollow 0.02 applied after.") + line(18, 130, "tailThin 0.10 and tailLift 0.07 kept.") + line(18, 152, "No new part."), "tail draws in cleanly")
)

frame("r12-break-rim", "R12 breaking blow lifts the rim glint a touch and prints ready",
      "PickaxeJuice CONFIG slashBreakRim 0.03; slash adds 0.03 to rimGlow when breaking, clamped 0.4, before rim heat and rim alpha. Print: [Juice] feel pass 68 ready.",
      card(24, "normal hit - rim glow 0.14", panel() + arc(165, 128, rim=True, opacity=0.86) + line(30, 164, "rimGlow = 0.14", "#9aa4b2"), "clean rim")
      + card(384, "breaking blow - rim glow 0.17", panel() + arc(165, 128, rim=True, opacity=0.93) + line(30, 164, "rimGlow = 0.14 + 0.03", "#8fd694") + line(30, 186, "before rim heat and rim alpha", "#ffd27a") + line(30, 204, "[Juice] feel pass 68 ready print added", "#ffd27a"), "rim reads stronger on last hit")
      + card(744, "look check", line(18, 64, "Only breaking blow, clamp 0..0.15.") + line(18, 86, "rimGlow clamp 0..0.4 after add.") + line(18, 108, "rimHeat 0.08 and rimWhite 0.04 kept.") + line(18, 130, "No breaking blow: values identical.") + line(18, 152, "Print worded for play check."), "final hit reads stronger, subtle")
)

notes = ["# Pickaxe feel pass 68 proof frames", "", "Source-based SVG mockups drawn from the pass 68 code values. Not live Studio Play screenshots.", ""]
notes += [f"- `{s}`: {t}" for s, t, _ in rows]
(ROOT / "NOTES.md").write_text("\n".join(notes) + "\n", encoding="utf-8")

look = [HEAD.format(title="Pickaxe feel pass 68 look check (source mockups, not live Play)", sub="Pass 67 watch items and breaking blow arc changes checked against docs/PICKAXE-SHAPE.md")]
look.append(card(24, "pass 67 watch items", line(18, 62, "Chip pitch 12 deg off plane, Ball restored.", "#8fd694") + line(18, 88, "Chip dark hint cap 6%, 5% default dark only.", "#8fd694") + line(18, 114, "Lead/tail follow joins keep arc smooth.", "#8fd694") + line(18, 140, "Glint cap 0.03, bow white cap 0.045.", "#8fd694") + line(18, 166, "Stage 2/3 lift 1.15x still subtle.", "#8fd694"), "watch items addressed"))
look.append(card(384, "pass 68 breaking blow arc", line(18, 62, "span +8%, bow +3%, lead +0.03.", "#8fd694") + line(18, 88, "tail +0.02, warm white +0.03.", "#8fd694") + line(18, 114, "rimGlow +0.03, all clamped.", "#8fd694") + line(18, 140, "Only state.impactBreaking == true.", "#ffd27a") + line(18, 166, "Normal hits and combo stages unchanged.", "#ffd27a"), "last hit reads stronger"))
look.append(card(744, "still weird / content", line(18, 62, "One CC0 silhouette for all eight tiers.") + line(18, 88, "Obsidian/uranium flat Slate, no SurfaceAppearance.") + line(18, 114, "Thin 0.285 edge from CC0 mesh.") + line(18, 140, "Not fixed by effect scripts.") + line(18, 166, "Needs Master / guardian look."), "open content flags"))
look_txt = """# Pickaxe feel pass 68 look check

Source-based look review against the pass 68 code, `docs/PICKAXE-SHAPE.md`, the pass 67 watch items and the breaking blow arc. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Chip twist reads struck, not square.** Pass 68 adds `firstSeamChipPitch = 12`: after the 20 degree tilt, the chip pitches 12 degrees off plane (`CFrame.Angles(rad(chipPitch), 0, 0)`), so its thin face and thickness show while the 45 degree twist runs. The block shape, 1.25 wide / 0.55 flat size, warm 4% edge and hit-two Ball restore are unchanged.
- **Crescent arc stays joined.** Pass 68 adds `slashLeadFollow = 0.03` so the segment after the lead follows the 0.06 outward reach, and `slashTailFollow = 0.02` so the segment before the tail follows the 0.04 inward draw. The arc curve now stays smooth from side and front without a notch at either end.
- **Warm centre and dark hint stay subtle.** `slashBowGlintCap = 0.03` caps the 0.02 centre glint, and `slashBowWhiteMax = 0.045` caps stage 2/3 bow white (0.03 * 1.15 = 0.0345 default). `firstSeamChipDarkCap = 0.06` caps the 5% obsidian/uranium tier hint on the chip only.
- **Breaking blow swing reads stronger than a normal hit.** Only when `state.impactBreaking == true`, the slash arc gets `slashBreakSpan = 0.08` wider span, `slashBreakBow = 0.03` deeper bow, `slashBreakLead = 0.03` further lead reach, `slashBreakTail = 0.02` deeper tail draw, `slashBreakWhite = 0.03` warm white lift at the bowed centre and `slashBreakRim = 0.03` rim glint. Each is clamped and runs before the existing colour and transparency lines. Normal hits are identical to pass 67.
- **Pass 67 watch items are answered in code:** chip reads as a pitched flake and hit-two weak spot is still Ball; twist is off-plane; crescent joins are smooth; glint and stage boost are capped; dark hint is capped. Confirm in Play.

## Still weird or worth a look (not changed in pass 68)

1. **All eight tiers still share one CC0 silhouette.** Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`** and remove cloned `SurfaceAppearance`. Effect scripts only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content.
4. **New watch items.** Check in Play: the pitched chip still reads as a small flake and disappears before hit two; the crescent lead/tail follow does not make the arc look short or clumped; the 0.03 glint cap and 0.045 bow white cap keep stage 2/3 gentle; the 0.06 dark chip hint stays a hint on obsidian/uranium; the breaking blow arc reads a little wider, fuller and brighter than a normal hit without a flash.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
"""
(ROOT / "LOOK-CHECK.md").write_text(look_txt, encoding="utf-8")
look.append("  </g>\n</svg>\n")
(ROOT / "look-check.svg").write_text("".join(look), encoding="utf-8")

slugs = "\n".join(f"- {s}" for s, _, _ in rows)
proof = f"""# Pickaxe feel pass 68 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `firstSeamChipPitch = 12`: chip pitches 12 degrees off plane after the 20 degree tilt so the twist reads struck, not a square.
2. `slashLeadFollow = 0.03`: segment after the lead follows the lead reach so the forward arc stays joined.
3. `slashTailFollow = 0.02`: segment before the tail follows the tail draw so the back arc stays joined.
4. `slashBowGlintCap = 0.03`: caps the centre glint so it stays subtle.
5. `slashBowWhiteMax = 0.045`: caps stage 2/3 bow white so the stage boost stays subtle.
6. `firstSeamChipDarkCap = 0.06`: caps the dark tier chip hint so it stays a hint on obsidian/uranium.
7. `slashBreakSpan = 0.08`: breaking blow widens the arc span 8%.
8. `slashBreakBow = 0.03`: breaking blow deepens the crescent bow 3%.
9. `slashBreakLead = 0.03`: breaking blow reaches the lead tip 0.03 further.
10. `slashBreakWhite = 0.03`: breaking blow adds a 3% warm white lift at the bowed centre.
11. `slashBreakTail = 0.02`: breaking blow draws the tail 0.02 further in.
12. `slashBreakRim = 0.03`: breaking blow lifts the rim glint 0.03; pass 68 ready print added.

New print: `[Juice] feel pass 68 ready: chip pitches off plane, crescent joins follow lead and tail, glint and stage light stay capped, breaking blow arc reads stronger`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

{slugs}

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass68.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass68_base.py` 3 tests OK first; focused movement 65 OK.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1716 OK (skipped 211).
- BETA and map copies byte-identical (`cmp`); `PickaxeJuice.luau` 37547 B, `PickaxeJuiceClient.luau` 155520 B, `PickaxeCarry.luau` unchanged 131702 B.
"""
(ROOT / "proof.md").write_text(proof, encoding="utf-8")
print("wrote", len(rows), "frames + notes, look-check, LOOK-CHECK, proof")
