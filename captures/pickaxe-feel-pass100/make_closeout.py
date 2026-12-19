from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil

FIX = "d01c23a00"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass100")
(base / "logs").mkdir(parents=True, exist_ok=True)
for src, dst in (("fail-first.log", "fail-first.log"), ("pass100.log", "pass.log"), ("focused-pickaxe.log", "focused.log"), ("pass95-98.log", "pass-prev.log"), ("parse.log", "parse.log")):
    p = base / "logs" / src
    if p.exists() and p.resolve() != (base / "logs" / dst).resolve():
        shutil.copyfile(p, base / "logs" / dst)

rounds = [
 ("r01-target1-pattern", "Target 1: lane reset signal stands; three-swing pattern reset is outside lane in protected MineLifeClient with no HG_PickSwingReset listener, reported only."),
 ("r02-carry-marker", "Carry pass 100 marker and ready print follow pass 99 and name third-beat abort, drop/pickup cleanup and tier geometry refresh."),
 ("r03-juice-marker", "Juice pass 100 marker and ready print follow pass 99 and name third-beat arc and sound clear plus head point tier sync."),
 ("r04-third-helper", "Carry thirdBeatActive reads combo or swing stage three only with active phase or live swing."),
 ("r05-swap-abort", "Carry noteTierChange detects third beat, sets swapAbort and restores the carry arm clean."),
 ("r06-geometry", "Carry tier swap calls resolve at once so grip, handle, shoulder and rest C0 use the held tier."),
 ("r07-pose-clear", "Carry tier swap zeroes blended lift, back, side, dip, pull, head lift, head back and bend fields."),
 ("r08-abort-hold", "Carry step keeps swapAbort while the old third beat runs and clears it after phase idle and swing end."),
 ("r09-abort-rest", "Carry step abort forces rest target, stage one and no live swing lean or drop."),
 ("r10-juice-swap", "Juice applyTierNow clears arc clock, swing timing, impact tier and look on the swap beat."),
 ("r11-juice-sound", "Delayed layer, tail and break sounds keep tool parent and tier epoch guards after a third-beat swap."),
 ("r12-head-sync", "Juice pickaxeHeadPoint syncs tier in hand before reading character and handle head point."),
 ("r13-same-attach", "Same tool attach calls noteTierChange which refreshes geometry on each repeated swap."),
 ("r14-fresh-abort", "Fresh attach seeds swapAbort only on an active third beat and writes one reset."),
 ("r15-removed-watch", "Attach watches character ChildRemoved for instant drop detach of the current state."),
 ("r16-unequip-watch", "Attach watches tool Unequipped for instant detach of the current state."),
 ("r17-watch-cleanup", "Drop and unequip watchers disconnect on detach, reset and dropDiedConn."),
 ("r18-ghost", "Drop and pickup inside one swing detaches old state before fresh attach; no ghost carry state."),
 ("r19-twice", "Rapid higher and back swaps inside one second refresh tier key, pose and head point every time."),
 ("r20-guards", "Lane guards hold: no Juice SetAttribute, no protected edits, parity lane copies match, hash pin matches."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="160" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">third beat swap</text><rect x="245" y="75" width="160" height="40" rx="8" fill="#4b5563"/><text x="265" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">drop + pickup</text><rect x="425" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="445" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">tier twice / 1s</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">abort clean, one carry state, head follows held tier with no lag</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 100 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 100 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Tier swap on the third swing beat (right): the swing aborts or finishes clean with no stuck lean, no leftover arc and no head in a stale spot.
2. Drop the pickaxe and pick it up again inside the same swing: one tool in hand, one carry state, no ghost swing.
3. Swap to a higher tier and back within one second, twice in a row: the pick head follows the held tier every time with no lag and no snap to the old spot.
4. Tier swap and rejoin: next swing starts down again. Source check shows the protected `MineLifeClient` pattern has no `HG_PickSwingReset` listener; owner check in Studio is needed and a fix is outside the lane.
5. Check output: `[Carry] feel pass 100 ready:` and `[Juice] feel pass 100 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''', encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 100 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: target 1 three-swing pattern reset after tier swap and rejoin, target 2 tier swap during the third beat, target 3 drop and pickup inside one swing, target 4 pick head position on rapid higher and back tier swaps twice inside one second. Pass 98 Part A parity report stands and no origin file or map copy outside the lane was touched.

## Target 1
Outside-lane fault in protected `MineLifeClient.luau`: the three-swing pattern (`down, left, right`) is a local `pattern` reset by `PickaxeClip.patternReset` on Tool.Equipped, Tool.Unequipped, CharacterAdded, death and a 1.0 s pause. `MineLifeClient` never reads `HG_PickSwingReset`; Carry writes it once on tier swap and reset, so an in-place tier swap that does not re-equip the Tool can leave the next swing on left or right. Cannot fix in lane; reported in doc. A fix needs a `MineLifeClient` listener on `HG_PickSwingReset` calling `PickaxeClip.patternReset(pattern)` and `publishPattern(0, "idle", false)`.

## Fixes in lane
1. Target 2: Carry `thirdBeatActive` detects stage 3 with active phase or live swing; `noteTierChange` sets `st.swapAbort` and `restore(st)`; `step` holds rest target and stage one while `swapAbort` is set, clears after the old beat ends, and clears all blended pose fields. Juice keeps clearLook arc, timing, impact and sound epoch cleanup.
2. Target 3: Carry `attach` connects `character.ChildRemoved` (`st.removedConn`) and `tool.Unequipped` (`st.unequipConn`) to synchronous `detach`; both disconnect in `dropDiedConn`, `detach` and `reset`. Fresh pickup detaches old state first, so no second carry state or ghost swing.
3. Target 4: `noteTierChange` calls `resolve(st)` immediately for current grip, handle, shoulder and `restC0` and zeroes pose fields so head follows each swap; Juice `pickaxeHeadPoint` calls `syncTierNow()` before reading the head spot.
4. Carry hash pins refreshed to `f82d25204d05df23` in pass 85 to 91 and pass 99 round 20.

## Outside-lane findings (reported only)
- Target 1 pattern reset needs protected `MineLifeClient.luau` listener as above.
- Target 3 duplicate Tool retirement belongs to server `ToolOwn.luau`; any server duplicate copy in hand is outside lane.
- Pass 98 Part A stands: 37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Decision stays with Arslan and Boofy.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's 13 HUD files and `SAVE-LOCK.md` untouched.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.063s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.059s OK`.
- Focused pickaxe: `Ran 2321 tests in 5.367s FAILED (failures=195, errors=56, skipped=227)`; same total 251 baseline failures and errors as pass 99, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.315s FAILED (failures=20)`; all 20 are pass 95 outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.002s OK (skipped=3)` (no Luau parser binary).
''', encoding="utf-8")

p = Path("docs/PICKAXE-FEEL-PASS100.md")
s = p.read_text()
close = f'''## Close-out ({STAMP})

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.063s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.059s OK`.
- Focused pickaxe: `Ran 2321 tests in 5.367s FAILED (failures=195, errors=56, skipped=227)`; same total 251 baseline failures and errors as pass 99, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.315s FAILED (failures=20)`; all 20 are pass 95 outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.002s OK (skipped=3)` (no Luau parser binary).

### Proof (`captures/pickaxe-feel-pass100/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 100 (owed on TahaLaptop and the owner's phone)
1. Third-beat tier swap: clean abort or finish, no stuck lean, leftover arc or stale head.
2. Drop and pickup in one swing: one tool, one carry state, no ghost swing.
3. Higher and back tier swap inside one second, twice: head follows the held tier with no lag or snap.
4. Tier swap and rejoin: next swing starts down (target 1 needs protected `MineLifeClient` fix to fully pass).
5. Ready prints: `[Carry] feel pass 100 ready:` and `[Juice] feel pass 100 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

'''
marker = "## Pass 100 summary"
i = s.index(marker)
p.write_text(s[:i] + close + s[i:], encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head = s[:i0]
rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 100 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass100_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\n\n## Pass 100 milestone: third-beat swap, drop and pickup, rapid tier head and pattern reset finding (19 Dec 2026)\n\nPass 100 is the milestone pass. Target 2: Carry aborts a third-beat tier swap clean via `swapAbort` and zero pose fields, and Juice clears arc, timing and delayed sound. Target 3: Carry watches character ChildRemoved and tool Unequipped to detach at once, so drop and pickup inside one swing leaves no second carry state or ghost swing. Target 4: Carry resolves grip, handle, shoulder and rest C0 on every tier change and zeroes pose; Juice pickaxeHeadPoint syncs tier in hand first. Target 1: lane reset signal stands, but the three-swing pattern reset lives in protected `MineLifeClient.luau` with no `HG_PickSwingReset` listener; reported as outside-lane fault, not edited. Pass 98 Part A parity report stands. Full doc `docs/PICKAXE-FEEL-PASS100.md` ends with the Pass 100 summary. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n")

p = Path("docs/PICKAXE-FEEL-CAPTURES.md")
s = p.read_text()
s = s.replace("- **Pass 99 (current, 2026-12-19):**", "- **Pass 99, 2026-12-19:**")
marker = "- **Pass 99, 2026-12-19:**"
new = "- **Pass 100 (current, 2026-12-19):** `captures/pickaxe-feel-pass100/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS100.md`.\n"
s = s.replace(marker, new + marker, 1)
p.write_text(s)

hand = f'''## Update {STAMP} (BUCK) - pickaxe feel pass 100 milestone closed (TEST ONLY)

- **Pass 100 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS100.md` ends with the milestone Pass 100 summary; fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`; carry hash `f82d25204d05df23`. Protected pickaxe, HUD, tool owner, ride, Save, movement, mine, origin files and `SAVE-LOCK.md` untouched. Pass 98 Part A parity report stands.
- **Target 1:** outside-lane fault reported only. Lane writes `HG_PickSwingReset` on tier change and reset, but protected `MineLifeClient.luau` owns the three-stage pattern and never reads `HG_PickSwingReset`; a fix needs a listener there calling `PickaxeClip.patternReset(pattern)` and `publishPattern(0, "idle", false)`.
- **Target 2:** Carry `thirdBeatActive` plus `swapAbort` and `restore` abort a third-beat tier swap clean, zero all pose fields and force rest target stage one until the beat ends; Juice `applyTierNow` clears arc, timing, impact and delayed sound guards.
- **Target 3:** Carry `attach` watches character ChildRemoved and tool Unequipped to detach at once; watchers close on detach, reset and dropDiedConn. No second carry state or ghost swing. Server duplicate Tool copy stays with `ToolOwn`.
- **Target 4:** Carry `noteTierChange` resolves grip, handle, shoulder and rest C0 on every tier change and zeroes pose offsets; Juice `pickaxeHeadPoint` syncs tier in hand before the head read.
- **Checks:** fail-first `Ran 20 tests in 0.063s FAILED (failures=20)`; after fix `Ran 20 tests in 0.059s OK`; focused pickaxe 2321 tests 195 failures 56 errors skipped 227 (same total 251 baseline, 0 new); pass 95/96/97/98 80 tests 20 failures all outside-lane PhysicalMining parity; parser skipped 3; 20 `pickaxe feel pass 100` TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass100/`.
- **Owed / flags:** phone and TahaLaptop Studio Play check of pass 100 items 1-5; owner decision on protected `MineLifeClient` pattern reset listener; owner and Boofy decide pass 98 Part A map sync and old pins; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.\n\n'''
p = Path("docs/BUCK-HANDOFF.md")
p.write_text(hand + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 100 milestone closed (TEST ONLY)\n\n- Pass 100 fix `{FIX}`: Target 2 third-beat swap abort in Carry; Target 3 drop/pickup watchers detach old state at once; Target 4 tier geometry resolve plus Juice head point sync. Target 1 pattern reset is outside-lane in protected `MineLifeClient` and reported. Pass 98 Part A report stands. Fail-first 20 then 20 OK; focused pickaxe 2321 tests 195 failures 56 errors skipped 227 same total 251 baseline, 0 new; pass 95/96/97/98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; proof captures/pickaxe-feel-pass100/; doc ends with Pass 100 summary. TEST ONLY, 0 Studio Play frames, no save, no publish; owed phone and TahaLaptop check.\n\n" + p.read_text())
p = Path("docs/CURRENT-STATE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 100 milestone closed (TEST ONLY)\n\n- Pass 100 fix `{FIX}`: Carry third-beat swap abort and pose clear, ChildRemoved/Unequipped drop watchers, immediate tier geometry refresh; Juice head point tier sync. Target 1 pattern reset reported outside lane (`MineLifeClient` ignores `HG_PickSwingReset`). Pass 98 Part A report stands. 20 fail-first then 20 OK; focused pickaxe 2321 tests 195 failures 56 errors skipped 227 (same total 251 baseline, 0 new); pass 95/96/97/98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; proof captures/pickaxe-feel-pass100/. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\n\n## Pickaxe feel pass 100 milestone\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS100.md` ends with Pass 100 summary. Target 1: pattern reset outside lane in protected `MineLifeClient` (no `HG_PickSwingReset` listener), reported. Target 2: Carry third-beat swap abort clean. Target 3: Carry removal and unequip watchers detach at once. Target 4: Carry tier geometry resolve and Juice head point tier sync. 20 fail-first then 20 OK; focused pickaxe 2321 tests 195 failures 56 errors skipped 227 same total 251 baseline, 0 new; pass 95/96/97/98 20 outside-lane PhysicalMining failures; proof captures/pickaxe-feel-pass100/. Next pickaxe feel pass is pass 101 if briefed.\n")
(base / "BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 100 milestone closed: third-beat swap abort, drop/pickup watchers, rapid tier head geometry; target 1 pattern reset outside lane in MineLifeClient reported; TEST ONLY")
print("closeout wrote", STAMP)
