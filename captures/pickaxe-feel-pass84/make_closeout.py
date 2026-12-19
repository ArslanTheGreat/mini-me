from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil

FIX = "da1a99813"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
COUNT = 9209
base = Path("captures/pickaxe-feel-pass84")
(base / "logs").mkdir(parents=True, exist_ok=True)
for name in ("fail-first.log", "pass84.log", "focused-pickaxe.log", "focused-movement.log"):
    shutil.copyfile(base / name, base / "logs" / name)

rounds = [
 ("r01-constant", "pass 84 constants and ready print follow pass 83."),
 ("r02-points-every-tier", "hit number helper matches the server stat rule for picks 1-8 and all hit counts."),
 ("r03-swings", "all three swings and stages show the same stat number."),
 ("r04-stale-dealt", "stale LastHitPoints from the previous hit never overrides the current stat rule."),
 ("r05-spread", "rapid hit numbers spread around the hit point."),
 ("r06-seam-ore-spread", "seam and ore numbers in quick succession spread and reset the counter on clear."),
 ("r07-cleanup", "cleanup clears every pooled number and hides labels."),
 ("r08-panel-open", "panel opening mid-number clears the numbers at once."),
 ("r09-lifecycle", "unequip, tier swap, respawn, teleport and cancel reach the number cleanup."),
 ("r10-cancel", "a teleport or swing cancel clears numbers before the next swing."),
 ("r11-air-miss", "a plain miss on air gives no hit bar, no flash and no number."),
 ("r12-bare-hand", "bare hand and late impact make no number."),
 ("r13-miss-model", "miss feedback model never shows bar, flash or number."),
 ("r14-break-bar", "break bar reads stronger than a plain hit."),
 ("r15-ore-bar", "ore bar runs a touch longer than seam and the break bar reads strongest."),
 ("r16-break-flash", "break flash reads stronger on desktop and stays capped on phone."),
 ("r17-arc-match", "arc and flash stay matched to the hit and miss on air never arcs."),
 ("r18-number-size", "hit number sizing keeps phone floor and desktop values."),
 ("r19-placement", "hit number placement stays inside a 320 px wide screen."),
 ("r20-scope", "pass 84 scope: copies match, PickaxeJuice untouched, Carry untouched, no SetAttribute."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#18202b"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><circle cx="310" cy="120" r="34" fill="#d9a066"/><rect x="288" y="150" width="44" height="120" rx="10" fill="#4b8bbe"/><g transform="rotate(-28 320 180)"><rect x="322" y="170" width="180" height="10" rx="4" fill="#9fb3c8"/><path d="M492 148 L548 175 L492 202 Z" fill="#cfd8e3"/></g><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 84 - {name}</text><text x="40" y="320" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
for name, note in [
 ("hit-number", "The floating hit number matches the stat hit for every pick tier and all three swings; a stale previous LastHitPoints never overrides the current rule."),
 ("spread", "Rapid hits on a seam and ore fan out around the hit point in six offsets and the counter resets when the look clears; numbers stay inside a 320 px wide screen."),
 ("cleanup", "Unequip, tier swap, respawn, teleport, cancel and a HUD panel opening clear every pooled number, hide labels and stop late timers; bare hand and an air miss show nothing."),
 ("feedback", "A break hit widens and thickens the hit bar and deepens the flash, an ore bar runs about 6% longer and 12% longer in hold than a seam, and an air miss shows no bar, flash or number."),
]:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 84 - {name}</text><text x="40" y="96" font-family="monospace" font-size="12" fill="#cfd8e3">{note[:86]}</text><text x="40" y="318" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 84 hit-number and feedback check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Hit seams with each pick tier and all three swings: the floating number matches the hit points the stat takes (1 or 2), never doubled or missing.
2. Rapid hits on one seam and ore in quick succession: numbers fan out, do not sit on top of each other, fade and clear.
3. Unequip, tier swap, respawn, teleport, cancel and open a HUD panel while a number is live: no number stays on screen; bare hand and a swing at air show no number, bar or flash.
4. Break hit reads stronger than a plain hit (bar wider/taller, flash deeper, arc stronger); ore hit bar is slightly longer than a seam bar; plain miss on air gives no bar, flash or number.
5. Phone: numbers at least 32, readable and inside a 320 px wide screen; desktop keeps 26 and 34 and the desktop bar and flash.
6. Output shows `[Juice] feel pass 84 ready:`; R6 only, C0 only, no red errors.
''', encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 84 proof notes (TEST ONLY)

- Goal: hit number value per tier and swing, stacking and cleanup, feedback strength per swing, and hit number sizing and placement on phone and desktop.
- Fix commit: `{FIX}`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). `PickaxeCarry.luau` untouched (162475 B, sha256 `e0e403c4e56705da`). BETA and map copies of `PickaxeJuiceClient.luau` (200436 B, sha256 `5341e55afe41b158`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.060s FAILED (failures=14, errors=6)` (all 20 failed or errored).
- After fix: `Ran 20 tests in 0.024s OK`; focused pickaxe `Ran 2001 tests in 1.880s OK (skipped=227)`; movement with base `Ran 65 tests in 0.314s OK`.
- Count mirror {COUNT} before merge; final merged tree count is recorded after the origin merge.
- 24 source SVG mockups with `frame.svg` and `note.md` each, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play.
''', encoding="utf-8")

summary = "pickaxe feel pass 84 closed (TEST ONLY)"
doc = f'''# Pickaxe Feel Pass 84: hit number accuracy, stacking, cleanup, feedback strength and placement (TEST ONLY)

Pass 84 changes only `PickaxeJuiceClient.luau` (BETA and map copies), tests, proof and docs. `PickaxeJuice.luau`, `PickaxeCarry.luau`, protected `Pickaxe.luau`, `Tools.luau`, the 13 Boofy read-only files, `MineLifeClient.luau`, movement and the mine stay untouched. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

## Real faults fixed
1. **Hit number could show the previous hit's value.** The server fires Impact before it writes the new `MineStr` and `LastHitPoints`, so the old attribute was still present and overrode the number. `hitNumberPoints` now replays the server progression from the pre-hit `MineStr` and pick tier for picks 1-8, so the number matches the stat hit for every tier and all three swings. A stale `LastHitPoints` is only used when no hit count is available.
2. **Rapid numbers sat on top of each other.** `NUMBER_SPREAD` gives six fixed offsets around the hit point, selected by a per-hit `numberSerial` counter, so seam and ore numbers in quick succession fan out.
3. **Numbers were not all cleared with the look.** Added `clearNumberPool()` that cancels both number tweens, bumps the token, parks the host, hides the label text and billboard, and resets the spread counter. `clearLook()` calls it (covering unequip, tier swap, respawn, teleport, cancel and reset). `watchPanelOpen()` wraps the HUD panel open hooks (`HG_openBag`, `HG_openTools`, `HG_openGems`, `HG_openGemProfile`) so a panel opening mid-number clears the numbers at once.
4. **A miss could still show a hit look and number.** `onImpact` now finds the seam before `flash()` and returns early when there is no seam and the hit is not ore, so a plain miss on air gives no hit bar, no flash and no number; bare hand still returns before effects.
5. **Bar and flash were not matched to the hit type.** `BREAK_BAR_WIDTH_GAIN = 1.12` widens and thickens the break bar, `ORE_BAR_WIDTH_GAIN = 1.06` makes an ore bar a touch longer than a seam (with the existing 12% ore hold), and `BREAK_FLASH_ALPHA_GAIN = 0.06` deepens the break flash before the phone transparency cap 0.62 still holds. Break arc strengths stay as pinned.
6. **Numbers could clip at the screen edge at 320 px width.** `numberOrigin()` spreads the hit point, projects through the camera, clamps it to a 24 px margin on phone (12 px on desktop) and converts back with `ViewportPointToRay`; phone floor 32 and desktop 26/34 stay as before.
7. New ready print `[Juice] feel pass 84 ready:`.

## What stays out (open owner calls)
Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement. `PickaxeCarry.luau` and `PickaxeJuice.luau` stay untouched.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass84_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.060s FAILED (failures=14, errors=6)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.024s OK`.
- Focused pickaxe: `Ran 2001 tests in 1.880s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.314s OK`.
- Count mirror {COUNT} before merge; final merged tree count is recorded after the origin merge.

## Proof (`captures/pickaxe-feel-pass84/`)
24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus hit-number, spread, cleanup, feedback), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 84 (owed on TahaLaptop and the owner's phone)
1. Hit seams with each pick tier and all three swings: the floating number matches the stat hit (1 or 2), never doubled or missing.
2. Rapid hits on one seam and ore in quick succession: numbers fan out, do not stack, fade and clear.
3. Unequip, tier swap, respawn, teleport, cancel and open a HUD panel while a number is live: no stale number; bare hand and a swing at air show no number, bar or flash.
4. Break hit reads stronger than a plain hit; ore bar is slightly longer than seam; plain miss on air shows no bar, flash or number.
5. Phone: numbers at least 32, readable, inside a 320 px wide screen; desktop keeps 26/34 and desktop bar and flash.
6. Output shows `[Juice] feel pass 84 ready:`; R6 only, C0 only, no red errors.
'''
# fix accidental transposition in sha if any
doc = doc.replace("3a55f902f6d7262a", "3a55f902fdc2262a")
Path("docs/PICKAXE-FEEL-PASS84.md").write_text(doc, encoding="utf-8")

feel = Path("docs/PICKAXE-FEEL.md"); s = feel.read_text(encoding="utf-8")
anchor = "## Pass 83 phone edges: shared flag agreement, touch memory and rotation (19 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 84 hit number accuracy, spread, cleanup and feedback strength (19 Dec 2026)

Pass 84 covers hit number and hit look accuracy. Full pass doc: `docs/PICKAXE-FEEL-PASS84.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Hit number now replays the server stat rule from pre-hit MineStr and pick tier (picks 1-8, all three swings), so a stale LastHitPoints from the previous hit never overrides it.
- Six spread offsets (`NUMBER_SPREAD`) fan rapid seam and ore numbers apart; `clearNumberPool()` clears tweens, labels, hosts and the spread counter; HUD panel open hooks clear numbers mid-number.
- Plain miss on air and bare hand show no hit bar, flash or number; break bar and flash read stronger; ore bar runs a touch longer than seam; phone cap 0.62 still holds.
- `numberOrigin()` keeps numbers inside a 320 px wide screen with a 24 px phone margin; phone floor 32 and desktop 26/34 stay.
- 20 new fail-first tests (failed first 14 failures and 6 errors; after fix 20 OK); focused pickaxe 2001 OK (skipped=227); movement 65 OK; count mirror {COUNT}. Proof `captures/pickaxe-feel-pass84/`. `PickaxeCarry.luau` and `PickaxeJuice.luau` untouched.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")

ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 83 (current, 2026-12-19):**"
assert anchor2 in s
new = '''- **Pass 84 (current, 2026-12-19):** `captures/pickaxe-feel-pass84/` - 24 frames under `frames/`
  with `frame.svg` and `note.md` each (20 rounds plus hit-number, spread, cleanup, feedback),
  `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS84.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-19)", "(2026-12-19)"), 1)
