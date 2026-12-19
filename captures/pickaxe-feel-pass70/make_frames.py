"""Generate pass 70 proof frame mockups and notes (TEST ONLY, source-based, not live Play screenshots)."""
from __future__ import annotations
from pathlib import Path
import math

ROOT = Path("captures/pickaxe-feel-pass70")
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


def arc(cx, cy, r=52, color="#ffe7c2", width=9, bow=9, lead=0, tail=0, lead_follow=0, tail_follow=0, thick=1.0, center=1.0, opacity=0.9, floor=None):
    out = ""
    n = 9
    span = 130 if floor is None else 130 * floor
    for i in range(n):
        t = i / (n - 1)
        a = math.radians(205 + span * t)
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
        band = 1 - abs(t - 0.5) * 2
        wid = max(1.5, (width / 2 * (1 + band * (center - 1))) * thick)
        out += f'      <ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{wid:.1f}" ry="4.5" fill="{color}" opacity="{opacity}"/>\n'
    return out


def spark(cx, cy, x, y, color="#ffe7c2", size=1.0, angle=0, opacity=0.95):
    ln = 14 * size
    return f'      <line x1="{cx + x:.1f}" y1="{cy - y:.1f}" x2="{cx + x * 1.6:.1f}" y2="{cy - y - ln:.1f}" stroke="{color}" stroke-width="{3 * size:.1f}" stroke-linecap="round" opacity="{opacity}"/>\n'


def spark_burst(cx, cy, reach=42, up=0.6, color="#ffe7c2", size=1.0, count=7, white=0.0, hot=True):
    out = ""
    for i in range(count):
        ang = math.radians(200 + i * (140 / max(1, count - 1)))
        x = math.cos(ang) * reach
        y = abs(math.sin(ang)) * reach * (0.55 + up * 0.45)
        col = "#fff8e8" if white > 0.5 and i % 2 == 0 else color
        out += spark(cx, cy, x, y, col, size * (0.8 + 0.1 * (i % 3)))
    return out


def frame(slug, title, sub, body, verdict="Looks right in the source mockup (see LOOK-CHECK.md); confirm in Play on TahaLaptop."):
    folder = FRAMES / slug
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "frame.svg").write_text(HEAD.format(title=title, sub=sub) + body + NOTE.format(note=title) + TAIL, encoding="utf-8")
    (folder / "note.md").write_text(
        f"# {title}\n\n**What to look for:** {sub}\n\n**Looks right or off:** {verdict}\n\n"
        "Source mockup drawn from the pass 70 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.\n",
        encoding="utf-8")
    rows.append((slug, title, sub))


frame("r01-break-lead-follow", "R01 breaking blow adds a little lead follow so the wider tip stays joined",
      "PickaxeJuice CONFIG slashBreakFollow 0.015; slash adds 0.015 to leadFollow when breaking and leadFollow > 0, before slashFollowMax cap 0.04.",
      card(24, "pass 69 - break lead 0.09, follow 0.03", panel() + arc(165, 128, lead=18, lead_follow=6) + line(30, 164, "tip reaches further than next segment follows", "#ef7b7b"), "small step at lead on break")
      + card(384, "pass 70 - break follow + 0.015", panel() + arc(165, 128, lead=18, lead_follow=8) + line(30, 164, "follow 0.03 + 0.015 = 0.045, capped 0.04", "#8fd694") + line(30, 186, "only applied when leadFollow > 0", "#ffd27a"), "forward arc stays joined on break")
      + card(744, "look check", line(18, 64, "Clamp 0..0.03, default 0.015.") + line(18, 86, "Runs only when breaking and follow > 0.") + line(18, 108, "Follow max 0.04 still caps result.") + line(18, 130, "Non-lead segments untouched.") + line(18, 152, "Normal hits identical to pass 69."), "tip stays joined")
)

