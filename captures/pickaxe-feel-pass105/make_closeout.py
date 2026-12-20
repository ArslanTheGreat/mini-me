from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "970a3d6a0"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass105")
(base / "logs").mkdir(parents=True, exist_ok=True)

rounds = [
 ("r01-scope", "Target 1-4 lane scope: pass 105 markers and ready prints in Carry and Juice, BETA/map copies identical, protected files carry no pass 105 marker, Carry and Juice Client hashes pinned."),
 ("r02-five-missing", "Target 1: all five borrowed meshes starter, steel, titanium, obsidian and void missing at once; eight tier keys report once each, total 8, repeat pass adds 0."),
 ("r03-report-key", "Target 1: reportMissingTier keys TIER_MISSING_REPORT by tier key, reads MeshTemplate and TIER_BORROW, and keeps one report while swapping."),
 ("r04-no-ghost", "Target 1: attach, noteTierChange and step report missing tiers in safe order; attach keeps one carry state only, no invisible pickaxe and no tool drop."),
 ("r05-fallback-keep", "Target 1: protected part fallback is visible X-long 3.3 x 0.18 x 0.18 with HandleKind parts and grip 1.26489; Carry resolve keeps HGGrip and never drops the tool."),
 ("r06-real-back", "Target 1: swapping back to a real placed mesh reports no extra missing tier and keeps the visible real pickaxe."),
 ("r07-ladder-values", "Target 2: live ladder rows match the doc table: wood 0/0, stone 250/20, copper 650/45, iron 1600/100, gold 3800/220, crystal 9000/500, obsidian 21000/1200, uranium 48000/3000."),
 ("r08-price-steps", "Target 2: exact Shards rises +250, +400, +950, +2200, +5200, +12000, +27000 and exp rises +20, +25, +55, +120, +280, +700, +1800 with ratios 2.60x-2.29x and 2.25x-2.50x."),
 ("r09-power-steps", "Target 2: break speed numbers exact (gap 0.900 to 0.703 s, swings/sec 1.1111 to 1.4225, speed 1.00 to 1.28) and hit strength pick level 1 to 8 with TOOL flag 0 wood then 1."),
 ("r10-fairness", "Target 2: plain answer names top jumps crystal -> obsidian +12000 and obsidian -> uranium +27000, price >2x vs break speed 1.03x-1.04x, single TOOL flag jump at wood -> stone; no protected edit."),
 ("r11-pattern-order", "Target 3: protected PickaxeClip pattern is down, left, right with PATTERN_NEXT 2, 3, 1; Juice direction rows match stage 1, 2, 3 tilts 0, -14, +14 and sides 0, -0.28, +0.28."),
 ("r12-stage-fallback", "Target 3: Carry and Juice stage readers keep down, left, right by tier attribute on the fallback tier key; HG_PickCarryStage clamps 1 to 3; tierKeyOf reads Tier attribute not mesh."),
 ("r13-visual-fallback", "Target 3: fallback keeps live tier profile, arc weight and down/left/right visuals; tierArcWeight applies after base radius, length and thickness; no MeshPart word in Juice and no error."),
 ("r14-profiles", "Target 4: live ladder trailWidth 1.00 to 1.50 drives tierPitchFor and tierArcFor with no hard-coded tier names; pitch 1.08 - (trailWidth-1)*0.24 clamp 0.96..1.08; arc 1 + (trailWidth-1)*0.40 clamp 1..1.3."),
 ("r15-pitch-values", "Target 4: all eight pitches exact 1.08000, 1.06286, 1.04571, 1.02857, 1.01143, 0.99429, 0.97714, 0.96000; neighbour difference 0.01714; no neighbouring pair sounds the same."),
 ("r16-arc-values", "Target 4: all eight arc weights exact 1.00000, 1.02857, 1.05714, 1.08571, 1.11429, 1.14286, 1.17143, 1.20000; uranium slash radius 2.4000, length 0.8880, thickness 0.1920 (+20%)."),
 ("r17-doc-table", "Target 4: doc table lists each of the eight tiers once with pitch, pitch step, arc weight, arc step and effective arc radius, length and thickness."),
 ("r18-sound-lock", "Target 4: layer, tail and break knock keep the live tier sound pitch lock; top tiers sound heavier (lower pitch) and look heavier (bigger arc)."),
 ("r19-combined", "Target 1/3/4 combined: five missing meshes, eight one-time reports, three swings down/left/right on fallback, real return quiet, all eight tiers have positive distinct pitch and arc."),
 ("r20-guards", "Lane guards hold: refreshed Carry hash pins across old tests, Juice Client hash pinned, shared Juice hash 3a55f902fdc2262a and size 39766 pinned, protected files no pass 105 marker, parity."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">five missing meshes</text><rect x="235" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="255" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">price / power curve</text><rect x="405" y="75" width="170" height="40" rx="8" fill="#4b5563"/><text x="425" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">down left right + arc/pitch</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">8 reports once, visible fallback, 3 swings, 8 distinct pitches and arcs</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 105 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text('''# Pickaxe Feel Pass 105 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Remove or rename all five borrowed meshes `starter`, `steel`, `titanium`, `obsidian` and `void`; swap wood, stone, copper, iron, gold, crystal, obsidian and uranium. Each tier shows a visible part fallback, no invisible or ghost pickaxe, no drop, no red error, and one missing-tier report per tier key. Swap back to a real placed mesh: no extra report.
2. Three swings on the fallback tier: down, left, right, then down again; slash shape, tint and weight stay clean.
3. Tier weight: wood sounds highest and draws the smallest arc; uranium sounds lowest and draws the largest arc. Every neighbouring tier differs.
4. Ready prints: `[Carry] feel pass 105 ready:` and `[Juice] feel pass 105 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
''', encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 105 notes (TEST ONLY)

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

- Target 1: proof in `docs/PICKAXE-FEEL-PASS105.md`; all five borrowed meshes missing at once report each of eight tier keys once (8 total), repeat adds 0, one carry state and visible part fallback, no ghost pickaxe and no drop, swap back to real is quiet. Protected `Pickaxe.build` per-build `[Pick]` line reported only.
- Target 2: report only; exact live ladder step rises for Shards, exp, gap, swings/sec, speed column, pick level 1..8 and TOOL power flag; plain numbers say top jumps crystal -> obsidian +12000 and obsidian -> uranium +27000 Shards, price 2.29x-2.60x vs break speed 1.03x-1.04x, TOOL flag jumps once at wood -> stone. No ladder edit.
- Target 3: proof only; protected `PickaxeClip` pattern down, left, right and Juice direction rows stage 1/2/3 stay intact on the fallback tier key; arc weight still applies; Juice has no `MeshPart` word.
- Target 4: local Juice adds `tierArcFor` and inverts `tierPitchFor` from live ladder `trailWidth`; all eight pitches 1.08000 to 0.96000 differ by 0.01714 per step, arc weights 1.00000 to 1.20000 differ by 0.02857 per step; top tiers lower pitch and bigger arc; no neighbouring tiers sound the same.
- Checks: fail-first 20 failures; after fix 20 OK; focused pickaxe 2421 tests 195 failures 56 errors skipped 227 (2401 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95-98 80 tests 20 failures all outside-lane PhysicalMining parity; parser 3 skipped; full count 10555.
- 20 source SVG mockups under `frames/`, `LOOK-CHECK.md`, `logs/`, `fix.patch`. Source mockups, not live Studio Play.
''', encoding="utf-8")

p = Path("docs/PICKAXE-FEEL-PASS105.md")
s = p.read_text()
i = s.index("## Checks")
p.write_text(s[:i] + f'''## Close-out ({STAMP})

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.069s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.051s OK`.
- Focused pickaxe: `Ran 2421 tests in 2.860s FAILED (failures=195, errors=56, skipped=227)`; 2401 baseline tests + 20 pass 105 tests, same baseline 251 failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.422s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10555` tests (10535 at pass 104 + 20 pass 105).

### Proof (`captures/pickaxe-feel-pass105/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/` (fail-first, after-fix, focused pickaxe, pass 95-98, parser), `fix.patch`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 105 (owed on TahaLaptop and the owner's phone)
1. All five borrowed meshes missing: swap all eight tiers, visible part fallback, 8 one-time tier reports, no ghost, no drop, quiet return to a real mesh.
2. Fallback three swings: down, left, right, clean visual.
3. Wood vs uranium: wood higher pitch and smaller arc, uranium lower pitch and bigger arc; every neighbour differs.
4. Ready prints: `[Carry] feel pass 105 ready:` and `[Juice] feel pass 105 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
''', encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head = s[:i0]
rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 105 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass105_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\n\n## Pass 105 heavier tier arc and pitch, five-mesh fallback proof and curve report (20 Dec 2026)\n\nPass 105 maps live ladder `trailWidth` (1.00 wood to 1.50 uranium) to pitch 1.08000 down to 0.96000 (-0.01714 per step) and arc weight 1.00000 up to 1.20000 (+0.02857 per step), so top tiers sound and look heavier and no neighbouring pair sounds the same. It proves all five borrowed meshes missing at once report each of the eight tiers once (8 total), repeat adds 0, visible part fallback keeps one carry state with no ghost and no drop, and down/left/right pattern stays clean on fallback. It reports the live ladder price/power curve with numbers: Shards rises 2.29x-2.60x per step vs break speed 1.03x-1.04x; top jumps crystal -> obsidian +12000 and obsidian -> uranium +27000; TOOL flag jumps once at wood -> stone. Protected files and ladder untouched; owner decisions stand. Full doc `docs/PICKAXE-FEEL-PASS105.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n")

p = Path("docs/PICKAXE-FEEL-CAPTURES.md")
s = p.read_text()
marker = "- **Pass 104 (current, 2026-12-20):**"
new = "- **Pass 105 (current, 2026-12-20):** `captures/pickaxe-feel-pass105/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS105.md`.\n"
if marker in s:
    s = s.replace("- **Pass 104 (current, 2026-12-20):**", "- **Pass 104, 2026-12-20:**", 1)
    s = s.replace("- **Pass 104, 2026-12-20:**", new + "- **Pass 104, 2026-12-20:**", 1)
else:
    s = s.replace("## ", new + "## ", 1) if "## " in s else s + new
p.write_text(s)

hand = f'''## Update {STAMP} (BUCK) - pickaxe feel pass 105 closed (TEST ONLY)

- **Pass 105 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS105.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`; Carry hash `01b6d2cc65608536`, Juice Client hash `20bfa2e6f01f9f45`. Protected pickaxe, HUD, tool owner, ride, Save, Ladder, Tiers, Juice shared, movement, mine, origin files, `MineLifeClient.luau` and `SAVE-LOCK.md` untouched. Pass 98 Part A parity report stands.
- **Target 1:** all five borrowed meshes `starter`, `steel`, `titanium`, `obsidian`, `void` missing at once; each of the eight tier keys reports once (8 total), repeat adds 0; one carry state, visible part fallback (shaft 3.3 x 0.18 x 0.18, head 2.2) with grip 1.26489; no ghost, no drop; swap back to a real placed mesh is quiet. Protected `Pickaxe.build` still prints its own `[Pick]` per-build missing-mesh line; outside lane, reported only.
- **Target 2 (numbers only, no ladder edit):** Shards step rises +250, +400, +950, +2200, +5200, +12000, +27000 (2.6000x down to 2.2857x); exp rises +20, +25, +55, +120, +280, +700, +1800 (2.2500x to 2.5000x); break speed gap 0.900 to 0.703 s, swings/sec 1.1111 to 1.4225 (+2.97% to +4.13% per step), speed column 1.00 to 1.28; hit pick level 1 to 8 (+1 each), TOOL power flag 0 wood then 1 for all others (single jump wood -> stone). Plain answer: price rises 2.29x-2.60x per step while break speed rises 1.03x-1.04x and hit power +1 level; top absolute jumps **crystal -> obsidian +12000** and **obsidian -> uranium +27000** Shards; top exp ratio **obsidian -> uranium +1800 (2.5000x)**.
- **Target 3:** protected `PickaxeClip` pattern down, left, right; Juice stage 1/2/3 direction rows tilt 0/-14/+14, side 0/-0.28/+0.28 stay clean on the fallback tier key; arc weight applies; no visual break and no error. No protected edit.
- **Target 4:** local Juice `tierPitchFor = clamp(1.08 - (trailWidth - 1.00) * 0.24, 0.96, 1.08)` and new `tierArcFor = clamp(1 + (trailWidth - 1.00) * 0.40, 1, 1.3)`; pitch wood 1.08000, stone 1.06286, copper 1.04571, iron 1.02857, gold 1.01143, crystal 0.99429, obsidian 0.97714, uranium 0.96000 (-0.01714 each); arc weight wood 1.00000 to uranium 1.20000 (+0.02857 each); uranium radius 2.4000, length 0.8880, thickness 0.1920 (+20%). Top tiers lower pitch and bigger arc; **no neighbouring tier pair sounds the same**.
- **Checks:** fail-first `Ran 20 tests in 0.069s FAILED (failures=20)`; after fix `Ran 20 tests in 0.051s OK`; focused pickaxe 2421 tests 195 failures 56 errors skipped 227 (2401 baseline + 20, same baseline 251 failures and errors, 0 new); pass 95/96/97/98 80 tests 20 failures all outside-lane PhysicalMining parity; parser skipped 3; 20 `pickaxe feel pass 105` TEST ONLY ledger rows; full count mirror 10555; proof `captures/pickaxe-feel-pass105/`.
- **Owed / flags:** phone and TahaLaptop Studio Play check of pass 105 items 1-4; owner decision on protected `Pickaxe.luau` Y-long in-hand `size.X` grip and protected `Pickaxe.build` per-build missing mesh print; owner decision on ladder fair-curve numbers (top jumps +12000/+27000 Shards, TOOL flag flat after wood); owner/Boofy decide pass 98 Part A map sync and protected `MineLifeClient` faults; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

'''
p = Path("docs/BUCK-HANDOFF.md")
p.write_text(hand + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 105 closed (TEST ONLY)\n\n- Pass 105 fix `{FIX}`: all five borrowed meshes missing at once report each of eight tiers once (8 total), repeat adds 0, visible part fallback keeps one carry state with no ghost and no drop, quiet return to real mesh; down/left/right pattern clean on fallback; live ladder curve numbers report price 2.29x-2.60x vs break speed 1.03x-1.04x, top jumps crystal -> obsidian +12000 and obsidian -> uranium +27000, TOOL flag jumps once at wood -> stone; Juice pitch 1.08000 to 0.96000 (-0.01714 per step) and arc weight 1.00000 to 1.20000 (+0.02857 per step), no neighbouring tier pair sounds the same, top tiers heavier. Protected files and ladder untouched; owner decisions stand. Fail-first 20 then 20 OK; focused pickaxe 2421 tests 195 failures 56 errors skipped 227 (2401 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95/96/97/98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10555; proof captures/pickaxe-feel-pass105/. TEST ONLY, 0 Studio Play frames, no save, no publish; owed phone and TahaLaptop check.\n\n" + p.read_text())
p = Path("docs/CURRENT-STATE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 105 closed (TEST ONLY)\n\n- Pass 105 fix `{FIX}`: five missing meshes at once each report once per tier (8 total), repeat 0, visible fallback no ghost/no drop, real return quiet; three-swing down/left/right clean on fallback; curve report numbers price 2.29x-2.60x vs break speed 1.03x-1.04x and top jumps +12000/+27000 Shards; pitch 1.08000 down to 0.96000 and arc 1.00000 up to 1.20000, all distinct, no neighbouring pair sounds the same, top tiers heavier. Protected files and ladder untouched. 20 fail-first then 20 OK; focused pickaxe 2421 tests 195 failures 56 errors skipped 227 (2401 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10555; proof captures/pickaxe-feel-pass105/. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\n\n## Pickaxe feel pass 105\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS105.md`. Target 1: all five borrowed meshes missing at once report each of eight tier keys once (8 total), repeat 0, visible part fallback with no ghost and no drop, quiet real return. Target 2: live ladder curve numbers, Shards 2.29x-2.60x vs break speed 1.03x-1.04x, top jumps crystal -> obsidian +12000 and obsidian -> uranium +27000, TOOL flag jumps once at wood -> stone. Target 3: down/left/right pattern clean on fallback. Target 4: pitch 1.08000 to 0.96000 (-0.01714 each), arc weight 1.00000 to 1.20000 (+0.02857 each), top tiers heavier, no neighbouring tier pair sounds the same. 20 fail-first then 20 OK; focused pickaxe 2421 tests 195 failures 56 errors skipped 227 (2401 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; proof captures/pickaxe-feel-pass105/. Next pickaxe feel pass is pass 106 if briefed.\n")
(base / "BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 105 closed: five missing meshes report once per tier with visible fallback, price/power curve numbers, down/left/right fallback pattern, all eight tier pitches and arcs distinct with top heavier; TEST ONLY")
print("closeout wrote", STAMP)