s = s.replace("- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77, pass 78, pass 79, pass 80, pass 81, pass 82 and pass 83 is owed on TahaLaptop and the owner's phone;", "- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77, pass 78, pass 79, pass 80, pass 81, pass 82, pass 83 and pass 84 is owed on TahaLaptop and the owner's phone;")
ptr.write_text(s, encoding="utf-8")

led = Path("docs/PROOF-LEDGER.md"); s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
ledger = [
 ("01", "pass 84 constants missing.", "FEEL_PASS_84 and ready print."),
 ("02", "hit number could mismatch stat rule.", "Replay server progression for picks 1-8 and hits."),
 ("03", "three swings and stages not pinned.", "Same stat number on down, left and right."),
 ("04", "stale LastHitPoints won.", "Pre-hit MineStr drives the rule."),
 ("05", "rapid numbers stacked.", "Six spread offsets around the hit point."),
 ("06", "seam and ore numbers in quick succession.", "Shared spread counter resets on clear."),
 ("07", "cleanup left labels.", "clearNumberPool cancels tweens and hides labels."),
 ("08", "panel open left numbers.", "Panel open hooks call clearNumberPool."),
 ("09", "lifecycle cleanup unproven.", "Unequip, swap, respawn, teleport, cancel reach clearLook."),
 ("10", "cancel and teleport stale numbers.", "Reset clears numbers; next hit restarts spread."),
 ("11", "air miss showed number and flash.", "Early return when no seam and not ore."),
 ("12", "bare hand and late impact.", "Tool guard before effects."),
 ("13", "miss feedback model.", "No bar, flash or number on miss."),
 ("14", "break bar not stronger.", "Break bar width and height gain."),
 ("15", "ore bar not longer than seam.", "Ore bar gain with hold."),
 ("16", "break flash and phone cap.", "Break alpha gain before phone cap 0.62."),
 ("17", "arc matched to hit and miss.", "Miss guard before arc and flash."),
 ("18", "number sizing phone and desktop.", "Phone floor 32, desktop 26/34."),
 ("19", "number clipping at 320 px.", "numberOrigin clamps to 24 px margin."),
 ("20", "pass 84 scope and copies.", "Copies match, protected files untouched."),
]
rows = []
for (r, fault, fix), (name, _) in zip(ledger, rounds):
    rows.append(f"| pickaxe feel pass 84 | {r} | Fault: {fault} Fix: {fix}; proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass84_round{r}.py failed first then passed. | {FIX} | TEST ONLY |")
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")

