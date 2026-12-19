"""Generate pass 71 proof frame mockups and notes (TEST ONLY, source-based, not live Play screenshots)."""
from __future__ import annotations
from pathlib import Path
import math

ROOT = Path("captures/pickaxe-feel-pass71")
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


def arc(cx, cy, r=50, color="#ffe7c2", width=9, bow=9, span_deg=130, thick=1.0, center=1.0, opacity=0.9, floor=0.0):
    out = ""
    n = 9
    span = span_deg * max(floor, 0.6)
    for i in range(n):
        t = i / (n - 1)
        a = math.radians(205 + span * t)
        px = cx + math.cos(a) * r
        py = cy - math.sin(a) * r - math.sin(math.pi * t) * bow
        band = 1 - abs(t - 0.5) * 2
        wid = max(1.5, (width / 2 * (1 + band * (center - 1))) * thick)
        out += f'      <ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{wid:.1f}" ry="4.5" fill="{color}" opacity="{opacity}"/>\n'
    return out


def spark_burst(cx, cy, reach=38, up=0.55, color="#ffe7c2", size=1.0, count=7, white=0.0):
    out = ""
    for i in range(count):
        ang = math.radians(200 + i * (140 / max(1, count - 1)))
        x = math.cos(ang) * reach
        y = abs(math.sin(ang)) * reach * (0.55 + up * 0.45)
        col = "#fff8e8" if white > 0.5 and i % 2 == 0 else color
        ln = 14 * size * (0.8 + 0.1 * (i % 3))
        out += f'      <line x1="{cx + x:.1f}" y1="{cy - y:.1f}" x2="{cx + x * 1.6:.1f}" y2="{cy - y - ln:.1f}" stroke="{col}" stroke-width="{3 * size:.1f}" stroke-linecap="round" opacity="0.95"/>\n'
    return out


def hit(cx, cy, side=0, lift=0, fwd=0, label="swing start"):
    rock = f'      <rect x="{cx - 18}" y="{cy - 22}" width="44" height="44" rx="6" fill="#3a3f49" stroke="#565d6a"/>\n'
    sx = cx + side
    sy = cy - lift
    slash = f'      <path d="M{sx - 26} {sy + 10 + fwd} Q{sx} {sy - 26 + fwd} {sx + 30} {sy + 4 + fwd}" stroke="#ffe7c2" stroke-width="6" fill="none" opacity="0.9"/>\n'
    dot = f'      <circle cx="{sx}" cy="{sy + fwd}" r="3" fill="#ffd27a"/>\n'
    return rock + slash + dot


def frame(slug, title, sub, body, verdict="Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop."):
    folder = FRAMES / slug
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "frame.svg").write_text(HEAD.format(title=title, sub=sub) + body + NOTE.format(note=title) + TAIL, encoding="utf-8")
    (folder / "note.md").write_text(
        f"# {title}\n\n**What to look for:** {sub}\n\n**Looks right or off:** {verdict}\n\n"
        "Source mockup drawn from the pass 71 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.\n",
        encoding="utf-8")
    rows.append((slug, title, sub))


frame("r01-span-floor-stage", "R01 span floor applies only from stage 2 so low-stage arcs keep their width",
      "PickaxeJuice CONFIG slashSpanFloorStage 2; slash sets spanFloor 0 when stage < 2 after the slashSpanFloor 0.94 line and before the span max.",
      card(24, "pass 70 - floor on every stage", panel() + arc(165, 128, floor=0.94) + line(30, 164, "stage 1 forced up to 94% of base", "#ef7b7b"), "low-stage arc could be too wide")
      + card(384, "pass 71 - floor from stage 2", panel() + arc(165, 128, floor=1.0) + line(30, 164, "stage 1 keeps its own span", "#8fd694") + line(30, 186, "stage 2/3 still floored at 0.94", "#ffd27a"), "stage 1 free, stage 3 safe")
      + card(744, "look check", line(18, 64, "floor stage clamp 1..3, default 2.") + line(18, 86, "spanFloor 0 when stage < floor stage.") + line(18, 108, "Stage 2/3 floor unchanged.") + line(18, 130, "Break span cap 0.10 still applies.") + line(18, 152, "No new part or tween."), "low-stage arcs not too wide")
)

