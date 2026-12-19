"""Generate pass 65 proof frame mockups and notes (TEST ONLY, source-based, not live Play screenshots)."""
from __future__ import annotations
from pathlib import Path

ROOT = Path("captures/pickaxe-feel-pass65")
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


def ball(cx, cy, r, color):
    return f'      <circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>\n'


def puff(cx, cy, r, color, opacity=0.85):
    return f'      <circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}" opacity="{opacity}"/>\n'


def shade(cx, y, w, h, color):
    return f'      <rect x="{cx - w / 2}" y="{y}" width="{w}" height="{h}" rx="3" fill="{color}"/>\n'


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


def line(x, y, text, color="#9aa4b2", size=12):
    return f'      <text x="{x}" y="{y}" fill="{color}" font-size="{size}">{text}</text>\n'


rows = []


def frame(slug, title, sub, body, note, look_for, verdict):
    folder = FRAMES / slug
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "frame.svg").write_text(HEAD.format(title=title, sub=sub) + body + NOTE.format(note=note) + TAIL, encoding="utf-8")
    md = f"""# {title}

**What to look for:** {look_for}

**Looks right or off:** {verdict}

Source mockup drawn from the pass 65 code values. It is not a live Studio Play frame; confirm in Play on TahaLaptop.
"""
    (folder / "note.md").write_text(md, encoding="utf-8")
    rows.append((slug, title, look_for, verdict))


# R01 dark tier guard helper
body = (
    card(24, "helper isDarkTier()", panel() + line(32, 80, "local function isDarkTier(): boolean", "#8fd694") + line(32, 104, '  local key = profileNow().key', "#dbe2ea") + line(32, 128, '  return key == "obsidian" or key == "uranium"', "#dbe2ea") + line(32, 154, "end", "#8fd694"), "placed after profileNow()")
    + card(384, "which tiers get the hint back", panel() + ball(80, 108, 24, "#6b4fa8") + line(56, 156, "obsidian", "#dbe2ea") + ball(170, 108, 24, "#d8d8d2") + line(142, 156, "uranium", "#dbe2ea") + ball(260, 108, 24, "#9aa4b2") + line(232, 156, "others", "#9aa4b2") + line(32, 188, "only the two flat Slate dark tiers true", "#ffd27a"), "gate shared by weak spot, shade and break dust")
    + card(744, "look check", line(18, 64, "Obsidian and uranium keys only.", "#dbe2ea") + line(18, 86, "No tier key rename.", "#dbe2ea") + line(18, 108, "Used after pass 64 calm.", "#dbe2ea") + line(18, 130, "Other tiers unchanged.", "#dbe2ea") + line(18, 152, "Visual only, no gameplay.", "#dbe2ea"), "one gate, three dark-tier hint restores")
)
frame("r01-dark-tier-guard", "R01 dark tier guard finds obsidian and uranium",
      "PickaxeJuiceClient: isDarkTier() returns true only for profile key obsidian or uranium, placed after profileNow().",
      body, "the hint restore runs only on obsidian and uranium, not on the other six tiers",
      "A single helper gates all dark-tier hint restores, placed after profileNow so the key is always current.",
      "Looks right in source. Check obsidian and uranium picks in Play; wood, gold, crystal and others stay at pass 64 values.")
rows[-1] = ("r01-dark-tier-guard", "R01 dark tier guard finds obsidian and uranium",
             "the hint restore runs only on obsidian and uranium, not on the other six tiers",
             "Looks right in source. Check obsidian and uranium picks in Play; wood, gold, crystal and others stay at pass 64 values.")