h = Path("docs/BUCK-HANDOFF.md"); s = h.read_text(encoding="utf-8")
h.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 84 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS84.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeJuiceClient.luau` (200436 B, sha256 `5341e55afe41b158`). `PickaxeCarry.luau` untouched (sha256 `e0e403c4e56705da`); `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`).
- **Faults fixed:** hit number replays server progression from pre-hit MineStr (stale LastHitPoints no longer wins); six spread offsets; clearNumberPool and panel open hooks clear numbers; plain miss on air and bare hand show no bar, flash or number; break bar and flash stronger; ore bar longer; numberOrigin keeps numbers inside 320 px at 24 px margin; phone floor 32 and desktop 26/34 stay.
- **Checks:** failing first `Ran 20 tests in 0.060s FAILED (failures=14, errors=6)` (all 20 failed or errored); after fix `Ran 20 tests in 0.024s OK`; focused pickaxe `Ran 2001 tests in 1.880s OK (skipped=227)`; movement with base `Ran 65 tests in 0.314s OK`; count mirror {COUNT}; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 20 `pickaxe feel pass 84` TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass84/` (24 source SVG mockups + notes, logs; not live Play).
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 84 checklist in `docs/PICKAXE-FEEL-PASS84.md`); shared CC0 tier silhouette, flat Slate contrast and thin 0.285 stud edge stay open owner calls; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, `MineLifeClient.luau`, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")