frame("r02-stagger-ceil", "R02 total break stagger is capped so the final arc stays snappy",
      "PickaxeJuice CONFIG slashBreakStaggerCeil 0.016; slash caps stagger with math.min after the breakStagger add and before local order.",
      card(24, "old - total stagger can pass 0.016", panel() + line(30, 84, "stagger 0.03 + breakStagger", "#9aa4b2") + line(30, 114, "trailing segments drag the sweep", "#ef7b7b"), "arc feels slow")
      + card(384, "pass 71 - total capped at 0.016 s", panel() + line(30, 84, "base 0.012 + break 0.004 = 0.016", "#9aa4b2") + line(30, 114, "stagger = min(stagger, 0.016)", "#8fd694") + line(30, 146, "default sits at the cap", "#ffd27a"), "final arc stays snappy")
      + card(744, "look check", line(18, 64, "Ceil clamp 0..0.05, default 0.016.") + line(18, 86, "Runs after breakStagger add.") + line(18, 108, "Runs before order and delay.") + line(18, 130, "Tail hold 0.020 unchanged.") + line(18, 152, "Normal hits unchanged."), "trail stays snappy")
)

frame("r03-spark-reach-max", "R03 break spark reach is capped so the shower never looks messy",
      "PickaxeJuice CONFIG breakSparkReachMax 0.35; sparks caps breakSparkReach with math.min after CONFIG.breakSparkReach (0.30) before the reach multiply.",
      card(24, "old clamp - reach up to 1.50x", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=92, up=0.5, count=9) + line(30, 200, "sparks fly past the hit face", "#ef7b7b"), "messy wide spray")
      + card(384, "pass 71 - reach boost capped at 0.35", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=48, up=0.5) + line(30, 200, "breakSparkReach 0.30, max 0.35", "#8fd694") + line(30, 174, "wide shower, stays tidy", "#ffd27a"), "wide but tidy")
      + card(744, "look check", line(18, 64, "Max clamp 0..0.5, default 0.35.") + line(18, 86, "Default 0.30 sits under max.") + line(18, 108, "Runs before reach * (1 + boost).") + line(18, 130, "Reach result clamp 0..6 kept.") + line(18, 152, "Normal hit reach unchanged."), "shower not messy")
)

frame("r04-spark-white-max", "R04 break spark white is capped so the core never blows out",
      "PickaxeJuice CONFIG breakSparkWhiteMax 0.12; sparks caps breakSparkWhite with math.min after CONFIG.breakSparkWhite (0.08) before the white lerp.",
      card(24, "old clamp - white up to 0.25", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=44, up=0.55, color="#fffdf6", white=0.9) + line(30, 200, "sparks blow out to near white", "#ef7b7b"), "too white")
      + card(384, "pass 71 - white mix capped at 0.12", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=44, up=0.55, color="#ffd08a", white=0.8) + line(30, 200, "breakSparkWhite 0.08, max 0.12", "#8fd694") + line(30, 174, "warm core glints, palette kept", "#ffd27a"), "white core reads clean")
      + card(744, "look check", line(18, 64, "Max clamp 0..0.25, default 0.12.") + line(18, 86, "Default 0.08 sits under max.") + line(18, 108, "Runs after breakSparkHot.") + line(18, 130, "Runs before white lerp.") + line(18, 152, "Normal hit colour unchanged."), "white stays clean")
)

