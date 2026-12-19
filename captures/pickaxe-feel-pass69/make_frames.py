"""Generate pass 69 proof frame mockups and notes (TEST ONLY, source-based, not live Play screenshots)."""
from __future__ import annotations
from pathlib import Path
import math

ROOT = Path("captures/pickaxe-feel-pass69")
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


def flake(cx, cy, w, h, fill, rot=0, opacity=1.0):
    return f'      <rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w}" height="{h}" rx="3" fill="{fill}" opacity="{opacity}" transform="rotate({rot} {cx} {cy})"/>\n'


def arc(cx, cy, r=52, color="#ffe7c2", width=9, bow=9, lead=0, tail=0, lead_follow=0, tail_follow=0,
        thick=1.0, center=1.0, tail_thin=0.0, crest=0.0, opacity=0.9):
    out = ""
    n = 9
    for i in range(n):
        t = i / (n - 1)
        a = math.radians(205 + 130 * t)
        rr = r
        if i == n - 1:
            rr += lead * 1.25
        elif i == n - 2:
            rr += lead_follow
        if i == 0:
            rr -= tail
        elif i == 1:
            rr -= tail_follow
        px = cx + math.cos(a) * rr
        py = cy - math.sin(a) * rr - math.sin(math.pi * t) * bow - math.sin(math.pi * t) * crest
        band = 1 - abs(t - 0.5) * 2
        wid = (width / 2 * (1 + band * (center - 1)) * (1 - (1 - t) * tail_thin)) * thick
        wid = max(1.5, wid)
        out += f'      <ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{wid:.1f}" ry="4.5" fill="{color}" opacity="{opacity}"/>\n'
    return out


def frame(slug, title, sub, body, verdict="Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop."):
    folder = FRAMES / slug
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "frame.svg").write_text(HEAD.format(title=title, sub=sub) + body + NOTE.format(note=title) + TAIL, encoding="utf-8")
    (folder / "note.md").write_text(
        f"# {title}\n\n**What to look for:** {sub}\n\n**Looks right or off:** {verdict}\n\n"
        "Source mockup drawn from the pass 69 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.\n",
        encoding="utf-8")
    rows.append((slug, title, sub))


frame("r01-lead-follow-cap", "R01 lead follow is capped so the forward join cannot crowd the arc",
      "PickaxeJuice CONFIG slashFollowMax 0.04; slash caps leadFollow with math.min after CONFIG.slashLeadFollow (0.03) and before the lead follow CFrame move.",
      card(24, "pass 68 - follow up to 0.15", panel() + arc(165, 128, lead=14, lead_follow=18) + line(30, 164, "config could push next segment too far out", "#ef7b7b"), "forward join could step out of line")
      + card(384, "pass 69 - capped at 0.04", panel() + arc(165, 128, lead=14, lead_follow=6) + line(30, 164, "lead 0.06, next 0.03, cap 0.04", "#8fd694") + line(30, 186, "forward arc stays one smooth curve", "#ffd27a"), "arc keeps its curve")
      + card(744, "look check", line(18, 64, "Cap clamp 0..0.15, default 0.04.") + line(18, 86, "Runs after leadFollow local, before move.") + line(18, 108, "Default 0.03 unchanged.") + line(18, 130, "Key and tail follow unchanged.") + line(18, 152, "No new part or tween."), "forward join stays joined")
)