# R02 weak spot dark hint
body = (
    card(24, "after pass 64 - hint can read plain", panel() + ball(82, 108, 24, "#f4edff") + ball(160, 108, 24, "#f7f5ef") + ball(238, 108, 24, "#f1eefe") + line(30, 160, "obsidian/uranium weak spot near white", "#9aa4b2") + line(30, 184, "tier hint only ~13% after calm", "#ffd27a"), "no dark tier restore")
    + card(384, "after pass 65 - +6% tier glow", panel() + ball(82, 108, 24, "#e3d0ff") + ball(160, 108, 24, "#eeeaf0") + ball(238, 108, 24, "#e6dcff") + line(30, 160, "6% toward profileNow().glow", "#8fd694") + line(30, 184, "obsidian reads violet, uranium soft pearl", "#ffd27a"), "if isDarkTier(): spotColour:Lerp(glow, 0.06)")
    + card(744, "look check", line(18, 64, "Runs after tierCalm (0.06).", "#dbe2ea") + line(18, 86, "Still near white core.", "#dbe2ea") + line(18, 108, "Hint reads, not flat white/grey.", "#dbe2ea") + line(18, 130, "Clamp 0 to 0.2.", "#dbe2ea") + line(18, 152, "Other tiers keep pass 64 look.", "#dbe2ea"), "weak spot hint reads on dark tiers")
)
frame("r02-weak-spot-dark-hint", "R02 weak spot restores a 6% tier hint on dark tiers",
      "PickaxeJuice CONFIG weakSpotDarkHint 0.06; weakSpot adds a 6% glow mix after tierCalm only when isDarkTier() is true.",
      body, "weak spot on obsidian looks faintly violet and on uranium faintly pearly, not plain white or grey",
      "Adding 6% tier glow after the 6% warm off-white calm lifts the effective dark-tier hint back to a readable level without undoing the pass 64 calm on the other tiers.",
      "Looks right in the source mockup. Confirm obsidian and uranium weak spot in Play against dark rock.")

# R03 break shade dark hint
body = (
    card(24, "after pass 64 - shade hint faint", panel() + shade(105, 66, 54, 88, "#2c282c") + shade(172, 66, 54, 88, "#292c2b") + line(30, 180, "8% dark neutral calm trimmed the hint", "#9aa4b2"), "shade near neutral on dark tiers")
    + card(384, "after pass 65 - +5% tier glow", panel() + shade(105, 66, 54, 88, "#352a3d") + shade(172, 66, 54, 88, "#2e3334") + line(30, 180, "5% toward profileNow().glow after calm", "#8fd694"), "if isDarkTier(): shadeColour:Lerp(glow, 0.05)")
    + card(744, "look check", line(18, 64, "Runs after shadeCalm.", "#dbe2ea") + line(18, 86, "Runs before ore gold warm.", "#dbe2ea") + line(18, 108, "Still a dark shadow shape.", "#dbe2ea") + line(18, 130, "Tier hint reads on dark rock.", "#dbe2ea") + line(18, 152, "Collapse and sink unchanged.", "#dbe2ea"), "shade hint reads on obsidian/uranium")
)
frame("r03-break-shade-dark-hint", "R03 break shade restores a 5% tier hint on dark tiers",
      "PickaxeJuice CONFIG breakShadeDarkHint 0.05; breakShade adds a 5% glow mix after shadeCalm and before oreBreakShadeWarm only when isDarkTier() is true.",
      body, "break shadow shows a faint tier tint on obsidian and uranium but stays dark and shadow-like",
      "The 5% glow mix restores a readable tier hint after the 8% dark neutral calm. Ore breaks still add gold warm on top.",
      "Looks right in the source mockup. Confirm break shade on obsidian and uranium seams and ore nodes in Play.")

# R04 break dust dark hint
body = (
    card(24, "after pass 64 - dust hint faint", panel() + "".join(puff(70 + i * 52, 104, 14, "#bcb0b0") for i in range(4)) + line(30, 162, "4% base calm + seam calm trim hint", "#9aa4b2"), "dust near neutral")
    + card(384, "after pass 65 - +3% tier glow", panel() + "".join(puff(70 + i * 52, 104, 14, "#c4b1c9") for i in range(4)) + line(30, 162, "3% toward profileNow().glow last", "#8fd694"), "if isDarkTier(): dustColour:Lerp(glow, 0.03)")
    + card(744, "look check", line(18, 64, "Runs after ore/seam calm.", "#dbe2ea") + line(18, 86, "Break dust hint returns.", "#dbe2ea") + line(18, 108, "Still mostly rock dust.", "#dbe2ea") + line(18, 130, "Ore gold and seam neutral kept.", "#dbe2ea") + line(18, 152, "4 puffs, 0.42 s unchanged.", "#dbe2ea"), "break dust shows a small dark-tier hint")
)
frame("r04-break-dust-dark-hint", "R04 break dust restores a 3% tier hint on dark tiers",
      "PickaxeJuice CONFIG breakDustDarkHint 0.03; breakDust adds a 3% glow mix after the ore/seam calm branches only when isDarkTier() is true.",
      body, "break puffs on obsidian and uranium show a small tier hint and still read as rock dust",
      "A 3% glow mix last lifts the break dust tier hint on dark tiers only. Ore breaks keep gold warm and seams keep neutral base dust.",
      "Looks right in the source mockup. Check break dust on obsidian and uranium in Play, ore and seam.")