frame("r05-spark-hot-max", "R05 break spark heat is capped so the shower never turns orange",
      "PickaxeJuice CONFIG breakSparkHotMax 0.12; sparks caps breakSparkHot with math.min after CONFIG.breakSparkHot (0.10) before the hot colour lerp.",
      card(24, "old clamp - heat up to 0.30", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=44, up=0.55, color="#ff9c3c") + line(30, 200, "sparks read orange, off palette", "#ef7b7b"), "too orange")
      + card(384, "pass 71 - heat mix capped at 0.12", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=44, up=0.55, color="#ffd08a") + line(30, 200, "breakSparkHot 0.10, max 0.12", "#8fd694") + line(30, 174, "warm core, tier palette kept", "#ffd27a"), "warm, not orange")
      + card(744, "look check", line(18, 64, "Max clamp 0..0.3, default 0.12.") + line(18, 86, "Default 0.10 sits under max.") + line(18, 108, "Runs before hot colour lerp.") + line(18, 130, "White core runs after it.") + line(18, 152, "Normal hit colour unchanged."), "shower not orange")
)

frame("r06-spark-life-max", "R06 break spark life is capped so sparks fade before a fast next swing",
      "PickaxeJuice CONFIG breakSparkLifeMax 0.45; sparks caps seconds with math.min after the breakSparkLife multiply and before local safeColour.",
      card(24, "old clamp - life up to 0.70 s", panel() + line(30, 84, "sparks still live during fast swing", "#9aa4b2") + line(30, 114, "break shower overlaps next hit", "#ef7b7b"), "sparks outstay the swing gap")
      + card(384, "pass 71 - life capped at 0.45 s", panel() + line(30, 84, "0.38 * 1.12 = 0.426 s, cap 0.45 s", "#9aa4b2") + line(30, 114, "seconds = min(seconds, 0.45)", "#8fd694") + line(30, 146, "clears before the fastest swing", "#ffd27a"), "sparks fade in time")
      + card(744, "look check", line(18, 64, "Max clamp 0.2..0.7, default 0.45.") + line(18, 86, "Runs after breakSparkLife multiply.") + line(18, 108, "Tween and cleanup use seconds.") + line(18, 130, "Normal spark life 0.38 unchanged.") + line(18, 152, "No new part."), "clears before next swing")
)

frame("r07-swing-side-stage", "R07 stage 2 and 3 start their swing-start slash further to the swing side",
      "PickaxeJuice CONFIG swingSlashSideStage 0.04; pickaxeHeadPoint adds 0.04 to swingSide when stage >= 2 before the side offset, followed by swingSlashSideCap 0.38.",
      card(24, "pass 70 - same side offset every stage", panel() + hit(160, 106, side=0) + line(30, 200, "stage 1, 2, 3 start at side 0.28", "#9aa4b2"), "stage 2/3 start in same lane")
      + card(384, "pass 71 - diagonal side shift on stage 2/3", panel() + hit(146, 104, side=0) + hit(160, 106, side=-14) + hit(172, 104, side=14) + line(30, 200, "stage 1 center, stage 2 left, stage 3 right", "#8fd694") + line(30, 180, "side 0.28 + 0.04, cap 0.38", "#ffd27a"), "later stages start further to their side")
      + card(744, "look check", line(18, 64, "Stage shift clamp 0..0.12, default 0.04.") + line(18, 86, "Stage 1 gets no shift.") + line(18, 108, "Side cap clamp 0.1..0.6, default 0.38.") + line(18, 130, "Same side sign: stage 2 left, stage 3 right.") + line(18, 152, "No new part or tween."), "diagonal swings read wider")
)

frame("r08-swing-lift-stage", "R08 stage 2 and 3 lift the swing-start slash a touch higher",
      "PickaxeJuice CONFIG swingSlashLiftStage 0.03; pickaxeHeadPoint adds 0.03 to swingLift when stage >= 2 before the UpVector offset.",
      card(24, "pass 70 - lift 0.10 every stage", panel() + hit(160, 110, lift=0) + line(30, 200, "swing-start slash sits at 0.10", "#9aa4b2"), "same height every stage")
      + card(384, "pass 71 - stage 2/3 lift + 0.03", panel() + hit(160, 110, lift=0) + hit(160, 100, lift=6) + line(30, 200, "stage 1 0.10, stage 2/3 0.13", "#8fd694") + line(30, 180, "clamp 0..0.1, default 0.03", "#ffd27a"), "later swings start higher")
      + card(744, "look check", line(18, 64, "Lift shift clamp 0..0.1, default 0.03.") + line(18, 86, "Stage 1 gets no shift.") + line(18, 108, "Runs before UpVector offset.") + line(18, 130, "Forward shift also runs on stage 2/3.") + line(18, 152, "No new part."), "lift reads clean")
)