frame("r02-break-tail-follow", "R02 breaking blow adds a little tail follow so the drawn tail stays joined",
      "PickaxeJuice CONFIG slashBreakTailFollow 0.01; slash adds 0.01 to tailFollow when breaking and tailFollow > 0, before slashTailFollowMax cap 0.03.",
      card(24, "pass 69 - break tail 0.06, follow 0.02", panel() + arc(165, 128, tail=14, tail_follow=5) + line(30, 164, "tail draws in further than next segment follows", "#ef7b7b"), "small step at tail on break")
      + card(384, "pass 70 - break follow + 0.01", panel() + arc(165, 128, tail=14, tail_follow=7) + line(30, 164, "follow 0.02 + 0.01 = 0.03, capped 0.03", "#8fd694") + line(30, 186, "only applied when tailFollow > 0", "#ffd27a"), "back arc tapers cleanly on break")
      + card(744, "look check", line(18, 64, "Clamp 0..0.03, default 0.01.") + line(18, 86, "Runs only when breaking and follow > 0.") + line(18, 108, "Follow max 0.03 still caps result.") + line(18, 130, "Tail draw and tail thin kept.") + line(18, 152, "Normal hits identical to pass 69."), "tail stays joined")
)

frame("r03-span-floor", "R03 swing span floor keeps stage 3 arcs from reading short",
      "PickaxeJuice CONFIG slashSpanFloor 0.94; slash keeps span at least rad(slashSpanDeg) * 0.94 after span modifiers and before tiltDeg.",
      card(24, "short span - stage 3 could look clipped", panel() + arc(165, 128, floor=0.78) + line(30, 164, "arc under 94% of base span", "#ef7b7b"), "short arc on fast stage 3")
      + card(384, "pass 70 - floor at 94%", panel() + arc(165, 128, floor=0.94) + line(30, 164, "span >= base span * 0.94", "#8fd694") + line(30, 186, "clamp 0.7..1.0, default 0.94", "#ffd27a"), "arc keeps full swing shape")
      + card(744, "look check", line(18, 64, "Floor uses base slashSpanDeg only.") + line(18, 86, "Runs after hitStreak and break span.") + line(18, 108, "Does not shrink long arcs.") + line(18, 130, "Tilt and jitter unaffected.") + line(18, 152, "Normal hits unchanged (span > floor)."), "arc never too short")
)

frame("r04-thick-cap", "R04 breaking thick boost is capped so stage 3 arcs never look bloated",
      "PickaxeJuice CONFIG slashBreakThickMax 0.14; slash caps breakThick with math.min after CONFIG.slashBreakThick (0.10) and before thin = thin * (1 + breakThick).",
      card(24, "old clamp - thick up to +30%", panel() + arc(165, 128, thick=1.3) + line(30, 164, "heavy config on stage 3 looks bloated", "#ef7b7b"), "smeared thick arc")
      + card(384, "pass 70 - thick boost capped at 0.14", panel() + arc(165, 128, thick=1.10) + line(30, 164, "breakThick 0.10, cap 0.14", "#8fd694") + line(30, 186, "fuller body, still clean", "#ffd27a"), "body fuller, not bloated")
      + card(744, "look check", line(18, 64, "Cap clamp 0..0.3, default 0.14.") + line(18, 86, "Default 0.10 sits under cap.") + line(18, 108, "Runs before thin multiply.") + line(18, 130, "Normal hit unchanged.") + line(18, 152, "Center cap 0.10 also applies."), "no bloat at stage 3")
)