# R05 break shade beat
body = (
    card(24, "after pass 64 - cap 2% (0.004 s)", panel() + timeline(32, 90, 260, [(0.004, "#ffd27a", "hold 0.004"), (0.12, "#6b7a90", "height 0.12"), (0.08, "#4a5568", "width 0.08")]) + line(30, 172, "under 1 frame at 60 fps", "#ef7b7b") + line(30, 194, "may read as no hold", "#ef7b7b"), "hold only 0.004 s")
    + card(384, "after pass 65 - 0.02 s beat floor", panel() + timeline(32, 90, 260, [(0.02, "#ffd27a", "hold 0.02"), (0.12, "#6b7a90", "height 0.12"), (0.08, "#4a5568", "width 0.08")]) + line(30, 172, "math.max(holdDelay, min(0.02, seconds*0.25))", "#8fd694") + line(30, 194, "total 0.27 s with pad", "#ffd27a"), "shadeBeat 0.02 s, cap 0.05 s")
    + card(744, "look check", line(18, 64, "About 1.2 frames at 60 fps.", "#dbe2ea") + line(18, 86, "Reads as a short beat.", "#dbe2ea") + line(18, 108, "Total 0.27 s + pad.", "#dbe2ea") + line(18, 130, "Still under 0.703 s gap.", "#dbe2ea") + line(18, 152, "Collapse order unchanged.", "#dbe2ea"), "shade hold reads and clears before next swing")
)
frame("r05-break-shade-beat", "R05 break shade beat floor lifts hold to 0.02 s",
      "PickaxeJuice CONFIG breakShadeBeat 0.02; breakShade lifts holdDelay to at least min(0.02, seconds * 0.25) after the pass 64 cap, so the dark shade beat reads.",
      body, "shade holds about 0.02 s before collapsing, a short beat that still clears fast swings",
      "The beat floor adds about 0.02 s of hold after the 0.02 share cap, bringing total life with cleanup pad to 0.27 s. The shade still collapses height first.",
      "Looks right in the source mockup. Confirm in Play the shade hold reads as a beat and does not stick on fast hits.")

# R06 break dust beat
body = (
    card(24, "after pass 64 - hold 0.021 s", panel() + timeline(32, 90, 260, [(0.021, "#ffd27a", "hold 0.021"), (0.42, "#6b7a90", "fade 0.42")]) + line(30, 172, "total 0.491 s with pad", "#9aa4b2"), "dust hold short of a beat")
    + card(384, "after pass 65 - 0.03 s beat floor", panel() + timeline(32, 90, 260, [(0.03, "#ffd27a", "hold 0.03"), (0.42, "#6b7a90", "fade 0.42")]) + line(30, 172, "math.max(holdDelay, min(0.03, seconds*0.1))", "#8fd694") + line(30, 194, "total 0.50 s with pad", "#ffd27a"), "dustBeat 0.03 s, cap 0.042 s")
    + card(744, "look check", line(18, 64, "About 1.8 frames at 60 fps.", "#dbe2ea") + line(18, 86, "Puffs hold then drift.", "#dbe2ea") + line(18, 108, "Total 0.50 s + pad.", "#dbe2ea") + line(18, 130, "Still under 0.703 s gap.", "#dbe2ea") + line(18, 152, "4 puffs and drift unchanged.", "#dbe2ea"), "break dust beat reads and clears before next swing")
)
frame("r06-break-dust-beat", "R06 break dust beat floor lifts hold to 0.03 s",
      "PickaxeJuice CONFIG breakDustBeat 0.03; breakDust lifts holdDelay to at least min(0.03, seconds * 0.1) after the pass 64 cap, so the dust burst reads.",
      body, "break puffs hold about 0.03 s before drifting, a readable beat that still clears fast swings",
      "The beat floor adds about 0.03 s of hold, giving total life with cleanup pad of 0.50 s, still well inside the fastest 0.703 s swing gap.",
      "Looks right in the source mockup. Check in Play that break puffs show a short beat before drifting.")