frame("r02-tail-follow-cap", "R02 tail follow is capped so the back join cannot shorten the arc",
      "PickaxeJuice CONFIG slashTailFollowMax 0.03; slash caps tailFollow with math.min after CONFIG.slashTailFollow (0.02) and before the tail follow CFrame move.",
      card(24, "pass 68 - follow up to 0.12", panel() + arc(165, 128, tail=10, tail_follow=14) + line(30, 164, "config could pull next segment too far in", "#ef7b7b"), "back arc could look short or clumped")
      + card(384, "pass 69 - capped at 0.03", panel() + arc(165, 128, tail=10, tail_follow=5) + line(30, 164, "tail 0.04, next 0.02, cap 0.03", "#8fd694") + line(30, 186, "back arc tapers as one curve", "#ffd27a"), "tail tapers without clump")
      + card(744, "look check", line(18, 64, "Cap clamp 0..0.12, default 0.03.") + line(18, 86, "Runs after tailFollow local, before move.") + line(18, 108, "Default 0.02 unchanged.") + line(18, 130, "Count >= 3 rule unchanged.") + line(18, 152, "Tail draw and tail thin kept."), "back join stays joined")
)

frame("r03-chip-grow-cap", "R03 chip grow is capped so the flake stays small and clears before hit two",
      "PickaxeJuice CONFIG firstSeamChipGrowCap 1.7; weakSpot caps chipGrow with math.min after CONFIG.firstSeamChipGrow (1.55, clamp 2.2) and before the chip tween.",
      card(24, "old clamp - grow up to 2.2x", panel() + line(30, 84, "hit 1 at 0.19 studs", "#9aa4b2") + flake(160, 105, 40, 24, "#fff0d2", 20) + line(30, 164, "could grow into a large square", "#ef7b7b"), "too big for a small flake")
      + card(384, "pass 69 - capped at 1.7x", panel() + line(30, 84, "hit 1 at 0.19 studs", "#9aa4b2") + flake(160, 105, 31, 18, "#fff0d2", 20) + line(30, 164, "default grow 1.55, cap 1.7", "#8fd694") + line(30, 186, "life cap 0.55 s and pad 0.05 kept", "#ffd27a"), "small flake, clears before hit 2")
      + card(744, "look check", line(18, 64, "Cap clamp 1..2.2, default 1.7.") + line(18, 86, "Runs after grow local, before tween.") + line(18, 108, "Pitch 12 and tilt 20 unchanged.") + line(18, 130, "Hit-two Ball restore unchanged.") + line(18, 152, "Dark hint cap 0.06 unchanged."), "stays a small flake")
)

frame("r04-break-white-cap", "R04 breaking warm lift is capped so it never reads as a flash",
      "PickaxeJuice CONFIG slashBreakWhiteMax 0.035; slash caps breakWhite with math.min after CONFIG.slashBreakWhite (0.03, clamp 0.15) before the colour mix.",
      card(24, "old clamp - up to 0.15 white", panel() + '<rect x="110" y="94" width="90" height="34" rx="8" fill="#fff7e6" opacity="0.9"/>' + line(30, 164, "strong config could wash the centre white", "#ef7b7b"), "could read as a flash")
      + card(384, "pass 69 - capped at 0.035", panel() + '<rect x="110" y="94" width="90" height="34" rx="8" fill="#fff1dc" opacity="0.7"/>' + line(30, 164, "breakWhite 0.03, cap 0.035", "#8fd694") + line(30, 186, "only on state.impactBreaking == true", "#ffd27a"), "warm lift stays soft")
      + card(744, "look check", line(18, 64, "Cap clamp 0..0.15, default 0.035.") + line(18, 86, "Runs before colour mix, after breakWhite.") + line(18, 108, "Normal hit stays exactly pass 68.") + line(18, 130, "bowSoft 0.03 still pulls base colour.") + line(18, 152, "Glint cap 0.03 still applies."), "no flash on breaking blow")
)