frame("r09-swing-forward-stage", "R09 stage 2 and 3 start the swing-start slash further forward",
      "PickaxeJuice CONFIG swingSlashForwardStage 0.04; pickaxeHeadPoint adds 0.04 to swingForward when stage >= 2 before the LookVector offset.",
      card(24, "pass 70 - forward 0.18 every stage", panel() + hit(160, 108, fwd=0) + line(30, 200, "swing-start slash sits 0.18 out", "#9aa4b2"), "same depth every stage")
      + card(384, "pass 71 - stage 2/3 forward + 0.04", panel() + hit(160, 108, fwd=0) + hit(160, 102, fwd=5) + line(30, 200, "stage 1 0.18, stage 2/3 0.22", "#8fd694") + line(30, 180, "clamp 0..0.12, default 0.04", "#ffd27a"), "later swings start closer to target")
      + card(744, "look check", line(18, 64, "Forward shift clamp 0..0.12, default 0.04.") + line(18, 86, "Stage 1 gets no shift.") + line(18, 108, "Runs before LookVector offset.") + line(18, 130, "Point finite check still runs after.") + line(18, 152, "No new part."), "forward shift reads eager")
)

frame("r10-swing-side-cap", "R10 total swing-start side offset is capped so the start slash stays in the swing lane",
      "PickaxeJuice CONFIG swingSlashSideCap 0.38; pickaxeHeadPoint caps swingSide with math.min after the stage side shift and before the RightVector offset.",
      card(24, "old - config side could reach 0.40 + 0.12", panel() + hit(150, 106, side=-40) + line(30, 200, "start slash drifts off the swing lane", "#ef7b7b"), "start slash too far to the side")
      + card(384, "pass 71 - total side capped at 0.38", panel() + hit(152, 106, side=0) + hit(176, 106, side=16) + line(30, 200, "default 0.28 + 0.04 = 0.32, cap 0.38", "#8fd694") + line(30, 180, "clamp 0.1..0.6, default 0.38", "#ffd27a"), "start slash stays near the swing")
      + card(744, "look check", line(18, 64, "Side cap clamp 0.1..0.6, default 0.38.") + line(18, 86, "Runs after stage side shift.") + line(18, 108, "Runs before RightVector offset.") + line(18, 130, "Stage 1 side 0.28 under cap.") + line(18, 152, "No new part."), "side offset stays in lane")
)

frame("r11-break-center-stage", "R11 stage 3 break centre fill is held a little lower so the arc stays clean",
      "PickaxeJuice CONFIG slashBreakCenterStage 0.09; slash caps breakCenter with math.min when stage >= 3 after slashBreakCenterMax 0.10 and before the centre Size line.",
      card(24, "stages 1/2 - centre cap 0.10", panel() + arc(165, 128, center=1.08) + line(30, 164, "breakCentre 0.08, max 0.10", "#9aa4b2"), "normal break centre fill")
      + card(384, "stage 3 - centre held at 0.09", panel() + arc(165, 128, center=1.08) + line(30, 164, "stage >= 3: min(breakCenter, 0.09)", "#8fd694") + line(30, 186, "default 0.08 still fits under cap", "#ffd27a"), "stage 3 centre stays clean")
      + card(744, "look check", line(18, 64, "Stage cap clamp 0..0.2, default 0.09.") + line(18, 86, "Runs after slashBreakCenterMax.") + line(18, 108, "Only when stage >= 3.") + line(18, 130, "Non-breaking breakCenter 0 unchanged.") + line(18, 152, "No new part."), "clean centre at stage 3")
)