# R07 weak spot gap margin
body = (
    card(24, "after pass 64 - total 0.67 s", panel() + timeline(32, 84, 260, [(0.55, "#6b7a90", "fade 0.55"), (0.07, "#ffd27a", "hold 0.07"), (0.05, "#4a5568", "pad")]) + line(30, 160, "0.033 s margin before 0.703 gap", "#ffd27a") + line(30, 184, "tight on fast uranium swings", "#ef7b7b"), "hold 0.07 s, margin 0.033 s")
    + card(384, "after pass 65 - margin 0.03 s", panel() + timeline(32, 84, 260, [(0.55, "#6b7a90", "fade 0.55"), (0.04, "#ffd27a", "hold 0.04"), (0.05, "#4a5568", "pad")]) + line(30, 160, "total 0.64 s, margin 0.063 s", "#8fd694") + line(30, 184, "clear gap before next contact", "#ffd27a"), "gapMargin 0.03 s subtracted")
    + card(744, "look check", line(18, 64, "holdDelay capped by 0.62 - seconds - 0.03.", "#dbe2ea") + line(18, 86, "Hold stays about 0.04 s.", "#dbe2ea") + line(18, 108, "Total 0.64 s with pad.", "#dbe2ea") + line(18, 130, "More room before 0.703 s.", "#dbe2ea") + line(18, 152, "Uranium fast swing stays clear.", "#dbe2ea"), "weak spot clears before fast uranium swing")
)
frame("r07-weak-spot-gap-margin", "R07 weak spot leaves a 0.03 s gap before the fastest swing",
      "PickaxeJuice CONFIG weakSpotGapMargin 0.03; weakSpot also caps holdDelay to max(0, weakSpotMaxLife - seconds - gapMargin), so total life with pad is 0.64 s.",
      body, "weak spot finishes and cleans up with about 0.063 s to spare before the fastest 0.703 s uranium swing gap",
      "Subtracting a 0.03 s margin from the 0.62 s life cap trims the hold from 0.07 s to 0.04 s and raises clearance before the next hit from 0.033 s to 0.063 s.",
      "Looks right in the source mockup. Check repeated fast uranium swings in Play to confirm the old spot is gone before the next hit lands.")

# R08 weak spot beat floor
body = (
    card(24, "without beat floor - caps can zero hold", panel() + timeline(32, 90, 260, [(0.55, "#6b7a90", "fade 0.55"), (0.05, "#4a5568", "pad")]) + line(30, 172, "tight life cap can remove hold", "#ef7b7b") + line(30, 194, "spot reads as instant fade", "#ef7b7b"), "no floor")
    + card(384, "after pass 65 - 0.03 s floor", panel() + timeline(32, 90, 260, [(0.55, "#6b7a90", "fade 0.55"), (0.04, "#ffd27a", "hold 0.04"), (0.05, "#4a5568", "pad")]) + line(30, 172, "math.max(holdDelay, min(0.03, cappedRoom))", "#8fd694") + line(30, 194, "never above the gap margin cap", "#ffd27a"), "spotBeat 0.03 s inside cap room")
    + card(744, "look check", line(18, 64, "Floor runs after gap margin.", "#dbe2ea") + line(18, 86, "Hold is 0.04 s with defaults.", "#dbe2ea") + line(18, 108, "Never pushes past safe cap.", "#dbe2ea") + line(18, 130, "Weak spot reads before fade.", "#dbe2ea") + line(18, 152, "Grow and colour unchanged.", "#dbe2ea"), "weak spot keeps a short readable hold")
)
frame("r08-weak-spot-beat", "R08 weak spot beat floor keeps a 0.03 s minimum hold",
      "PickaxeJuice CONFIG weakSpotBeatMin 0.03; weakSpot lifts holdDelay to at least min(0.03, max(0, spotMaxLife - seconds - gapMargin)), inside the safe gap cap.",
      body, "weak spot keeps about 0.04 s of full-bright hold with defaults, so it reads as a hold before fading and never breaks the fast swing gap",
      "The floor guarantees a short beat even when config life is tight, and the same cap room keeps it from pushing past the 0.03 s gap margin.",
      "Looks right in the source mockup. Confirm weak spot holds for a short beat on hit 2 in Play.")