frame("r05-break-rim-cap", "R05 breaking rim glow is capped so the edge stays clean, not flashy",
      "PickaxeJuice CONFIG slashBreakRimMax 0.18; slash caps rimGlow with math.min after CONFIG.slashBreakRim is added (0.14 + 0.03) and before rim alpha.",
      card(24, "old clamp - rim up to 0.40", panel() + arc(165, 128, color="#fffdf2", opacity=1.0) + line(30, 164, "high config could bloom the rim", "#ef7b7b"), "rim could read as a flash")
      + card(384, "pass 69 - capped at 0.18", panel() + arc(165, 128, color="#ffe7c2", opacity=0.93) + line(30, 164, "break rim 0.14 + 0.03 = 0.17", "#8fd694") + line(30, 186, "cap 0.18 keeps headroom", "#ffd27a"), "rim reads stronger, still clean")
      + card(744, "look check", line(18, 64, "Cap clamp 0..0.4, default 0.18.") + line(18, 86, "Runs after rimGlow add, before rim alpha.") + line(18, 108, "Default 0.17 under cap.") + line(18, 130, "Normal hit rim 0.14 unchanged.") + line(18, 152, "rimHeat and rimWhite kept."), "edge stays clean")
)

frame("r06-break-span-cap", "R06 breaking span boost is capped so the arc never over-widens into a clump",
      "PickaxeJuice CONFIG slashBreakSpanMax 0.10; slash caps breakSpan with math.min after CONFIG.slashBreakSpan (0.08, clamp 0.25) before the span scale.",
      card(24, "old clamp - span + up to 25%", panel() + arc(160, 128, r=58) + line(30, 164, "could fan wide and clump with joins", "#ef7b7b"), "too wide on the final hit")
      + card(384, "pass 69 - boost capped at 10%", panel() + arc(163, 128, r=54) + line(30, 164, "break span 0.08, cap 0.10", "#8fd694") + line(30, 186, "clear finite arc, not a fan", "#ffd27a"), "last hit wider, still a crescent")
      + card(744, "look check", line(18, 64, "Cap clamp 0..0.25, default 0.10.") + line(18, 86, "Runs before span * (1 + breakSpan).") + line(18, 108, "Default 0.08 under cap.") + line(18, 130, "Normal hit span unchanged.") + line(18, 152, "Follow caps 0.04 / 0.03 still apply."), "arc stays clean")
)

frame("r07-break-thick", "R07 breaking blow thickens the whole arc a little",
      "PickaxeJuice CONFIG slashBreakThick 0.10; slash multiplies thin by 1.10 when state.impactBreaking == true after local thin and before the arc Size lines.",
      card(24, "normal hit - base thickness", panel() + arc(165, 128) + line(30, 164, "thin = thickness * taper", "#9aa4b2"), "normal arc body")
      + card(384, "breaking blow - thin + 10%", panel() + arc(165, 128, thick=1.10) + line(30, 164, "thin * (1 + 0.10)", "#8fd694") + line(30, 186, "clamp 0..0.3, default 0.10", "#ffd27a"), "body reads fuller and stronger")
      + card(744, "look check", line(18, 64, "Only state.impactBreaking == true.") + line(18, 86, "Runs before every Size line that uses thin.") + line(18, 108, "Center width and taper unchanged.") + line(18, 130, "Normal hit identical to pass 68.") + line(18, 152, "No new part."), "fuller body, not fatter smear")
)

frame("r08-break-center-width", "R08 breaking blow fills the middle of the arc a little wider",
      "PickaxeJuice CONFIG slashBreakCenterWidth 0.08; slash sets breakCenter 0.08 when breaking and adds a second centre Size line after the base centre width line.",
      card(24, "normal hit - centre + 6%", panel() + arc(165, 128, center=1.06) + line(30, 164, "centerWidth 0.06 by centerBand", "#9aa4b2"), "normal centre fill")
      + card(384, "breaking blow - centre + 8% more", panel() + arc(165, 128, center=1.14) + line(30, 164, "centerWidth + breakCenter", "#8fd694") + line(30, 186, "breakCenter 0 when not breaking", "#ffd27a"), "centre reads fuller on final hit")
      + card(744, "look check", line(18, 64, "breakCenter 0.08, clamp 0..0.2.") + line(18, 86, "Base centre Size line kept intact.") + line(18, 108, "breakCenter 0 outside breaking.") + line(18, 130, "Belly and bow unchanged.") + line(18, 152, "Normal hit identical to pass 68."), "centre fuller, shape kept")
)