frame("r05-center-cap", "R05 breaking centre fill is capped so the arc never smears wide",
      "PickaxeJuice CONFIG slashBreakCenterMax 0.10; slash caps breakCenter with math.min after CONFIG.slashBreakCenterWidth (0.08, clamp 0.2) and before the centre Size line.",
      card(24, "old clamp - centre fill up to 0.20", panel() + arc(165, 128, center=1.2) + line(30, 164, "middle can swell and smear", "#ef7b7b"), "bloated middle")
      + card(384, "pass 70 - centre fill capped at 0.10", panel() + arc(165, 128, center=1.08) + line(30, 164, "breakCenter 0.08, cap 0.10", "#8fd694") + line(30, 186, "mid arc reads fuller, edges clean", "#ffd27a"), "fuller centre, no smear")
      + card(744, "look check", line(18, 64, "Cap clamp 0..0.2, default 0.10.") + line(18, 86, "Default 0.08 sits under cap.") + line(18, 108, "0 outside breaking blow.") + line(18, 130, "Base centre line still runs first.") + line(18, 152, "Normal hit unchanged."), "centre clean at stage 3")
)

frame("r06-stagger-cap", "R06 breaking extra trail is capped so the final arc never feels slow",
      "PickaxeJuice CONFIG slashBreakStaggerMax 0.005; slash caps breakStagger with math.min after CONFIG.slashBreakStagger (0.004, clamp 0.02) and before stagger add.",
      card(24, "old clamp - extra trail up to 0.02 s", panel() + line(30, 84, "segments wait 0.012 + 0.02 s apart", "#9aa4b2") + line(30, 112, "final arc feels slow or laggy", "#ef7b7b"), "trail drags")
      + card(384, "pass 70 - extra trail capped at 0.005 s", panel() + line(30, 84, "segments wait 0.012 + 0.004 s apart", "#9aa4b2") + line(30, 112, "breakStagger 0.004, cap 0.005", "#8fd694") + line(30, 142, "sweeps out, still snappy", "#ffd27a"), "trail reads, not slow")
      + card(744, "look check", line(18, 64, "Cap clamp 0..0.02, default 0.005.") + line(18, 86, "Default 0.004 sits under cap.") + line(18, 108, "Runs before stagger add.") + line(18, 130, "Tail hold 0.020 unchanged.") + line(18, 152, "Normal hit unchanged."), "no lag on break")
)

frame("r07-spark-up", "R07 breaking blow lifts its sparks higher",
      "PickaxeJuice CONFIG breakSparkUp 0.12; sparks adds 0.12 to up when state.impactBreaking == true after hitStreakSparkUp, clamped 1.7.",
      card(24, "normal hit - spark up", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=36, up=0.45) + line(30, 198, "sparks arc out and drop", "#9aa4b2"), "normal spark arc")
      + card(384, "breaking blow - up + 0.12", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=40, up=0.85) + line(30, 198, "up + 0.12, clamp 0.5..1.7", "#8fd694") + line(30, 174, "sparks lift higher on final hit", "#ffd27a"), "shower lifts, reads break")
      + card(744, "look check", line(18, 64, "Only breaking blow, clamp 0..0.3.") + line(18, 86, "Runs after hitStreakSparkUp.") + line(18, 108, "Runs before direction and wave.") + line(18, 130, "Normal hit up unchanged.") + line(18, 152, "Same pooled sparks, no new part."), "sparks lift higher")
)

frame("r08-spark-reach", "R08 breaking blow sparks reach a little wider",
      "PickaxeJuice CONFIG breakSparkReach 0.30; sparks multiplies reach by 1.30 when breaking after hitStreakReach, clamped 0..6.",
      card(24, "normal hit - reach set", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=34, up=0.45) + line(30, 198, "sparks land in a modest burst", "#9aa4b2"), "normal spark spread")
      + card(384, "breaking blow - reach * 1.30", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=48, up=0.5) + line(30, 198, "reach * (1 + 0.30), clamp 0..6", "#8fd694") + line(30, 174, "wider shower fills the break beat", "#ffd27a"), "sparks spread wider, not scattered")
      + card(744, "look check", line(18, 64, "Only breaking blow, clamp 0..0.5.") + line(18, 86, "Runs after hitStreakReach.") + line(18, 108, "New reach clamp 0..6.") + line(18, 130, "Fall and lift of endPos kept.") + line(18, 152, "Normal hit reach unchanged."), "sparks reach wider")
)