# R09 impact star tier hint
body = (
    card(24, "after pass 64 - white core only", panel() + "".join(f'      <rect x="{96}" y="{64 + i * 18}" width="140" height="8" rx="2" fill="#fff4e2" transform="rotate({18 + i * 45} 166 108)"/>\n' for i in range(4)) + line(30, 166, "star near white, tier hint faint", "#9aa4b2"), "starCore 0.16 only")
    + card(384, "after pass 65 - +4% tier glow", panel() + "".join(f'      <rect x="{96}" y="{64 + i * 18}" width="140" height="8" rx="2" fill="#f0dcff" transform="rotate({18 + i * 45} 166 108)"/>\n' for i in range(4)) + line(30, 166, "bar.Color:Lerp(glow, 0.04)", "#8fd694") + line(30, 190, "matches weak spot and break cues", "#ffd27a"), "starTierTint 0.04 after starCore")
    + card(744, "look check", line(18, 64, "Runs after starCore white.", "#dbe2ea") + line(18, 86, "Tilt 12 degrees unchanged.", "#dbe2ea") + line(18, 108, "Ore gold warm still earlier.", "#dbe2ea") + line(18, 130, "Small hint, not a colour wash.", "#dbe2ea") + line(18, 152, "Clamp 0 to 0.2.", "#dbe2ea"), "star carries a small tier hint")
)
frame("r09-impact-star-tier", "R09 impact star carries a 4% tier hint",
      "PickaxeJuice CONFIG impactStarTierTint 0.04; impactStar mixes each bar toward profileNow().glow after the white core mix.",
      body, "star flash shows a small held-tier tint with the white core, so it sits with the weak spot and break cues on dark tiers",
      "A 4% glow mix after the star white core adds a subtle tier hint without losing the bright flash that reads on dark rock.",
      "Looks right in the source mockup. Check the star flash on obsidian and uranium picks in Play.")

# R10 impact ring tier hint
body = (
    card(24, "after pass 64 - white ring only", panel() + '      <circle cx="165" cy="108" r="42" fill="none" stroke="#fff2dc" stroke-width="7" opacity="0.9"/>\n' + line(30, 180, "ring near warm white", "#9aa4b2"), "ringWhite 0.10 only")
    + card(384, "after pass 65 - +4% tier glow", panel() + '      <circle cx="165" cy="108" r="42" fill="none" stroke="#eedcff" stroke-width="7" opacity="0.9"/>\n' + line(30, 180, "ringColour:Lerp(glow, 0.04)", "#8fd694"), "ringTierTint 0.04 after ringWhite")
    + card(744, "look check", line(18, 64, "Runs after ringWhite.", "#dbe2ea") + line(18, 86, "Delay and width unchanged.", "#dbe2ea") + line(18, 108, "Ore gold warm still earlier.", "#dbe2ea") + line(18, 130, "Ring still reads as shockwave.", "#dbe2ea") + line(18, 152, "Clamp 0 to 0.2.", "#dbe2ea"), "ring carries a small tier hint")
)
frame("r10-impact-ring-tier", "R10 impact ring carries a 4% tier hint",
      "PickaxeJuice CONFIG impactRingTierTint 0.04; impactRing mixes ringColour toward profileNow().glow after the white mix.",
      body, "shockwave ring shows a small held-tier tint with its white mix, matching the other hit cues on obsidian and uranium",
      "A 4% glow mix after ringWhite adds a small tier hint while the ring still reads as a clean shockwave on dark rock.",
      "Looks right in the source mockup. Check the shockwave ring on obsidian and uranium hits in Play.")