frame("r09-break-lead-flare", "R09 breaking blow stretches the lead tip a little longer",
      "PickaxeJuice CONFIG slashBreakLeadFlare 0.08; slash adds arc.Size.X * (1 + lead * breakLeadFlare) when breaking after the tipGrow line.",
      card(24, "normal hit - tipGrow 0.16", panel() + arc(165, 128, lead=14) + line(30, 164, "lead tip X * 1.16", "#9aa4b2"), "normal tip")
      + card(384, "breaking blow - + 0.08 more", panel() + arc(162, 128, lead=21) + line(30, 164, "lead tip X * 1.08 more", "#8fd694") + line(30, 186, "clamp 0..0.25, default 0.08", "#ffd27a"), "tip streaks out, not detached")
      + card(744, "look check", line(18, 64, "Only lead = 1 segment extends.") + line(18, 86, "Runs after tipGrow, before tipFlare.") + line(18, 108, "Non-lead segments unchanged.") + line(18, 130, "leadReach 0.06 + breakLead 0.03 kept.") + line(18, 152, "No new part."), "tip longer, arc joined")
)

frame("r10-break-tail-thin", "R10 breaking blow tapers the tail a little thinner",
      "PickaxeJuice CONFIG slashBreakTailThin 0.06; slash adds 0.06 to tailThin when breaking, clamped 0.5, after local tailThin and before the tail Size line.",
      card(24, "normal hit - tailThin 0.10", panel() + arc(165, 128, tail_thin=0.10) + line(30, 164, "tail Y * (1 - 0.10 * (1-t))", "#9aa4b2"), "normal tail")
      + card(384, "breaking blow - tailThin 0.16", panel() + arc(165, 128, tail_thin=0.16) + line(30, 164, "tail a touch thinner than before", "#8fd694") + line(30, 186, "clamp 0..0.2, default 0.06", "#ffd27a"), "tail sharpens, still joined")
      + card(744, "look check", line(18, 64, "Only breaking blow, tailThin clamp 0..0.5.") + line(18, 86, "Runs before tail Size line.") + line(18, 108, "Tail draw 0.04 + breakTail 0.02 kept.") + line(18, 130, "tailFollow 0.02 keeps the join.") + line(18, 152, "No new part."), "tail tapers cleanly")
)

frame("r11-break-crest", "R11 breaking blow lifts the crest of the arc a touch more",
      "PickaxeJuice CONFIG slashBreakCrest 0.04; slash adds Vector3.new(0, bendBand * 0.04, 0) when breaking after centerLift and before arc.Color.",
      card(24, "normal hit - bend 0.04 + lift 0.02", panel() + arc(165, 128, bow=9, crest=0) + line(30, 164, "centre rises 0.06 at bendBand 1", "#9aa4b2"), "normal crest height")
      + card(384, "breaking blow - + 0.04 crest", panel() + arc(165, 134, bow=9, crest=2) + line(30, 164, "centre rises 0.04 more", "#8fd694") + line(30, 186, "clamp 0..0.15, default 0.04", "#ffd27a"), "crest reads proud on final hit")
      + card(744, "look check", line(18, 64, "Only breaking blow, clamp 0..0.15.") + line(18, 86, "Runs after centerLift CFrame line.") + line(18, 108, "Uses bendBand so ends stay put.") + line(18, 130, "Bow and belly add on top.") + line(18, 152, "No new part."), "lifted crest reads full")
)