frame("r09-spark-size", "R09 breaking blow sparks are a little bigger",
      "PickaxeJuice CONFIG breakSparkSize 0.12; sparks multiplies scale by 1.12 when breaking after hitStreakSize and before spark.Size.",
      card(24, "normal hit - base scale", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=38, up=0.5, size=0.85) + line(30, 198, "spark size 0.07 x scale", "#9aa4b2"), "normal spark size")
      + card(384, "breaking blow - scale * 1.12", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=38, up=0.5, size=1.05) + line(30, 198, "scale * (1 + 0.12), clamp 0..0.35", "#8fd694") + line(30, 174, "sparks read a touch bolder", "#ffd27a"), "sparks bolder, still small")
      + card(744, "look check", line(18, 64, "Only breaking blow, clamp 0..0.35.") + line(18, 86, "Runs after hitStreakSize.") + line(18, 108, "Runs before spark.Size line.") + line(18, 130, "Size jitter and streak kept.") + line(18, 152, "Normal hit size unchanged."), "sparks bigger, not chunky")
)

frame("r10-spark-hot", "R10 breaking blow sparks run a little warmer",
      "PickaxeJuice CONFIG breakSparkHot 0.10; sparks mixes spark colour 10% toward hotColour when breaking after the heat lerp.",
      card(24, "normal hit - heat mix", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=40, up=0.5, color="#ffe2b8") + line(30, 198, "warm tier glow + heat mix", "#9aa4b2"), "normal spark colour")
      + card(384, "breaking blow - hot + 0.10", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=40, up=0.5, color="#ffd08a") + line(30, 198, "spark * 1.10 toward hotColour", "#8fd694") + line(30, 174, "warmer burst, same palette", "#ffd27a"), "sparks warmer, not orange")
      + card(744, "look check", line(18, 64, "Only breaking blow, clamp 0..0.3.") + line(18, 86, "Runs after heat lerp.") + line(18, 108, "White core runs after it.") + line(18, 130, "Stage hot colour kept.") + line(18, 152, "No new colour source."), "warmth reads stronger")
)

frame("r11-spark-white", "R11 breaking blow sparks carry a small warm white core",
      "PickaxeJuice CONFIG breakSparkWhite 0.08; sparks mixes spark colour 8% toward 255,248,232 when breaking after breakSparkHot and before transparency 0.",
      card(24, "normal hit - no white core", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=40, up=0.5, color="#ffd08a", white=0.0) + line(30, 198, "all sparks share tier glow", "#9aa4b2"), "normal sparks")
      + card(384, "breaking blow - white + 0.08", panel() + '<rect x="150" y="140" width="44" height="22" rx="6" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=40, up=0.5, color="#ffd08a", white=0.8) + line(30, 198, "mix 8% toward warm white", "#8fd694") + line(30, 174, "reads on dark rock like the arc", "#ffd27a"), "spark core glints, not blew out")
      + card(744, "look check", line(18, 64, "Only breaking blow, clamp 0..0.25.") + line(18, 86, "Runs after breakSparkHot.") + line(18, 108, "Tween start colour only.") + line(18, 130, "Warm white 255,248,232 matches arc.") + line(18, 152, "Normal hit colour unchanged."), "white core reads clean")
)