# R11 impact crack tier hint
body = (
    card(24, "after pass 64 - white/gold crack", panel() + '      <path d="M70 104 L120 98 L140 116 L190 100 L220 124 L262 110" stroke="#fff4e2" stroke-width="6" fill="none" stroke-linecap="round"/>\n' + line(30, 172, "crack light with no tier hint", "#9aa4b2"), "crackWhite only before ore warm")
    + card(384, "after pass 65 - +3% tier glow", panel() + '      <path d="M70 104 L120 98 L140 116 L190 100 L220 124 L262 110" stroke="#eedcff" stroke-width="6" fill="none" stroke-linecap="round"/>\n' + line(30, 172, "crackColour:Lerp(glow, 0.03)", "#8fd694") + line(30, 194, "after ore gold warm so ore still warm", "#ffd27a"), "crackTierTint 0.03 after ore branch")
    + card(744, "look check", line(18, 64, "Runs after oreWarm branch.", "#dbe2ea") + line(18, 86, "Ore gold stays dominant.", "#dbe2ea") + line(18, 108, "Crack still bright on rock.", "#dbe2ea") + line(18, 130, "Branch scale unchanged.", "#dbe2ea") + line(18, 152, "Clamp 0 to 0.2.", "#dbe2ea"), "crack carries a small tier hint")
)
frame("r11-impact-crack-tier", "R11 impact crack carries a 3% tier hint after ore warm",
      "PickaxeJuice CONFIG impactCrackTierTint 0.03; impactCrack mixes crackColour toward profileNow().glow after the ore warm branch and before break scale.",
      body, "crack lines show a faint held-tier tint with the white lift, and ore cracks still read warm gold first",
      "A 3% glow mix after the ore warm branch gives cracks a small tier hint without taking away the ore gold cue.",
      "Looks right in the source mockup. Check crack colour on seam and ore hits with obsidian and uranium picks in Play.")

# R12 impact dust tier hint
body = (
    card(24, "after pass 64 - plain dust only", panel() + "".join(puff(70 + i * 52, 104, 13, "#b5a793") for i in range(4)) + line(30, 176, "rock dust, small tier cue", "#9aa4b2"), "dustCalm only")
    + card(384, "after pass 65 - +3% tier glow", panel() + "".join(puff(70 + i * 52, 104, 13, "#bca7ae") for i in range(4)) + line(30, 176, "safeColour:Lerp(glow, 0.03)", "#8fd694") + line(30, 198, "ties dust to weak spot and break cues", "#ffd27a"), "dustTierTint 0.03 after dustCalm")
    + card(744, "look check", line(18, 64, "Runs after dustCalm.", "#dbe2ea") + line(18, 86, "Runs after ore warm and white.", "#dbe2ea") + line(18, 108, "Dust stays mostly rock-coloured.", "#dbe2ea") + line(18, 130, "Ore warm cue kept.", "#dbe2ea") + line(18, 152, "4 puffs and lift unchanged.", "#dbe2ea"), "plain impact dust carries a small tier hint")
)
frame("r12-impact-dust-tier", "R12 plain impact dust carries a 3% tier hint",
      "PickaxeJuice CONFIG impactDustTierTint 0.03; impactDust mixes safeColour toward profileNow().glow after dustCalm and before the puff loop.",
      body, "plain impact puffs show a small held-tier tint and still read as rock dust, matching the star, ring and crack on dark tiers",
      "A 3% glow mix after the pass 64 base dust calm gives plain impact dust the same small tier hint as the other hit cues.",
      "Looks right in the source mockup. Check plain impact dust on obsidian and uranium picks in Play, and confirm ore dust stays gold-warm.")