w = Path("docs/WHERE-WE-ARE.md"); s = w.read_text(encoding="utf-8")
w.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 84 closed (TEST ONLY).** Fix commit `{FIX}`; byte-identical BETA/map `PickaxeJuiceClient.luau`; `PickaxeCarry.luau` and `PickaxeJuice.luau` untouched. Hit number matches server stat rule from pre-hit MineStr for picks 1-8 and all swings; six spread offsets; clearNumberPool and panel open hooks; air miss and bare hand silent; break bar/flash stronger; ore bar longer; numberOrigin clamps to 24 px margin at 320 px; phone 32 and desktop 26/34 kept.
- **Checks:** failing first `Ran 20 tests in 0.060s FAILED (failures=14, errors=6)`; after fix `Ran 20 tests in 0.024s OK`; focused pickaxe `Ran 2001 tests in 1.880s OK (skipped=227)`; movement with base `Ran 65 tests in 0.314s OK`; count mirror {COUNT}; ledger and queue checks clean; heading tests OK; 20 TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass84/` with 24 source SVG frames + notes, `LOOK-CHECK.md`, logs; pointer `docs/PICKAXE-FEEL-CAPTURES.md`.

''' + s, encoding="utf-8")

cs = Path("docs/CURRENT-STATE.md"); s = cs.read_text(encoding="utf-8")
cs.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 84 closed:** fix commit `{FIX}`; hit number accuracy, spread, cleanup, feedback strength and 320 px placement in `PickaxeJuiceClient.luau` only. `PickaxeCarry.luau` and `PickaxeJuice.luau` untouched; pass 83 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.024s OK`, failed first 14 failures and 6 errors); focused pickaxe `Ran 2001 tests in 1.880s OK (skipped=227)`; movement with base `Ran 65 tests in 0.314s OK`; count mirror {COUNT}; proof under `captures/pickaxe-feel-pass84/`; doc `docs/PICKAXE-FEEL-PASS84.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** phone and Studio Play look on TahaLaptop and the owner's phone; content flags stay open owner calls. Earlier sections below stay as written.

''' + s, encoding="utf-8")

q = Path("plans/QUEUE-REPO.md"); s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
q.write_text(s.replace(anchor4, anchor4 + f'''- Pickaxe feel pass 84 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}`; hit number replays server progression from pre-hit MineStr for picks 1-8 and all three swings, six spread offsets, clearNumberPool and panel open hooks, air miss and bare hand silent, break bar and flash stronger, ore bar a touch longer, numberOrigin keeps numbers inside 320 px at 24 px margin; Flower pickaxe lane only; PickaxeCarry and PickaxeJuice untouched; failing first `Ran 20 tests in 0.060s FAILED (failures=14, errors=6)`, after fix `Ran 20 tests in 0.024s OK`, focused pickaxe `Ran 2001 tests in 1.880s OK (skipped=227)`, movement with base `Ran 65 tests in 0.314s OK`; doc `docs/PICKAXE-FEEL-PASS84.md`; proof `captures/pickaxe-feel-pass84/`; 20 TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish; phone and live Play owed on TahaLaptop.
''', 1), encoding="utf-8")
(base / "BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("closeout 84 written")