frame("r12-spark-life", "R12 breaking blow sparks live a little longer and print ready",
      "PickaxeJuice CONFIG breakSparkLife 0.12; sparks multiplies seconds by 1.12 when breaking after the seconds check and before safeColour. Print: [Juice] feel pass 70 ready.",
      card(24, "normal hit - spark life 0.38 s", panel() + '<rect x="160" y="142" width="24" height="18" rx="5" fill="#3a3f49" stroke="#565d6a"/>' + line(30, 120, "spark fades as it lands", "#9aa4b2") + line(30, 198, "life 0.38 s", "#9aa4b2"), "normal spark life")
      + card(384, "breaking blow - life 0.426 s", panel() + '<rect x="160" y="142" width="24" height="18" rx="5" fill="#3a3f49" stroke="#565d6a"/>' + spark_burst(172, 152, reach=44, up=0.55, color="#ffd08a", white=0.8) + line(30, 198, "seconds * 1.12, clamp 0..0.3", "#8fd694") + line(30, 174, "+0.045 s tail, not slow", "#ffd27a") + line(30, 204, "[Juice] feel pass 70 ready print added", "#ffd27a"), "shower lingers just enough")
      + card(744, "look check", line(18, 64, "Only breaking blow, clamp 0..0.3.") + line(18, 86, "Runs after seconds validation.") + line(18, 108, "Tween and cleanup use seconds.") + line(18, 130, "Stagger 0.012 and reach kept.") + line(18, 152, "Normal hit life unchanged."), "no slow feel")
)

notes = ["# Pickaxe feel pass 70 proof frames", "", "Source-based SVG mockups drawn from the pass 70 code values. Not live Studio Play screenshots.", ""]
notes += [f"- `{s}`: {t}" for s, t, _ in rows]
(ROOT / "NOTES.md").write_text("\n".join(notes) + "\n", encoding="utf-8")

look = [HEAD.format(title="Pickaxe feel pass 70 look check (source mockups, not live Play)", sub="Pass 69 watch items and breaking blow spark shower checked against docs/PICKAXE-SHAPE.md")]
look.append(card(24, "pass 69 watch caps", line(18, 62, "Break follow joins: lead +0.015, tail +0.01.", "#8fd694") + line(18, 88, "Span floor 0.94 keeps arc not too short.", "#8fd694") + line(18, 114, "Thick cap 0.14, centre cap 0.10.", "#8fd694") + line(18, 140, "Stagger cap 0.005 keeps trail snappy.", "#8fd694") + line(18, 166, "Break lift and rim caps unchanged.", "#8fd694"), "watch items addressed"))
look.append(card(384, "pass 70 breaking spark shower", line(18, 62, "Spark up +0.12, reach x1.30.", "#8fd694") + line(18, 88, "Spark size x1.12, hot +0.10.", "#8fd694") + line(18, 114, "White core mix 0.08.", "#8fd694") + line(18, 140, "Life x1.12 (+0.045 s), all clamped.", "#8fd694") + line(18, 166, "Only state.impactBreaking == true.", "#ffd27a"), "final shower reads stronger"))
look.append(card(744, "still weird / content", line(18, 62, "One CC0 silhouette for all eight tiers.") + line(18, 88, "Obsidian/uranium flat Slate, no SurfaceAppearance.") + line(18, 114, "Thin 0.285 edge from CC0 mesh.") + line(18, 140, "Not fixed by effect scripts.") + line(18, 166, "Needs Master / guardian look."), "open content flags"))
look_txt = """# Pickaxe feel pass 70 look check

Source-based look review against the pass 70 code, `docs/PICKAXE-SHAPE.md`, the pass 69 watch items and the breaking blow spark shower. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Breaking joins follow the break arc.** `slashBreakFollow = 0.015` adds a little to `leadFollow` when breaking and `leadFollow > 0`; `slashBreakTailFollow = 0.01` adds a little to `tailFollow` when breaking and `tailFollow > 0`. The pass 69 caps 0.04 and 0.03 still cap the result, so the longer lead tip and drawn tail stay joined.
- **Stage 3 arc cannot read too short.** `slashSpanFloor = 0.94` keeps `span` at least `rad(slashSpanDeg) * 0.94` after all span modifiers, so a fast stage 3 swing never clips to a short arc.
- **Breaking arc body cannot bloat or drag.** `slashBreakThickMax = 0.14` caps the 0.10 thick boost, `slashBreakCenterMax = 0.10` caps the 0.08 centre fill, and `slashBreakStaggerMax = 0.005` caps the 0.004 extra trail. Defaults stay as pass 69 and sit under each cap. Warm lift and rim glow caps from pass 69 are unchanged.
- **Breaking blow spark shower.** Only when `state.impactBreaking == true`: `breakSparkUp = 0.12` lifts sparks higher (clamped 1.7); `breakSparkReach = 0.30` spreads reach 1.30x (clamped 6); `breakSparkSize = 0.12` makes sparks 1.12x bigger; `breakSparkHot = 0.10` warms colour 10% toward hot; `breakSparkWhite = 0.08` adds a small warm white core; `breakSparkLife = 0.12` makes sparks live 1.12x longer (0.38 s to 0.426 s). Same pooled sparks, no new part; normal hits identical to pass 69.
- **Pass 69 watch items are answered in code:** capped joins stay smooth and stage 3 arc not too short (span floor); breaking arc body not bloated or smeared (thick and centre caps); longer tip and thinner tail stay joined (break follow); extra trail not slow (stagger cap); break warm lift and rim glow stay clean (unchanged caps). Confirm in Play.

## Still weird or worth a look (not changed in pass 70)

1. **All eight tiers still share one CC0 silhouette.** Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`** and remove cloned `SurfaceAppearance`. Effect scripts only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content.
4. **New watch items.** Check in Play: the breaking spark shower reads stronger than a normal hit but not messy or orange; sparks still fade before the next fast swing; the span floor does not make low-stage arcs look too wide; the extra trail cap keeps the final arc snappy; break thick/centre caps keep the arc clean at stage 3.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
"""
(ROOT / "LOOK-CHECK.md").write_text(look_txt, encoding="utf-8")
look.append("  </g>\n</svg>\n")
(ROOT / "look-check.svg").write_text("".join(look), encoding="utf-8")