notes = "# Pickaxe feel pass 65 proof frames\n\nSource-based SVG mockups drawn from the pass 65 code values. Not live Studio Play screenshots.\n\n"
for slug, title, look_for, verdict in rows:
    notes += f"- `{slug}`: {look_for} - {verdict}\n"
(ROOT / "NOTES.md").write_text(notes, encoding="utf-8")

look_body = (
    card(24, "dark tier hints read on obsidian/uranium", panel() + ball(74, 100, 20, "#e3d0ff") + ball(136, 100, 20, "#eeeaf0") + shade(208, 68, 44, 68, "#352a3d") + "".join(puff(232 + i * 20, 160, 8, "#c4b1c9") for i in range(3)) + line(30, 198, "weak spot +6%, shade +5%, dust +3% on dark tiers only", "#8fd694"), "hints read, not flat white or grey")
    + card(384, "hold beats read and weak spot clears", panel() + timeline(32, 66, 260, [(0.02, "#ffd27a", "shade beat 0.02 s"), (0.12, "#6b7a90", "height 0.12"), (0.08, "#4a5568", "width 0.08")]) + timeline(32, 116, 260, [(0.03, "#ffd27a", "dust beat 0.03 s"), (0.42, "#6b7a90", "fade 0.42")]) + timeline(32, 164, 260, [(0.55, "#6b7a90", "fade 0.55"), (0.04, "#ffd27a", "hold 0.04"), (0.05, "#4a5568", "pad")]) + line(30, 214, "total 0.64 s, margin 0.063 s before 0.703 gap", "#8fd694"), "beats read and clear before fast uranium swing")
    + card(744, "hit cues carry a small tier hint together", panel() + "".join(f'      <rect x="{100}" y="{70 + i * 16}" width="110" height="6" rx="2" fill="#eedcff" transform="rotate({15 + i * 45} 155 100)"/>\n' for i in range(4)) + '      <circle cx="245" cy="96" r="30" fill="none" stroke="#eedcff" stroke-width="5"/>\n' + '      <path d="M60 152 L100 146 L130 162 L190 148 L230 164" stroke="#eedcff" stroke-width="5" fill="none" stroke-linecap="round"/>\n' + "".join(puff(80 + i * 36, 184, 9, "#bca7ae") for i in range(4)) + line(30, 214, "star 4%, ring 4%, crack 3%, dust 3%", "#8fd694"), "hit cues match the held tier")
)
(ROOT / "look-check.svg").write_text(
    HEAD.format(title="Pickaxe feel pass 65 look check", sub="Compare the pass 65 code look against the pass 64 watch items and expected pickaxe feel. Source mockup, not live Play.")
    + look_body
    + NOTE.format(note="dark tier hints read, short holds still read as beats, weak spot clears before a fast uranium swing, hit cues carry a small tier hint")
    + TAIL, encoding="utf-8")

