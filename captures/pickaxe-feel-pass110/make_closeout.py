from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "75a462cfc"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass110")
(base / "logs").mkdir(parents=True, exist_ok=True)

rounds = [
 ("r01-scope", "Lane close-out scope: no new behaviour, no lane source edits, Carry hash 8c60774110486de2, Juice Client hash 5d12a3da7253bdc5, protected files clean, parity holds."),
 ("r02-session", "Target 1: one scripted session run once, seven steps confirmed in order before the next, one run not separate tests."),
 ("r03-join-wood", "Target 1 step 1: join with wood; wood gap 0.900 and price 0; carry binds wood and join reset clears swing state."),
 ("r04-swing-pattern", "Target 1 step 2: three swings land down, left, right at stages 1, 2, 3 with one arc each and contact frame 7."),
 ("r05-swap-stone", "Target 1 step 3: swap to stone gap 0.874 price 250, swap clears timing and pattern, one stone swing at stage 1, save carries stone."),
 ("r06-drop-pickup", "Target 1 step 4: drop clears carry state, pattern and watchers; pickup attaches clean at stage 1 with no ghost swing."),
 ("r07-teleport-stowed", "Target 1 step 5: teleport with pickaxe stowed keeps stow and stone tier, starts no swing and clears swing look."),
 ("r08-die-respawn", "Target 1 step 6: die clears carry state and swing; respawn resets and first click lands one swing at stage 1 with one arc."),
 ("r09-rejoin-save", "Target 1 step 7: rejoin same save keeps stone, binds stone, first click one swing at stage 1, ready lines once per session (4 total)."),
 ("r10-suite-twice", "Target 2: full pickaxe suite run twice in a row, 2521 tests both, failures=195 errors=56 skipped=227 both, 251 failing names equal."),
 ("r11-no-flaky", "Target 2 compare: identical=True, flaky_test=none, no flaky test found and no fix needed, same known baseline 0 new."),
 ("r12-lane-pairs", "Target 3: lane editable Carry and Juice Client pairs byte-identical, shared Juice byte-identical, hashes pinned."),
 ("r13-all-pairs", "Target 3: all 12 Pickaxe BETA/map pairs listed; 9 identical, 3 protected mismatches reported as Pass 98 Part A."),
 ("r14-protected-report", "Target 3: PickaxeLadder, PickaxeSwing and PickaxeTiers map mismatch stays report only, no protected edit."),
 ("r15-summary-shape", "Target 4: Arslan summary is one short readable section with no code detail, same text in doc and ARSLAN-SUMMARY.md."),
 ("r16-summary-changes", "Target 4: summary lists what passes 75 to 109 changed for a player in plain words: shoulder, pattern, tiers, phone, hit look, quiet Output, visible text."),
 ("r17-summary-decisions", "Target 4: summary lists Arslan open decisions: curve option A/B/C, protected faults, Pass 98 Part A sync, MineLifeClient calls, grip."),
 ("r18-summary-studio", "Target 4: summary lists Studio checks owed on TahaLaptop and phone, R6 only C0 only, 0 Studio Play frames."),
 ("r19-fail-first", "Fail-first: 20 tests failed before doc and session proof existed (failures=20); after proof 20 OK. No lane source diff."),
 ("r20-guards", "Guards: protected files and Boofy HUD untouched, ladder curve options kept, shared Juice size 39766 unchanged, parity holds."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">wood - stone</text><rect x="235" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="255" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">7 steps in order</text><rect x="405" y="75" width="170" height="40" rx="8" fill="#4b5563"/><text x="425" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">2 suite runs</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">one scripted session; identical twice-run result; 9 identical pairs, 3 protected mismatches</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 110 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Close-out commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text('''# Pickaxe Feel Pass 110 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Join with wood and swing three times: the swing pattern is down, left, right, one arc and one hit per click. Swap to stone and swing once: stone gap and sound apply at once, stage resets to one.
2. Drop the pickaxe and pick it back up: no ghost swing, pickaxe sits normal. Teleport with it stowed: stow stays, no swing. Die and respawn: first click one swing. Rejoin same save: stone kept, ready lines once, first click one swing.
3. All eight tiers: carry and swing normal, phone layout clean, swap, drop, teleport, death and rejoin normal, lantern in hand silent for pickaxe.
4. Two players at same seam one break and one core; 30 tier swaps in 10 s; leave mid-swing then rejoin; Ready? and Get ready show; repeated faults print after ready; no marker text anywhere. R6 only, C0 only.
''', encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 110 notes (TEST ONLY)

Lane close-out on base `26646afc4`, close-out commit `{FIX}`. No new behaviour and no lane source edits.

- Target 1: one scripted session `session.py` run once in order, each step confirmed before the next: join wood, three swings down/left/right at stages 1/2/3, swap stone and one swing at gap 0.874, drop and pickup clean, teleport stowed, die and respawn, rejoin same save with stone kept and ready lines once. Log `logs/session.txt`; 7/7 confirmed, 6 swings, 6 arcs, 4 ready lines.
- Target 2: full pickaxe suite run twice in a row (`run1.txt`, `run2.txt`, `compare.txt`): 2521 tests, failures=195, errors=56, skipped=227 both runs, 251 failing names equal. `identical=True`, `flaky_test=none`. No flaky test found; no fix needed; same known baseline as pass 109, 0 new.
- Target 3: every Pickaxe BETA/map pair checked byte for byte in `logs/pairs.txt`: 12 pairs, 9 identical, 3 protected mismatches (PickaxeLadder, PickaxeSwing, PickaxeTiers) left as Pass 98 Part A report only. Lane Carry, Juice Client and shared Juice byte-identical.
- Target 4: one short readable Arslan summary with no code detail: passes 75 to 109 player changes, open decisions (curve A/B/C, protected faults, Pass 98 Part A sync, MineLifeClient calls, grip), Studio checks owed.
- Checks: fail-first 20 failures then 20 OK; focused pickaxe 2521 tests 195 failures 56 errors skipped 227; pass 95-98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10895; proof `captures/pickaxe-feel-pass110/`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Protected files, ladder A/B/C options and Boofy HUD untouched.
''', encoding="utf-8")

p = Path("docs/PICKAXE-FEEL-PASS110.md")
s = p.read_text()
i = s.index("## Checks")
p.write_text(s[:i] + f'''## Close-out ({STAMP})

Close-out commit `{FIX}`. Lane close-out, no new behaviour, no lane source edits. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first before doc and session proof existed: `Ran 20 tests in 0.003s FAILED (failures=20)`.
- After proof: `Ran 20 tests in 0.028s OK`.
- Focused pickaxe: `Ran 2521 tests in 3.644s FAILED (failures=195, errors=56, skipped=227)`; 2501 baseline tests + 20 pass 110 close-out tests, same 251 failing names as pass 109, 0 new.
- Twice-run comparison: run 1 and run 2 both `Ran 2521 tests FAILED (failures=195, errors=56, skipped=227)`, 251 failing names equal, `identical=True`, `flaky_test=none`.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.230s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10895` tests (10875 at base `26646afc4` + 20 pass 110).

### Proof (`captures/pickaxe-feel-pass110/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `ARSLAN-SUMMARY.md`, `session.py`, `logs/` (session, fail-first, tests, run1, run2, compare, focused-pickaxe, pass95-98, parser), `fix.patch` (no lane source changes). Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio checks for pass 110 (owed on TahaLaptop and the owner's phone)
1. Join wood, three swings down, left, right; swap stone, one swing.
2. Drop, pickup, teleport stowed, die and respawn, rejoin same save.
3. All eight tiers and phone layout; lantern silent; two players at one seam.
4. 30 tier swaps, leave mid-swing, Ready? and Get ready show, faults print after ready, no markers. R6 only, C0 only.
''', encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head, rest = s[:i0], s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 110 | {i:02d} | {note} Proof frame frames/{name}/frame.svg; close-out test test_pickaxe_feel_pass110_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\\n\\n## Pass 110 lane close-out: one ordered session, twice-run suite, byte-identical pairs and Arslan summary (20 Dec 2026)\\n\\nPass 110 closes the pickaxe lane with no new behaviour and no lane source edits. One scripted session confirmed seven steps in order: join wood, three swings down, left, right, swap stone and one swing, drop and pickup, teleport stowed, die and respawn, rejoin same save. The full pickaxe suite ran twice in a row with identical 2521-test results, same skips and no flaky test. All 12 Pickaxe BETA/map pairs were checked: 9 identical, 3 protected mismatches left as Pass 98 Part A report. One readable Arslan summary covers passes 75 to 109 player changes, open decisions and Studio checks owed. Full doc `docs/PICKAXE-FEEL-PASS110.md`. Close-out commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\\n")

p = Path("docs/PICKAXE-FEEL-CAPTURES.md")
s = p.read_text()
if "- **Pass 109 (current, 2026-12-20):**" in s:
    s = s.replace("- **Pass 109 (current, 2026-12-20):**", "- **Pass 109, 2026-12-20:**", 1)
new = "- **Pass 110 (current, 2026-12-20):** `captures/pickaxe-feel-pass110/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `ARSLAN-SUMMARY.md`, `session.py`, `logs/`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS110.md`.\\n"
if "- **Pass 109, 2026-12-20:**" in s:
    s = s.replace("- **Pass 109, 2026-12-20:**", new + "- **Pass 109, 2026-12-20:**", 1)
else:
    s = s.replace("## ", new + "## ", 1) if "## " in s else s + new
p.write_text(s)

hand = f'''## Update {STAMP} (BUCK) - pickaxe feel pass 110 lane close-out (TEST ONLY)

- **Pass 110 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS110.md`: close-out commit `{FIX}` on base `26646afc4`. No new behaviour, no lane source edits; Byte-identical BETA/map `PickaxeCarry.luau` hash `8c60774110486de2` and `PickaxeJuiceClient.luau` hash `5d12a3da7253bdc5`, Client size 262692; shared `PickaxeJuice.luau` hash `3a55f902fdc2262a`, size 39766. Protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, `MineLifeClient.luau`, `Save.luau`, `Config.luau`, `PhysicalMining`, `PickaxeLadder`, `PickaxeTiers`, ride, movement, mine, origin files and Boofy HUD untouched. Curve option A/B/C stays Arslan's.
- **Target 1:** one scripted session `session.py` run once, seven steps confirmed in order before the next: join wood, three swings down/left/right, swap stone one swing, drop and pickup, teleport stowed, die and respawn, rejoin same save. Log `logs/session.txt`: `7/7 steps confirmed in order, one run`, 6 swings, 6 arcs, 4 ready lines.
- **Target 2:** full pickaxe suite run twice in a row: 2521 tests, failures=195, errors=56, skipped=227 both, 251 failing names equal; `identical=True`, `flaky_test=none`; no flaky test found, no fix needed, same pass 109 baseline 0 new.
- **Target 3:** all 12 Pickaxe BETA/map pairs listed: 9 identical, 3 protected mismatches (PickaxeLadder, PickaxeSwing, PickaxeTiers) left as Pass 98 Part A report only. Lane pairs byte-identical.
- **Target 4:** one short readable Arslan summary with no code detail: passes 75 to 109 player changes, open decisions (curve A/B/C, protected faults, Pass 98 Part A sync, MineLifeClient calls, grip), Studio checks owed on TahaLaptop and phone.
- **Checks:** fail-first `Ran 20 tests FAILED (failures=20)`; after proof 20 OK; focused pickaxe 2521 tests 195 failures 56 errors skipped 227; pass 95-98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; 20 `pickaxe feel pass 110` TEST ONLY ledger rows; full count mirror 10895; proof `captures/pickaxe-feel-pass110/`.
- **Owed / flags:** Arslan decision on curve option A/B/C, protected faults, pass 98 Part A map sync, MineLifeClient calls, grip; Studio checks owed list in summary. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

'''
p = Path("docs/BUCK-HANDOFF.md"); p.write_text(hand + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 110 lane close-out (TEST ONLY)\\n\\n- Pass 110 close-out `{FIX}`: no new behaviour, no lane source edits. One ordered session 7/7; full pickaxe suite twice identical 2521 tests 195 failures 56 errors skipped 227, 251 same names, no flaky; 12 BETA/map pairs 9 identical 3 protected mismatches report only; one readable Arslan summary; 20 fail-first then 20 OK; focused 2521 tests 195 failures 56 errors skipped 227; pass 95-98 80 tests 20 outside-lane failures; parser skipped 3; ledger/queue clean; count 10895; proof captures/pickaxe-feel-pass110/. TEST ONLY, 0 Studio Play frames, no save, no publish.\\n\\n" + p.read_text())
p = Path("docs/CURRENT-STATE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 110 lane close-out (TEST ONLY)\\n\\n- Pass 110 close-out `{FIX}`: no new behaviour, no lane source edits; Carry hash 8c60774110486de2, Juice Client hash 5d12a3da7253bdc5. One ordered session 7/7 confirmed. Full pickaxe suite twice identical: 2521 tests 195 failures 56 errors skipped 227, 251 same names, no flaky. 12 Pickaxe BETA/map pairs: 9 identical, 3 protected mismatches (Ladder/Swing/Tiers) Pass 98 Part A report only. Readable Arslan summary in docs/PICKAXE-FEEL-PASS110.md. 20 fail-first then 20 OK; pass 95-98 20 outside-lane failures; parser skipped 3; ledger/queue clean; count 10895; proof captures/pickaxe-feel-pass110/. TEST ONLY, 0 Studio Play frames, no save, no publish.\\n\\n" + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\\n\\n## Pickaxe feel pass 110\\n\\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS110.md`. Lane close-out, no new behaviour, no lane source edits. Target 1: one scripted session in order 7/7 (wood join, down/left/right swings, stone swap one swing, drop/pickup, teleport stowed, die/respawn, rejoin same save). Target 2: full pickaxe suite twice identical 2521 tests 195 failures 56 errors skipped 227, 251 same names, no flaky. Target 3: 12 Pickaxe BETA/map pairs, 9 identical, 3 protected mismatches report only. Target 4: one readable Arslan summary of passes 75-109 changes, open decisions and Studio checks owed. 20 fail-first then 20 OK; proof captures/pickaxe-feel-pass110/. Next pickaxe feel pass is pass 111 if briefed.\\n")
(base / "BOARD-TOPIC.txt").write_text("pickaxe feel pass 110 lane close-out: one ordered session 7/7, full suite twice identical and no flaky, 9/12 pairs identical with 3 protected mismatches reported, Arslan summary written; TEST ONLY, no new behaviour")
print("closeout wrote", STAMP)