frame("r12-break-stagger", "R12 breaking blow trails its segments a touch longer and prints ready",
      "PickaxeJuice CONFIG slashBreakStagger 0.004; slash adds 0.004 to stagger when breaking, clamped 0.02, after local stagger and before delay = order * stagger. Print: [Juice] feel pass 69 ready.",
      card(24, "normal hit - stagger 0.012", panel() + line(30, 84, "segments trail 0.012 s apart", "#9aa4b2") + arc(165, 128) + line(30, 164, "delay = order * 0.012", "#9aa4b2"), "normal trail timing")
      + card(384, "breaking blow - stagger 0.016", panel() + line(30, 84, "segments trail 0.004 s more", "#8fd694") + arc(165, 128, thick=1.10, center=1.14) + line(30, 164, "final arc sweeps out a little longer", "#8fd694") + line(30, 186, "[Juice] feel pass 69 ready print added", "#ffd27a"), "final arc lingers just enough")
      + card(744, "look check", line(18, 64, "Only breaking blow, clamp 0..0.02.") + line(18, 86, "Runs before delay = order * stagger.") + line(18, 108, "Tail hold 0.020 unchanged.") + line(18, 130, "Afterglow and hold timing kept.") + line(18, 152, "Normal hits identical to pass 68."), "trail reads stronger, no lag")
)

notes = ["# Pickaxe feel pass 69 proof frames", "", "Source-based SVG mockups drawn from the pass 69 code values. Not live Studio Play screenshots.", ""]
notes += [f"- `{s}`: {t}" for s, t, _ in rows]
(ROOT / "NOTES.md").write_text("\n".join(notes) + "\n", encoding="utf-8")

look = [HEAD.format(title="Pickaxe feel pass 69 look check (source mockups, not live Play)", sub="Pass 68 watch items and breaking blow arc body checked against docs/PICKAXE-SHAPE.md")]
look.append(card(24, "pass 68 watch caps", line(18, 62, "Lead follow cap 0.04, tail follow cap 0.03.", "#8fd694") + line(18, 88, "Chip grow cap 1.7 keeps flake small.", "#8fd694") + line(18, 114, "Break white cap 0.035 stops flash.", "#8fd694") + line(18, 140, "Break rim cap 0.18, span cap 0.10.", "#8fd694") + line(18, 166, "Defaults under caps, normal hits same.", "#8fd694"), "watch items capped"))
look.append(card(384, "pass 69 breaking arc body", line(18, 62, "Whole arc thick +10% on break.", "#8fd694") + line(18, 88, "Centre fill +0.08, lead tip +0.08.", "#8fd694") + line(18, 114, "Tail thin +0.06, crest lift 0.04.", "#8fd694") + line(18, 140, "Trailing stagger +0.004 s.", "#8fd694") + line(18, 166, "Only state.impactBreaking == true.", "#ffd27a"), "final hit fuller, no flash"))
look.append(card(744, "still weird / content", line(18, 62, "One CC0 silhouette for all eight tiers.") + line(18, 88, "Obsidian/uranium flat Slate, no SurfaceAppearance.") + line(18, 114, "Thin 0.285 edge from CC0 mesh.") + line(18, 140, "Not fixed by effect scripts.") + line(18, 166, "Needs Master / guardian look."), "open content flags"))
look_txt = """# Pickaxe feel pass 69 look check

Source-based look review against the pass 69 code, `docs/PICKAXE-SHAPE.md`, the pass 68 watch items and the breaking blow arc. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Follow joins cannot crowd or shorten the arc.** `slashFollowMax = 0.04` caps the lead follow (default 0.03) and `slashTailFollowMax = 0.03` caps the tail follow (default 0.02). Default values stay as pass 68, but a high config can no longer step the join out of line or pull the back arc short.
- **Chip stays a small flake.** `firstSeamChipGrowCap = 1.7` caps `chipGrow` (default 1.55, old clamp 2.2) before the chip tween. The 0.55 s cap with 0.05 pad, pitch 12, tilt 20, twist 45, warm edge 4%, dark hint cap 0.06 and hit-two Ball restore are unchanged.
- **Breaking row boosts stay subtle.** `slashBreakWhiteMax = 0.035` caps the breaking warm white lift (default 0.03), `slashBreakRimMax = 0.18` caps the breaking rim glow (default 0.17), and `slashBreakSpanMax = 0.10` caps the breaking span boost (default 0.08). Normal hits and other thresholds are unchanged.
- **Breaking blow arc reads fuller, not just wider.** Only when `state.impactBreaking == true`: `slashBreakThick = 0.10` thickens the whole arc; `slashBreakCenterWidth = 0.08` fills the middle more (second centre Size line, base line kept); `slashBreakLeadFlare = 0.08` stretches only the lead tip; `slashBreakTailThin = 0.06` sharpens the tail; `slashBreakCrest = 0.04` lifts the crest by `bendBand`; `slashBreakStagger = 0.004` trails the segments 0.004 s longer. All are clamped; normal hits stay identical to pass 68.
- **Pass 68 watch items are answered in code:** pitched chip stays small and clears before hit two; joins cannot clump or shorten the arc; caps keep stage 2/3 and dark hint subtle; breaking blow reads wider, fuller and brighter without a flash. Confirm in Play.

## Still weird or worth a look (not changed in pass 69)

1. **All eight tiers still share one CC0 silhouette.** Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`** and remove cloned `SurfaceAppearance`. Effect scripts only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content.
4. **New watch items.** Check in Play: the capped joins still look smooth and the arc is not too short on stage 3; the breaking arc body does not look bloated or smeared at stage 3; the longer lead tip and thinner tail do not detach from the arc; the extra 0.004 s stagger does not feel slow or laggy; the break warm lift and rim glow stay clean and not flashy.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
"""
(ROOT / "LOOK-CHECK.md").write_text(look_txt, encoding="utf-8")
look.append("  </g>\n</svg>\n")
(ROOT / "look-check.svg").write_text("".join(look), encoding="utf-8")