look_md = """# Pickaxe feel pass 65 look check

Source-based look review against the pass 65 code, `docs/PICKAXE-SHAPE.md`, the tier look table and the pass 64 watch items. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Dark tier hints read on obsidian and uranium.** Pass 64 calmed the ~14% tier mixes and could leave obsidian or uranium cues close to plain white or grey. Pass 65 adds a dark-tier gate `isDarkTier()` that is true only for profile keys `obsidian` and `uranium`, and adds back a small tier glow mix after the calm: weak spot 6% (`weakSpotDarkHint`), break shade 5% (`breakShadeDarkHint`), break dust 3% (`breakDustDarkHint`). The other six tiers keep the pass 64 look.
- **Short holds read as beats and still clear fast swings.** Pass 64 capped break shade hold to 0.004 s and break dust hold to 0.021 s. Pass 65 adds short beat floors after the caps: break shade at least 0.02 s (`breakShadeBeat`, total with 0.05 pad 0.27 s) and break dust at least 0.03 s (`breakDustBeat`, total 0.50 s). Both stay well under the fastest 0.703 s swing gap.
- **Weak spot clears before a fast uranium swing lands.** `weakSpotGapMargin = 0.03` trims the capped life by 0.03 s, giving hold 0.04 s, total 0.64 s with pad and 0.063 s clearance before the fastest 0.703 s gap. `weakSpotBeatMin = 0.03` keeps a minimum hold inside that same cap room so the spot never loses its beat.
- **Hit cues carry a small tier hint together.** Star 4% (`impactStarTierTint`), ring 4% (`impactRingTierTint`), crack 3% (`impactCrackTierTint`, after ore warm) and plain impact dust 3% (`impactDustTierTint`, after dust calm) pick up a small held-tier glow mix. Ore gold and seam neutral cues still apply first.

## Still weird or worth a look (not changed in pass 65)

1. **All eight tiers still share one CC0 silhouette.** `steel`, `titanium`, `obsidian` and `void` are still Option A copies of `starter`. Per-tier blades need Option C re-exports. Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`.** That removes the cloned `SurfaceAppearance` and leaves flat `Slate` + trim. Pass 65 tunes effect tints only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content, untouched.
4. **New watch items.** Check in Play that the dark-tier hint restore on weak spot, break shade and break dust reads as a hint and not as a return of the pass 64 purple/grey cast; check the 0.02 s shade beat, 0.03 s dust beat and 0.04 s weak spot hold read as beats and do not feel frozen; check a fast uranium swing always clears the prior weak spot; check star, ring, crack and impact dust tier tints stay subtle and ore gold stays dominant.
5. **Weak spot, break cues and ore flavours are visual only.** No damage, seam health, drops or protected `Pickaxe.luau` behaviour changed.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
"""
(ROOT / "LOOK-CHECK.md").write_text(look_md, encoding="utf-8")

proof = """# Pickaxe feel pass 65 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `isDarkTier()` helper in PickaxeJuiceClient: true only for obsidian and uranium profile keys; placed after `profileNow()`.
2. `weakSpotDarkHint = 0.06`: dark tiers add 6% tier glow after the pass 64 weak spot tier calm.
3. `breakShadeDarkHint = 0.05`: dark tiers add 5% tier glow after the pass 64 shade tier calm and before ore gold warm.
4. `breakDustDarkHint = 0.03`: dark tiers add 3% tier glow after ore/seam dust calm.
5. `breakShadeBeat = 0.02`: floor lifts capped shade hold to 0.02 s (cap room 25% of seconds); total with pad 0.27 s.
6. `breakDustBeat = 0.03`: floor lifts capped dust hold to 0.03 s (cap room 10% of seconds); total with pad 0.50 s.
7. `weakSpotGapMargin = 0.03`: extra cap room before fastest 0.703 s swing; hold 0.04 s, total with pad 0.64 s, clearance 0.063 s.
8. `weakSpotBeatMin = 0.03`: minimum weak spot hold inside the gap-margin cap room.
9. `impactStarTierTint = 0.04`: star bars mix 4% toward tier glow after white core.
10. `impactRingTierTint = 0.04`: ring mixes 4% toward tier glow after white mix.
11. `impactCrackTierTint = 0.03`: crack mixes 3% toward tier glow after ore warm branch.
12. `impactDustTierTint = 0.03`: plain impact dust mixes 3% toward tier glow after base dust calm; pass 65 ready print added.

New print: `[Juice] feel pass 65 ready: dark tier hint restored on obsidian and uranium, short hold beats read, weak spot clears before fast swing, star ring crack and impact dust carry tier hint`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-dark-tier-guard
- r02-weak-spot-dark-hint
- r03-break-shade-dark-hint
- r04-break-dust-dark-hint
- r05-break-shade-beat
- r06-break-dust-beat
- r07-weak-spot-gap-margin
- r08-weak-spot-beat
- r09-impact-star-tier
- r10-impact-ring-tier
- r11-impact-crack-tier
- r12-impact-dust-tier

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass65.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass65_base.py` 3 tests OK first.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1651 OK (skipped 211).
- Movement: `test_move_pose`, `test_move_stride`, `test_move_pose_runner`, `test_locomotion_owner` with pass 65 base 65 tests OK.
- BETA and map copies byte-identical (`cmp`).
"""
(ROOT / "proof.md").write_text(proof, encoding="utf-8")
print("wrote", len(rows), "frames + notes, look-check, LOOK-CHECK, proof")