frame("r12-break-thick-stage", "R12 stage 3 break thick boost is held a little lower and prints ready",
      "PickaxeJuice CONFIG slashBreakThickStage 0.12; slash caps breakThick with math.min when stage >= 3 after slashBreakThickMax 0.14 and before thin multiply. Print: [Juice] feel pass 71 ready.",
      card(24, "stages 1/2 - thick cap 0.14", panel() + arc(165, 128, thick=1.10) + line(30, 164, "breakThick 0.10, max 0.14", "#9aa4b2"), "normal break thick")
      + card(384, "stage 3 - thick held at 0.12", panel() + arc(165, 128, thick=1.10) + line(30, 164, "stage >= 3: min(breakThick, 0.12)", "#8fd694") + line(30, 186, "stage 3 arc body stays clean", "#ffd27a") + line(30, 204, "[Juice] feel pass 71 ready print added", "#ffd27a"), "clean body at stage 3")
      + card(744, "look check", line(18, 64, "Stage cap clamp 0..0.3, default 0.12.") + line(18, 86, "Runs after slashBreakThickMax.") + line(18, 108, "Only when stage >= 3 and breaking.") + line(18, 130, "Default 0.10 under cap.") + line(18, 152, "No new part."), "thick stays clean at stage 3")
)

notes = ["# Pickaxe feel pass 71 proof frames", "", "Source-based SVG mockups drawn from the pass 71 code values. Not live Studio Play screenshots.", ""]
notes += [f"- `{s}`: {t}" for s, t, _ in rows]
(ROOT / "NOTES.md").write_text("\n".join(notes) + "\n", encoding="utf-8")

look = [HEAD.format(title="Pickaxe feel pass 71 look check (source mockups, not live Play)", sub="Pass 70 watch items and stage 2/3 swing-start slash shift checked against docs/PICKAXE-SHAPE.md")]
look.append(card(24, "pass 70 watch caps", line(18, 62, "Spark reach max 0.35, white max 0.12.", "#8fd694") + line(18, 88, "Spark hot max 0.12 keeps it not orange.", "#8fd694") + line(18, 114, "Spark life max 0.45 s clears fast swings.", "#8fd694") + line(18, 140, "Span floor from stage 2 only.", "#8fd694") + line(18, 166, "Stagger ceil 0.016 s, stage 3 body caps.", "#8fd694"), "watch items answered"))
look.append(card(384, "pass 71 swing-start stage read", line(18, 62, "Stage 2/3 side shift +0.04, cap 0.38.", "#8fd694") + line(18, 88, "Stage 2/3 lift +0.03.", "#8fd694") + line(18, 114, "Stage 2/3 forward +0.04.", "#8fd694") + line(18, 140, "Stage 3 break centre 0.09, thick 0.12.", "#8fd694") + line(18, 166, "Stage 1 and normal hits unchanged.", "#ffd27a"), "later swings read wider"))
look.append(card(744, "still weird / content", line(18, 62, "One CC0 silhouette for all eight tiers.") + line(18, 88, "Obsidian/uranium flat Slate, no SurfaceAppearance.") + line(18, 114, "Thin 0.285 edge from CC0 mesh.") + line(18, 140, "Not fixed by effect scripts.") + line(18, 166, "Needs Master / guardian look."), "open content flags"))
look_txt = """# Pickaxe feel pass 71 look check

Source-based look review against the pass 71 code, `docs/PICKAXE-SHAPE.md`, the pass 70 watch items and the stage 2/3 swing-start slash shift. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Spark shower stays tidy and not orange.** `breakSparkReachMax = 0.35` caps the 0.30 reach boost, `breakSparkWhiteMax = 0.12` caps the 0.08 white core, `breakSparkHotMax = 0.12` caps the 0.10 hot lift, and `breakSparkLifeMax = 0.45` caps total spark life (0.426 s default) so sparks fade before the fastest next swing.
- **Arc caps keep the final hit snappy and clean.** `slashBreakStaggerCeil = 0.016` caps total stagger (0.012 + 0.004), `slashBreakCenterStage = 0.09` holds the stage 3 break centre fill under 0.09, and `slashBreakThickStage = 0.12` holds the stage 3 break thick boost under 0.12. `slashSpanFloorStage = 2` applies the 0.94 span floor only from stage 2, so stage 1 keeps its own width.
- **Visible win, stage 2/3 swing-start slash shift.** In `pickaxeHeadPoint`: `swingSlashSideStage = 0.04` starts stage 2/3 slashes further to the swing side; `swingSlashSideCap = 0.38` caps the total side offset (default becomes 0.32, stage 1 stays 0.28). `swingSlashLiftStage = 0.03` lifts stage 2/3 starts to 0.13, and `swingSlashForwardStage = 0.04` starts them 0.22 forward. Stage 1 and normal hits are identical to pass 70. No new part, tween, Trail, Aura or Attachment.
- **Pass 70 watch items are answered in code:** spark shower stays tidy, not orange, and clears before a fast swing; span floor does not widen stage 1; stagger ceil keeps the final arc snappy; stage 3 thick/centre caps keep the arc clean. Confirm in Play.

## Still weird or worth a look (not changed in pass 71)

1. **All eight tiers still share one CC0 silhouette.** Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`** and remove cloned `SurfaceAppearance`. Effect scripts only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content.
4. **New watch items.** Check in Play: stage 2/3 swing-start slashes sit clearly to the swing side, a little higher and forward without looking detached from the body; the 0.38 side cap keeps them in the swing lane; stage 3 break arc stays clean; spark caps keep the break shower warm and tidy, and sparks fade before the next fast swing.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
"""
(ROOT / "LOOK-CHECK.md").write_text(look_txt, encoding="utf-8")
look.append("  </g>\n</svg>\n")
(ROOT / "look-check.svg").write_text("".join(look), encoding="utf-8")