slugs = "\n".join(f"- {s}" for s, _, _ in rows)
proof = f"""# Pickaxe feel pass 69 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `slashFollowMax = 0.04`: caps the lead follow so the forward join cannot crowd the arc.
2. `slashTailFollowMax = 0.03`: caps the tail follow so the back join cannot shorten the arc.
3. `firstSeamChipGrowCap = 1.7`: caps chip grow so the flake stays small and clears before hit two.
4. `slashBreakWhiteMax = 0.035`: caps the breaking warm white lift so it never reads as a flash.
5. `slashBreakRimMax = 0.18`: caps the breaking rim glow so the edge stays clean.
6. `slashBreakSpanMax = 0.10`: caps the breaking span boost so the arc never over-widens into a clump.
7. `slashBreakThick = 0.10`: breaking blow thickens the whole arc 10%.
8. `slashBreakCenterWidth = 0.08`: breaking blow fills the middle of the arc wider.
9. `slashBreakLeadFlare = 0.08`: breaking blow stretches the lead tip longer.
10. `slashBreakTailThin = 0.06`: breaking blow tapers the tail thinner.
11. `slashBreakCrest = 0.04`: breaking blow lifts the crest by bendBand.
12. `slashBreakStagger = 0.004`: breaking blow trails segments 0.004 s longer; pass 69 ready print added.

New print: `[Juice] feel pass 69 ready: follow joins and breaking boosts are capped, breaking blow arc body is thicker, fuller, longer at the tip, thinner at the tail and lifted at the crest`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

{slugs}

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass69.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass69_base.py` 3 tests OK first; focused movement 65 OK.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1731 OK (skipped 211).
- BETA and map copies byte-identical (`cmp`); `PickaxeJuice.luau` 37990 B, `PickaxeJuiceClient.luau` 158953 B, `PickaxeCarry.luau` unchanged 131702 B.
"""
(ROOT / "proof.md").write_text(proof, encoding="utf-8")
print("wrote", len(rows), "frames + notes, look-check, LOOK-CHECK, proof")