slugs = "\n".join(f"- {s}" for s, _, _ in rows)
proof = f"""# Pickaxe feel pass 70 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `slashBreakFollow = 0.015`: breaking blow adds lead follow so the wider tip stays joined.
2. `slashBreakTailFollow = 0.01`: breaking blow adds tail follow so the drawn tail stays joined.
3. `slashSpanFloor = 0.94`: swing span floor keeps stage 3 arcs from reading short.
4. `slashBreakThickMax = 0.14`: caps the breaking thick boost so stage 3 arcs never look bloated.
5. `slashBreakCenterMax = 0.10`: caps the breaking centre fill so the arc never smears wide.
6. `slashBreakStaggerMax = 0.005`: caps the breaking extra trail so it never feels slow.
7. `breakSparkUp = 0.12`: breaking blow sparks lift higher.
8. `breakSparkReach = 0.30`: breaking blow sparks reach wider.
9. `breakSparkSize = 0.12`: breaking blow sparks are bigger.
10. `breakSparkHot = 0.10`: breaking blow sparks run warmer.
11. `breakSparkWhite = 0.08`: breaking blow sparks carry a warm white core.
12. `breakSparkLife = 0.12`: breaking blow sparks live a little longer; pass 70 ready print added.

New print: `[Juice] feel pass 70 ready: break joins follow, span floor and break caps keep the arc clean, breaking blow sparks lift higher, reach wider, run bigger, warmer, whiter and last a little longer`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

{slugs}

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass70.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass70_base.py` 3 tests OK first; focused movement 65 OK.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1746 OK (skipped 211).
- BETA and map copies byte-identical (`cmp`); `PickaxeJuice.luau` 38416 B, `PickaxeJuiceClient.luau` 162263 B, `PickaxeCarry.luau` unchanged 131702 B.
"""
(ROOT / "proof.md").write_text(proof, encoding="utf-8")
print("wrote", len(rows), "frames + notes, look-check, LOOK-CHECK, proof")
