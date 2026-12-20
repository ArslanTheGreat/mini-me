from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "5ffee2340"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass104")
(base / "logs").mkdir(parents=True, exist_ok=True)

rounds = [
 ("r01-scope", "Target 1-4 lane scope: pass 104 markers and ready prints in Carry and Juice, BETA/map copies identical, protected files carry no pass 104 marker, Carry and Juice Client hashes pinned."),
 ("r02-glb-axis", "Target 1: all five owned pickaxe GLBs have longest native axis Y at 1.15 m; protected Pickaxe GripC1 uses size.X and gives 0.09630 to 0.09928; longest-axis grip is 1.26489."),
 ("r03-tier-table", "Target 1: the doc per-tier table matches GLB fitted sizes and protected C1 X for all eight tiers: wood/stone 0.09767, copper/iron 0.09804, gold/crystal 0.09928, obsidian 0.09630, uranium 0.09739."),
 ("r04-hand-place", "Target 1: today the hand sits at mid-shaft Y=0 on the +X side, 0.09630 to 0.09928 from centre; correct longest-axis C1 is 0.38511 from butt (11.67%) or 1.26489 from centre."),
 ("r05-protected-clean", "Target 1: protected Pickaxe, Tools and MineLifeClient stay unedited with pinned hashes and no pass 104 marker; the report is numbers only."),
 ("r06-ladder-rows", "Target 2: PickaxeLadder and PickaxeTiers rows carry exact price and exp values with no glimmer: wood 0/0, stone 250/20, copper 650/45, iron 1600/100, gold 3800/220, crystal 9000/500, obsidian 21000/1200, uranium 48000/3000."),
 ("r07-currency-keys", "Target 2: prices() maps shards and exp keys, Config reads price.shards and price.exp; Stone today is plainly 250 Shards plus 20 exp, not 20 Glimmer."),
 ("r08-x-long", "Target 3: X-long test mesh Size 3.3 x 0.18 x 0.18 gives measured stowed grip 1.26489 on X with fraction 0.3833; Carry reads X, Y and Z and overrides mismatch over 0.05."),
 ("r09-y-long", "Target 3: Y-long real starter tier fitted 0.25480 x 3.30000 x 1.61345 gives stowed 1.26489 and overrides protected 0.09767 because the difference exceeds 0.05."),
 ("r10-stale-override", "Target 3: stale Y-long grip values on an X-long mesh are overridden to 1.26489; missing grip falls back to measured 1.26489 for X, Y and Z-long handles."),
 ("r11-all-stowed", "Target 3: all eight real tiers and the X-long mesh stow at 1.26489; carryBasis uses tierGripXFor for passC1X and keeps the fallback clamp lines."),
 ("r12-report-once", "Target 4: meshTemplatePresent checks MeshPart under pcall; reportMissingTier records TIER_MISSING_REPORT[tierNow] before one print and returns false on repeats."),
 ("r13-hooks", "Target 4: attach, noteTierChange and step all call reportMissingTier in safe order; noteTierChange reports before the same-tier return and swing reset still writes once."),
 ("r14-fallback-visible", "Target 4: protected Pickaxe.build creates visible X-long fallback handle and head with HandleKind parts; Carry resolve accepts the BasePart handle and HGGrip, no invisible pickaxe."),
 ("r15-missing-swap", "Target 4: swap to a missing tier reports once, keeps carry and Juice bound with no error, no phantom arc and the visible part fallback standing."),
 ("r16-repeat-swap", "Target 4: repeated swaps on one missing tier report once, a second missing tier reports once, and the session missing-report set is never cleared."),
 ("r17-safe-guards", "Target 4: nil, non-string, missing folder and non-MeshPart template checks return false with no error; reportMissingTier stays boolean with no nil return."),
 ("r18-doc-proofs", "Target 3/4: the doc proves X-long and Y-long stowed grip at 1.26489, records the one-time missing tier report and visible fallback, and notes protected Pickaxe build print per build."),
 ("r19-juice-safe", "Target 4: Juice keeps visible fallback with no bare-hand arc or sound and writes no attributes; Carry owns the one missing tier report; source has no MeshPart word in Juice."),
 ("r20-guards", "Lane guards hold: refreshed Carry hash pins across old tests, Juice shared hash and size pinned, Juice Client hash pinned, protected files no pass 104 marker, parity."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">grip numbers</text><rect x="235" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="255" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">price keys</text><rect x="405" y="75" width="170" height="40" rx="8" fill="#4b5563"/><text x="425" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">missing mesh once</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">Y-long grip report, shards + exp, X/Y stowed proof, part fallback once</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 104 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 104 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. In-hand grip for all eight tiers: today the pickaxe turns crosswise at mid-shaft; this is the protected `Pickaxe.luau` `size.X` fault reported for owner decision, numbers in `docs/PICKAXE-FEEL-PASS104.md`.
2. Stone Pickaxe shop row: shows 250 Shards and 20 exp, not Glimmer.
3. Stowed all eight tiers: head sits on the shaft end with grip 1.26489 on the longest axis; X-long future mesh behaves the same.
4. Swap to a tier with no MeshPart placed: visible part fallback appears, no invisible pickaxe, no red error, and one missing-tier report per missing tier; repeated swaps do not repeat the lane report.
5. Ready prints: `[Carry] feel pass 104 ready:` and `[Juice] feel pass 104 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
''', encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 104 notes (TEST ONLY)

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

- Target 1: report only in `docs/PICKAXE-FEEL-PASS104.md`; all five owned GLBs are Y-long, protected `size.X` gives in-hand C1 0.09630 to 0.09928 for all eight tiers; correct longest-axis value is 1.26489 (0.38511 from butt, 11.67%). No protected edit.
- Target 2: report only; exact rows wood 0/0, stone 250/20, copper 650/45, iron 1600/100, gold 3800/220, crystal 9000/500, obsidian 21000/1200, uranium 48000/3000 with keys `shards` and `exp`; Stone is 250 Shards plus 20 exp, not Glimmer.
- Target 3: proof only; X-long test mesh 3.3 x 0.18 x 0.18 and Y-long starter tier both stow at 1.26489 with fraction 0.3833.
- Target 4: local Carry adds `TIER_MISSING_REPORT`, `meshTemplatePresent` and `reportMissingTier` with once-per-tier reporting in attach, noteTierChange and step; visible part fallback stays, no error, no invisible pickaxe. Local Juice adds marker and ready print only, no `MeshPart` word.
- Checks: fail-first 20 failures; after fix 20 OK; focused pickaxe 2401 tests 195 failures 56 errors skipped 227 (2381 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95-98 80 tests 20 failures all outside-lane PhysicalMining parity; parser 3 skipped; full count 10475.
- 20 source SVG mockups under `frames/`, `LOOK-CHECK.md`, `logs/`, `fix.patch`. Source mockups, not live Studio Play.
''', encoding="utf-8")

p = Path("docs/PICKAXE-FEEL-PASS104.md")
p.write_text(p.read_text() + f'''

## Close-out ({STAMP})

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.058s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.090s OK`.
- Focused pickaxe: `Ran 2401 tests in 3.000s FAILED (failures=195, errors=56, skipped=227)`; 2381 baseline tests + 20 pass 104 tests, same baseline 251 failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.200s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10475` tests (10455 at pass 103 + 20 pass 104).

### Proof (`captures/pickaxe-feel-pass104/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/` (fail-first, after-fix, focused pickaxe, pass 95-98, parser, focused baseline), `fix.patch`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 104 (owed on TahaLaptop and the owner's phone)
1. In hand all eight tiers: record the crosswise hold for the owner's protected `Pickaxe.luau` decision (numbers in Target 1).
2. Shop Stone Pickaxe: confirm 250 Shards and 20 exp shown.
3. Stowed all eight tiers: head sits on shaft end; X-long future mesh will follow the longest axis.
4. Swap to a tier with no MeshPart placed: visible part fallback, no invisible pickaxe, no error, one missing tier report per missing tier.
5. Ready prints: `[Carry] feel pass 104 ready:` and `[Juice] feel pass 104 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
''', encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head = s[:i0]
rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 104 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass104_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\n\n## Pass 104 in-hand grip report, exact prices, X-long stowed proof and missing-tier fallback (20 Dec 2026)\n\nPass 104 records the in-hand grip fault for all eight tiers from the five Y-long owned meshes: protected `Pickaxe.luau` `size.X` gives C1 X 0.09630 to 0.09928 at mid-shaft on the +X side, while longest-axis grip is 1.26489 (0.38511 from butt, 11.67%); no protected edit. It reports exact ladder prices with `shards` and `exp` keys, and plainly says Stone is 250 Shards plus 20 exp, not Glimmer. Carry stowed grip is proven at 1.26489 for an X-long test mesh (3.3 x 0.18 x 0.18) and a Y-long real tier (starter 0.25480 x 3.30000 x 1.61345). Carry reports a missing tier mesh once per tier, keeps the visible part fallback and has no error. Protected `MineLifeClient` faults and Pass 98 Part A stand. Full doc `docs/PICKAXE-FEEL-PASS104.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n")

p = Path("docs/PICKAXE-FEEL-CAPTURES.md")
s = p.read_text()
marker = "- **Pass 103 (current, 2026-12-19):**"
new = "- **Pass 104 (current, 2026-12-20):** `captures/pickaxe-feel-pass104/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS104.md`.\n"
if marker in s:
    s = s.replace("- **Pass 103 (current, 2026-12-19):**", "- **Pass 103, 2026-12-19:**", 1)
    s = s.replace("- **Pass 103, 2026-12-19:**", new + "- **Pass 103, 2026-12-19:**", 1)
else:
    s = s.replace("## ", new + "## ", 1) if "## " in s else s + new
p.write_text(s)

hand = f'''## Update {STAMP} (BUCK) - pickaxe feel pass 104 closed (TEST ONLY)

- **Pass 104 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS104.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`; carry hash `f57915a93d030d46`, Juice Client hash `38019014ec5e50d0`. Protected pickaxe, HUD, tool owner, ride, Save, Ladder, Tiers, movement, mine, origin files, `MineLifeClient.luau` and `SAVE-LOCK.md` untouched. Pass 98 Part A parity report stands.
- **Target 1 (numbers only, no protected edit):** all five owned GLBs Y-long; protected `Pickaxe.luau` `0.3833 * size.X` gives in-hand C1 X 0.09630 to 0.09928 for all eight tiers, at mid-shaft Y=0 on the +X side 0.02932 to 0.03023 inside the face. Correct longest-axis C1 is 1.26489 (0.38511 from butt, 11.67%). Per-tier fitted sizes and C1 table in the doc.
- **Target 2:** exact ladder rows use `shards` and `exp`: wood 0/0, stone 250/20, copper 650/45, iron 1600/100, gold 3800/220, crystal 9000/500, obsidian 21000/1200, uranium 48000/3000. Stone today is **250 Shards plus 20 exp**, not Glimmer.
- **Target 3:** stowed grip follows longest axis at 1.26489 (fraction 0.3833): X-long test mesh 3.3 x 0.18 x 0.18 -> 1.26489 on X; Y-long starter tier 0.25480 x 3.30000 x 1.61345 -> 1.26489 on Y overriding protected 0.09767.
- **Target 4:** Carry adds `meshTemplatePresent` and `reportMissingTier` with `TIER_MISSING_REPORT` once per tier in attach, noteTierChange and step; protected part fallback stays visible (shaft 3.3 x 0.18 x 0.18, head 2.2), Carry resolves it with no drop, no error and no invisible pickaxe. Protected `Pickaxe.build` still prints its own `[Pick]` line per build; outside lane, reported only.
- **Checks:** fail-first `Ran 20 tests in 0.058s FAILED (failures=20)`; after fix `Ran 20 tests in 0.090s OK`; focused pickaxe 2401 tests 195 failures 56 errors skipped 227 (2381 baseline + 20, same baseline 251 failures and errors, 0 new); pass 95/96/97/98 80 tests 20 failures all outside-lane PhysicalMining parity; parser skipped 3; 20 `pickaxe feel pass 104` TEST ONLY ledger rows; full count mirror 10475; proof `captures/pickaxe-feel-pass104/`.
- **Owed / flags:** phone and TahaLaptop Studio Play check of pass 104 items 1-5; owner decision on protected `Pickaxe.luau` Y-long in-hand `size.X` grip and protected `Pickaxe.build` per-build missing mesh print; owner confirmation whether second tier cost stays `exp` rather than Glimmer; owner/Boofy decide pass 98 Part A map sync and protected `MineLifeClient` faults; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

'''
p = Path("docs/BUCK-HANDOFF.md")
p.write_text(hand + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 104 closed (TEST ONLY)\n\n- Pass 104 fix `{FIX}`: in-hand grip documented 0.09630-0.09928 vs longest-axis 1.26489 for all eight tiers (protected Pickaxe size.X fault reported); exact prices all use `shards` + `exp`, Stone 250 Shards plus 20 exp not Glimmer; stowed grip proven 1.26489 for X-long test mesh and Y-long real tier; Carry reports missing tier mesh once per tier with visible part fallback and no error. MineLife owner faults and Pass 98 Part A stand. Fail-first 20 then 20 OK; focused pickaxe 2401 tests 195 failures 56 errors skipped 227 (2381 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95/96/97/98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10475; proof captures/pickaxe-feel-pass104/. TEST ONLY, 0 Studio Play frames, no save, no publish; owed phone and TahaLaptop check.\n\n" + p.read_text())
p = Path("docs/CURRENT-STATE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 104 closed (TEST ONLY)\n\n- Pass 104 fix `{FIX}`: in-hand grip numbers documented for all eight tiers (protected Pickaxe `size.X` 0.09630-0.09928 vs correct 1.26489, report only); exact ladder prices with `shards` and `exp`; Stone is 250 Shards plus 20 exp, not Glimmer; stowed grip 1.26489 proven for X-long test mesh and Y-long starter tier; Carry reports missing tier mesh once per tier, visible part fallback stays with no error. Protected `MineLifeClient` faults and Pass 98 Part A stand. 20 fail-first then 20 OK; focused pickaxe 2401 tests 195 failures 56 errors skipped 227 (2381 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10475; proof captures/pickaxe-feel-pass104/. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\n\n## Pickaxe feel pass 104\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS104.md`. Target 1: in-hand grip numbers for all eight tiers, protected `Pickaxe.luau` `size.X` 0.09630-0.09928 vs longest-axis 1.26489 reported only. Target 2: exact ladder prices all use `shards` + `exp`; Stone is 250 Shards plus 20 exp, not Glimmer. Target 3: stowed grip 1.26489 proven for X-long test mesh 3.3 x 0.18 x 0.18 and Y-long real starter tier. Target 4: Carry reports missing tier mesh once per tier with visible part fallback, no invisible pickaxe and no error. 20 fail-first then 20 OK; focused pickaxe 2401 tests 195 failures 56 errors skipped 227 (2381 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; proof captures/pickaxe-feel-pass104/. Next pickaxe feel pass is pass 105 if briefed.\n")
(base / "BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 104 closed: in-hand grip numbers reported, exact shards/exp prices, X-long and Y-long stowed grip proof, missing-tier fallback once; TEST ONLY")
print("closeout wrote", STAMP)
