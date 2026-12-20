from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "920d671e7"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass106")
(base / "logs").mkdir(parents=True, exist_ok=True)

rounds = [
 ("r01-scope", "Target 1-4 lane scope: pass 106 markers and once-per-session ready guards in Carry and Juice, BETA/map copies identical, protected files carry no pass 106 marker, hashes pinned."),
 ("r02-ladder-table", "Target 1: live ladder rows and step table match exact numbers; Shards 2.60x to 2.29x vs current break speed 1.03x-1.04x."),
 ("r03-match-math", "Target 1: price-matched gap needed per step is exact: 0.33615, 0.13656, 0.05750, 0.02428, 0.01040, 0.00455 s against current 0.874 to 0.703 s."),
 ("r04-options", "Target 1: three options: speed-only gaps 0.00455 s uranium and 0.00910 s top break; price-only obsidian 9372 and uranium 9679; both at floor 9720/9720 and 1.400 s top break."),
 ("r05-gap-chain", "Target 2: live gap chain 0.900 to 0.703 passes Ladder gapFor, PickaxeTiers rows, Config toolSwingGap, PhysicalMining TOOL gap and MineLifeClient swingGap into nextSwingAt."),
 ("r06-no-drop", "Target 2: no dropped beat; one outstanding hit per press, pattern next 2,3,1, nextSwingAt gates clicks and server rejects early swings on the same tool gap."),
 ("r07-swap-reset", "Target 2: swap resets nextSwingAt to 0 on Equipped, pattern resets, server toolOf reads the new tool gap, Carry writes HG_PickCarryTier and HG_PickSwingReset."),
 ("r08-rejoin-reset", "Target 2: rejoin resets nextSwingAt on CharacterAdded and CharacterRemoving, server lastChar clears lastSwing, Carry attach resets timing; protected MineLifeClient has no HG_PickSwingReset listener (report only)."),
 ("r09-ready-guard", "Target 3: Carry and Juice FEEL106_READY_PRINTED guards return before print after one call; simulated repeat calls print once; one guard flag write each."),
 ("r10-ready-no-fight", "Target 3: pass 106 ready lines are one top-level call each; absent from step, attach, detach, slash, hitSound; pass 105 ready top-level one each."),
 ("r11-arc-visual-only", "Target 4: tierArcFor and tierArcWeight read only in the visual slash function; absent from hitNumberPoints, hitSound, PhysicalMining, PickaxeHit and MineLifeClient; Juice writes no attributes."),
 ("r12-hit-radius", "Target 4: hit radius is stat-driven at PickaxeHit.REACH = 13 and server inRange; client reachNow reads tool Reach with 13 fallback and ignores arc weight."),
 ("r13-damage", "Target 4: damage is stat-driven by pick progression and powerMeets; hitNumberPoints replays pick, hitsBefore and dealt with no arc term; 16-hit top seam 3 swings at pick 8."),
 ("r14-forge-rule", "Target 4: arc weight scales only visual radius, length and thickness; Forge rule stat-driven hit, visual head and arc stated; uranium radius 2.4000 vs wood 2.0000 (+0.4 studs)."),
 ("r15-top-seam", "Target 1/2: top tier 16-hit seam takes 3 uranium swings; current breaking hit 1.406 s and next slot 2.109 s; wood takes 16 swings 13.500 s breaking hit."),
 ("r16-floor-clip", "Target 2: protected GAP_MIN 0.70 s and fixed 0.6667 s clip; every current gap is legal, while speed-only gaps 0.00455 s to 0.33615 s fall below the floor and clip."),
 ("r17-ladder-untouched", "Target 1/2: protected ladder and Config rows stay exact with no pass 106 marker; report only says no ladder edit."),
 ("r18-price-cuts", "Target 1: option B prices 9372/9679 match 1.0413x and 1.0328x speed; option C prices 9720/9720 match 1.08x and 1.00x at floor; top break 1.400 s, 0.006 s faster."),
 ("r19-visual-guard", "Target 4: Juice pass 106 source comment marks arc weight visual only; hitNumberPoints reads pick, hitsBefore, dealt and never tierArcFor; server never reads arc weight."),
 ("r20-guards", "Lane guards hold: refreshed Carry hash pins across old tests, Juice Client hash and size pinned, shared Juice hash 3a55f902fdc2262a and size 39766 pinned, protected files no pass 106 marker, parity."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">fair curve options</text><rect x="235" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="255" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">gap 0.900 to 0.703 s</text><rect x="405" y="75" width="170" height="40" rx="8" fill="#4b5563"/><text x="425" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">ready once + visual arc</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">price match 0.333 s to 0.005 s gap, swap/rejoin reset, arc never hits</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 106 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text('''# Pickaxe Feel Pass 106 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Curve decision is a report for Arslan: price 2.29x-2.60x per step vs break speed 1.03x-1.04x; options A speed-only needs gaps 0.00455-0.33615 s below the 0.70 s floor and 0.6667 s clip; B cuts obsidian to 9372 and uranium to 9679; C sets top gaps 0.700 s and prices 9720/9720; top 16-hit seam current break 1.406 s, A 0.00910 s, B 1.406 s, C 1.400 s.
2. Gap check in Studio Play: wood swing gap 0.900 s, uranium 0.703 s; swap wood to uranium and click at once, then rejoin and click at once; each tier uses its own gap and no click beat is skipped.
3. Output check: `[Carry] feel pass 106 ready:` and `[Juice] feel pass 106 ready:` appear once at load, not on swings or during a fight.
4. Arc visual only: uranium slash looks 20% bigger than wood (radius 2.4 vs 2.0 studs), while hits still land only inside 13 studs and the damage number is unchanged. R6 only, C0 only, no Right Shoulder.Transform, no R15.
''', encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 106 notes (TEST ONLY)

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

- Target 1: report only in `docs/PICKAXE-FEEL-PASS106.md`; per finite step price match needs +128.57% to +160.00% break speed and gaps 0.00455-0.33615 s vs current +3.27% to +4.13% and gaps 0.874-0.703 s. Top 16-hit seam with uranium: 3 swings, current 1.406 s breaking hit / 2.109 s slot. Options: A speed-only 0.00910 s top break but breaks 0.70 s floor and 0.6667 s clip; B cut obsidian 21000->9372 and uranium 48000->9679, top break 1.406 s; C both at floor top gaps 0.700 s, prices 9720/9720, top break 1.400 s. No ladder edits.
- Target 2: proof only; gap chain 0.900 to 0.703 s through Ladder gapFor, PickaxeTiers, Config.toolSwingGap, PhysicalMining TOOL gap/cooldown/readyAt, MineLifeClient swingGap/nextSwingAt; one outstanding hit per press; swap Equipped resets nextSwingAt=0 and server toolOf uses new tool gap; rejoin CharacterAdded/Removing resets nextSwingAt=0 and server lastChar clears lastSwing; Carry resets HG_PickSwingReset. Protected MineLifeClient has no HG_PickSwingReset listener; reported only.
- Target 3: Carry and Juice add `FEEL106_READY_PRINTED` and `printFeel106ReadyOnce`, one top-level call per module; repeat calls print once; not inside step, attach, slash, hitSound or fight path.
- Target 4: proof only plus comment; tierArcFor/tierArcWeight only in visual slash; hit radius stays 13 studs and damage stays pick/hit progression; arc radius 2.0 wood to 2.4 uranium (+0.4 studs); Juice writes no attributes.
- Checks: fail-first 20 failures; after fix 20 OK; focused pickaxe 2441 tests 195 failures 56 errors skipped 227 (2421 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95-98 80 tests 20 failures all outside-lane PhysicalMining parity; parser 3 skipped; full count 10655.
- 20 source SVG mockups under `frames/`, `LOOK-CHECK.md`, `logs/`, `fix.patch`. Source mockups, not live Studio Play.
''', encoding="utf-8")

p = Path("docs/PICKAXE-FEEL-PASS106.md")
s = p.read_text()
i = s.index("## Checks")
p.write_text(s[:i] + f'''## Close-out ({STAMP})

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.080s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.079s OK`.
- Focused pickaxe: `Ran 2441 tests in 4.216s FAILED (failures=195, errors=56, skipped=227)`; 2421 baseline tests + 20 pass 106 tests, same baseline 251 failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.345s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.002s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10655` tests (10635 at pass 105 merge + 20 pass 106).

### Proof (`captures/pickaxe-feel-pass106/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/` (fail-first, after-fix, focused pickaxe, pass 95-98, parser), `fix.patch`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 106 (owed on TahaLaptop and the owner's phone)
1. Curve decision is for Arslan; no ladder edit in this pass.
2. Gap check: wood 0.900 s, uranium 0.703 s; swap wood to uranium and click at once; rejoin and click at once; each uses its tier gap and no beat is skipped.
3. Ready prints: `[Carry] feel pass 106 ready:` and `[Juice] feel pass 106 ready:` once at load, never on swings or in a fight.
4. Arc visual only: uranium slash 20% bigger (radius 2.4 vs 2.0 studs) while hit reach stays 13 studs and damage numbers stay the same. R6 only, C0 only, no Right Shoulder.Transform, no R15.
''', encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head = s[:i0]
rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 106 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass106_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\n\n## Pass 106 fair curve options, gap timing proof, once-per-session ready prints and visual-only arc (20 Dec 2026)\n\nPass 106 gives Arslan the numbers for the fair curve: price rises 2.2857x-2.6000x per step while break speed rises 1.03x-1.04x. Matching price with speed needs +128.57% to +160.00% per step and gaps 0.00455-0.33615 s, below the 0.70 s floor and 0.6667 s clip. Option B cuts obsidian 21000->9372 and uranium 48000->9679; option C sets top gaps 0.700 s and prices 9720/9720; top 16-hit seam break time is 1.406 s now, 0.00910 s with speed-only, 1.406 s with price-only, 1.400 s with both at floor. It proves the 0.900 to 0.703 s gap chain plays per tier with no dropped beat and resets on swap and rejoin. Carry and Juice add once-per-session ready print guards. Arc weight stays visual only: hit reach stays 13 studs and damage stays stat-driven while uranium arc radius is 2.4 vs wood 2.0 studs. Protected files and ladder untouched; owner decisions stand. Full doc `docs/PICKAXE-FEEL-PASS106.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n")

p = Path("docs/PICKAXE-FEEL-CAPTURES.md")
s = p.read_text()
marker = "- **Pass 105 (current, 2026-12-20):**"
new = "- **Pass 106 (current, 2026-12-20):** `captures/pickaxe-feel-pass106/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS106.md`.\n"
if marker in s:
    s = s.replace("- **Pass 105 (current, 2026-12-20):**", "- **Pass 105, 2026-12-20:**", 1)
    s = s.replace("- **Pass 105, 2026-12-20:**", new + "- **Pass 105, 2026-12-20:**", 1)
else:
    s = s.replace("## ", new + "## ", 1) if "## " in s else s + new
p.write_text(s)

hand = f'''## Update {STAMP} (BUCK) - pickaxe feel pass 106 closed (TEST ONLY)

- **Pass 106 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS106.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`; Carry hash `74f1da1608191553`, Juice Client hash `ea83e5f798bbdb01`. Protected pickaxe, HUD, tool owner, ride, Save, Ladder, Tiers, Juice shared, Config, movement, mine, origin files, `MineLifeClient.luau` and `SAVE-LOCK.md` untouched. Pass 98 Part A parity report stands.
- **Target 1 (report for Arslan, no ladder edit):** finite step price match needs break speed +160.00% (stone->copper), +146.15%, +137.50%, +136.84%, +133.33%, +128.57% per step, i.e. gaps 0.33615, 0.13656, 0.05750, 0.02428, 0.01040, 0.00455 s; now break speed is +3.92%, +3.70%, +3.58%, +3.57%, +4.13%, +3.27% and gaps 0.874 to 0.703 s. Wood->stone price is free to 250 (no finite match), now +2.97%. Top tier 16-hit seam with uranium takes 3 swings: current 1.406 s breaking hit / 2.109 s slot. Options: **A speed-only** top break 0.00910 s but gaps below protected 0.70 s floor and 0.6667 s clip from stone->copper; **B cut top two prices** obsidian 21000->9372 (-55.37%), uranium 48000->9679 (-79.84%), top break unchanged 1.406 s; **C both at floor** top gaps 0.700 s, obsidian 21000->9720 (-53.71%), uranium 48000->9720 (-79.75%), top break 1.400 s (only 0.006 s faster).
- **Target 2:** gap chain 0.900 to 0.703 s is live through Ladder gapFor, PickaxeTiers rows, Config.toolSwingGap, PhysicalMining TOOL gap/cooldown/readyAt and MineLifeClient swingGap/nextSwingAt; one outstanding hit per press and pattern 2,3,1 so no beat is dropped; swap Equipped resets nextSwingAt=0 and server toolOf uses the new tool gap; rejoin CharacterAdded/Removing resets nextSwingAt=0 and server lastChar clears lastSwing; Carry resets HG_PickSwingReset. Protected MineLifeClient has no HG_PickSwingReset listener; reported only.
- **Target 3:** Carry and Juice add `FEEL106_READY_PRINTED` and `printFeel106ReadyOnce`; one top-level call per module; repeat calls print once; never in step, attach, slash, hitSound or fight path.
- **Target 4:** arc weight stays visual only; tierArcFor/tierArcWeight only scale visual slash radius, length and thickness (uranium 2.4000/0.8880/0.1920 vs wood 2.0000/0.7400/0.1600, +20%); hit reach stays 13 studs and damage stays stat-driven by pick progression and hitNumberPoints replay; Juice writes no attributes.
- **Checks:** fail-first `Ran 20 tests in 0.080s FAILED (failures=20)`; after fix `Ran 20 tests in 0.079s OK`; focused pickaxe 2441 tests 195 failures 56 errors skipped 227 (2421 baseline + 20, same baseline 251 failures and errors, 0 new); pass 95/96/97/98 80 tests 20 failures all outside-lane PhysicalMining parity; parser skipped 3; 20 `pickaxe feel pass 106` TEST ONLY ledger rows; full count mirror 10655; proof `captures/pickaxe-feel-pass106/`.
- **Owed / flags:** phone and TahaLaptop Studio Play check of pass 106 items 2-4; Arslan decision on fair curve option A/B/C and any protected ladder/floor/clip edit; owner decision on protected `Pickaxe.luau` Y-long in-hand `size.X` grip and protected `Pickaxe.build` per-build missing mesh print; existing Juice fight-path diagnostics `[Juice] hit` etc. remain outside the two ready prints; owner/Boofy decide pass 98 Part A map sync and protected `MineLifeClient` faults; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

'''
p = Path("docs/BUCK-HANDOFF.md")
p.write_text(hand + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 106 closed (TEST ONLY)\n\n- Pass 106 fix `{FIX}`: fair curve numbers for Arslan: price match needs +128.57% to +160.00% break speed and gaps 0.00455-0.33615 s vs current +3.27% to +4.13% and gaps 0.874-0.703 s; top 16-hit seam 3 uranium swings current break 1.406 s, option A 0.00910 s (below floor/clip), B prices 9372/9679 top break 1.406 s, C top gaps 0.700 s prices 9720/9720 top break 1.400 s; no ladder edit. Gap chain 0.900 to 0.703 s proven with no dropped beat and reset on swap and rejoin. Carry and Juice ready prints guarded once per session. Arc weight visual only: radius 2.4 vs 2.0 studs, hit reach 13 studs and damage stat-driven unchanged. Protected files and ladder untouched. Fail-first 20 then 20 OK; focused pickaxe 2441 tests 195 failures 56 errors skipped 227 (2421 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95/96/97/98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10655; proof captures/pickaxe-feel-pass106/. TEST ONLY, 0 Studio Play frames, no save, no publish; owed phone and TahaLaptop check and Arslan curve decision.\n\n" + p.read_text())
p = Path("docs/CURRENT-STATE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 106 closed (TEST ONLY)\n\n- Pass 106 fix `{FIX}`: fair curve report for Arslan with price-matched break speed (+128.57% to +160.00%) vs now (+3.27% to +4.13%), three options A speed-only (top break 0.00910 s, below floor/clip), B cut top two prices (9372/9679, top break 1.406 s), C both at floor (gaps 0.700 s, prices 9720/9720, top break 1.400 s); no ladder edit. Gap 0.900 to 0.703 s chain proven, no dropped beat, resets on swap and rejoin. Two ready prints guarded once per session each. Arc weight visual only: radius 2.4 vs 2.0 studs, hit reach 13 studs and damage unchanged. Protected files and ladder untouched. 20 fail-first then 20 OK; focused pickaxe 2441 tests 195 failures 56 errors skipped 227 (2421 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10655; proof captures/pickaxe-feel-pass106/. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\n\n## Pickaxe feel pass 106\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS106.md`. Target 1: fair curve report for Arslan, price match needs +128.57% to +160.00% break speed and gaps 0.00455-0.33615 s vs current +3.27% to +4.13% and gaps 0.874-0.703 s; options A speed-only top break 0.00910 s (below 0.70 s floor and 0.6667 s clip), B cut top two prices to 9372/9679 top break 1.406 s, C both at floor top gaps 0.700 s prices 9720/9720 top break 1.400 s; no ladder edit. Target 2: gap chain 0.900 to 0.703 s proven, no dropped beat, resets on swap and rejoin. Target 3: Carry and Juice ready prints guarded once per session, not on swings. Target 4: arc weight visual only, hit reach 13 studs and damage stat-driven unchanged. 20 fail-first then 20 OK; focused pickaxe 2441 tests 195 failures 56 errors skipped 227 (2421 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; proof captures/pickaxe-feel-pass106/. Next pickaxe feel pass is pass 107 if briefed.\n")
(base / "BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 106 closed: fair curve options for Arslan, gap 0.900 to 0.703 s timing proof, ready prints once per session, arc weight visual only; TEST ONLY")
print("closeout wrote", STAMP)