slugs = "\n".join(f"- {s}" for s, _, _ in rows)
proof = f"""# Pickaxe feel pass 71 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `slashSpanFloorStage = 2`: span floor applies only from stage 2 so stage 1 arcs keep their own width.
2. `slashBreakStaggerCeil = 0.016`: caps total stagger so the breaking arc stays snappy.
3. `breakSparkReachMax = 0.35`: caps break spark reach so the shower never looks messy.
4. `breakSparkWhiteMax = 0.12`: caps break spark white so the core never blows out.
5. `breakSparkHotMax = 0.12`: caps break spark heat so the shower never turns orange.
6. `breakSparkLifeMax = 0.45`: caps break spark life so sparks fade before a fast next swing.
7. `swingSlashSideStage = 0.04`: stage 2/3 swing-start slash shifts further to the swing side.
8. `swingSlashLiftStage = 0.03`: stage 2/3 swing-start slash sits a little higher.
9. `swingSlashForwardStage = 0.04`: stage 2/3 swing-start slash starts a little further forward.
10. `swingSlashSideCap = 0.38`: caps total swing-start side offset so the start stays in the swing lane.
11. `slashBreakCenterStage = 0.09`: stage 3 break centre fill held under 0.09.
12. `slashBreakThickStage = 0.12`: stage 3 break thick boost held under 0.12; pass 71 ready print added.

New print: `[Juice] feel pass 71 ready: spark reach, white, hot and life are capped, span floor starts at stage 2, stage 3 arc body caps tighter, and stage 2/3 swing-start slash shifts to the swing side`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

{slugs}

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass71.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass71_base.py` 3 tests OK first; focused movement 65 OK.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1761 OK (skipped 211).
- BETA and map copies byte-identical (`cmp`); `PickaxeJuice.luau` 38912 B, `PickaxeJuiceClient.luau` 165669 B, `PickaxeCarry.luau` unchanged 131702 B.
"""
(ROOT / "proof.md").write_text(proof, encoding="utf-8")
print("wrote", len(rows), "frames + notes, look-check, LOOK-CHECK, proof")
