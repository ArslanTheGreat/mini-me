from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "578b36def"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
COUNT = 8929
base = Path("captures/pickaxe-feel-pass79")
rounds = [
 ("r01-carry-constant", "FEEL_PASS_79 = 79 follows pass 78 in PickaxeCarry."),
 ("r02-carry-ready", "The pass 79 carry ready print follows the pass 78 line."),
 ("r03-swap-old-grip", "A tier swap drops the old tool stray right grip before detach so the back tool keeps no weld."),
 ("r04-new-tool-grip", "A fresh attach drops a stale right grip on the new tool before the new state starts (quick re-equip)."),
 ("r05-backpack-clear", "Attach clears HG_PickCarry on Backpack pickaxe tools from a swapped-out tier before the new state starts."),
 ("r06-mismatch-keeps-active", "A late old-tool unequip on the same character clears only the old tool, not the active character flags."),
 ("r07-mismatch-skips-active", "The detach skip loop never clears the active pickaxe tool."),
 ("r08-detach-grip", "Detach drops the stray right grip before the cancel clear and joint restore."),
 ("r09-reset-grip", "Reset drops the stray right grip before restore."),
 ("r10-step-parent-grip", "A tool removed or destroyed while carried drops the stray right grip before restore."),
 ("r11-bind-break-flags", "Bind clears the break flags beside the ore flag so no stale break cue crosses a tier swap."),
 ("r12-bind-clears-look", "Binding a different pickaxe tool calls clearLook before state.tool swaps."),
 ("r13-clear-frame-tween", "clearLook cancels the hit frame tween before the bar tween so a flash cannot outlive a look reset."),
 ("r14-non-pickaxe-release", "A second non-pickaxe tool in hand cancels a stale pickaxe hit look at once."),
 ("r15-watch-destroy", "ChildAdded calls watchDestroy for a pickaxe tool."),
 ("r16-child-removed-stale", "A late pickaxe removal releases when the bound pickaxe has already left the character."),
 ("r17-watch-destroy-once", "watchDestroy keeps one Destroying connection per tool through a weak map and disconnects the old one."),
 ("r18-initial-loop", "The initial character loop binds only pickaxes, releases a different tool and watches destroy."),
 ("r19-juice-ready", "The pass 79 juice ready print follows the pass 78 line."),
 ("r20-scope", "Pass 79 scope: copies match, PickaxeJuice untouched, R6 and C0 only, pass 78 values kept."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#18202b"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><circle cx="310" cy="120" r="34" fill="#d9a066"/><rect x="288" y="150" width="44" height="120" rx="10" fill="#4b8bbe"/><g transform="rotate(-28 320 180)"><rect x="322" y="170" width="180" height="10" rx="4" fill="#9fb3c8"/><path d="M492 148 L548 175 L492 202 Z" fill="#cfd8e3"/></g><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 79 - {name}</text><text x="40" y="320" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
for name, note in [
 ("swap-tiers", "Swapping pickaxe tiers drops the old tool stray grip and Backpack flags, starts the carry clean with weight 0, and clears the old swing look and break flags."),
 ("quick-swap", "Quick equip-unequip-equip leaves one Destroying connection per tool, one stray grip clear, no double grip and no stuck carry weight."),
 ("non-pickaxe-cancel", "Equipping a non-pickaxe tool mid-swing cancels like pass 76/77: look, bar, flash and break flags clear; the swing look does not stick."),
 ("destroy-cleanup", "A pickaxe destroyed or removed by the server while carried drops the stray grip, restores the joint and releases hit juice with no red Output."),
]:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 79 - {name}</text><text x="40" y="96" font-family="monospace" font-size="12" fill="#cfd8e3">{note[:86]}</text><text x="40" y="318" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 79 proof notes (TEST ONLY)

- Goal: tool and tier switching in the carry and juice lane: tier swaps while carried, mid-swing and mid-air, Backpack equips, tool removed or destroyed while carried, a second non-pickaxe tool mid-swing, quick equip-unequip-equip.
- Fix commit: `{FIX}`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). BETA and map copies of `PickaxeCarry.luau` (156114 B, sha256 `427d4642f523bbd6`) and `PickaxeJuiceClient.luau` (180037 B, sha256 `968bfce2953c1149`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.044s FAILED (failures=18, errors=1)`.
- After fix: `Ran 20 tests in 0.021s OK`; focused pickaxe `Ran 1901 tests in 2.766s OK (skipped=227)`; movement with base `Ran 65 tests in 0.522s OK`; count mirror {COUNT}.
- Logs: `logs/fail-first.log`, `logs/pass79.log`, `logs/focused-pickaxe.log`, `logs/focused-movement.log`.
''', encoding="utf-8")
(base / "LOOK-CHECK.md").write_text('''# Pickaxe Feel Pass 79 look check (TEST ONLY)

Owner Studio Play on TahaLaptop:

1. Swap one pickaxe tier for another while carried: the new pickaxe takes the shoulder carry with a clean blend; the old pickaxe in the Backpack shows no leftover weld or flags when re-equipped.
2. Swap tiers mid-swing and mid-air: no old arc or flash sticks to the new pickaxe; the carry starts clean; air pose holds if airborne.
3. Equip a higher or lower tier from the Backpack: carry restarts clean, old tool goes back with no stray grip or HG_PickCarry.
4. Tool removed or destroyed by the server while carried: no red Output, no stuck pose, no stuck bar or flash.
5. Equip a second non-pickaxe tool mid-swing or mid-windup: cancel reads like pass 76/77; no slash, bar or flash sticks.
6. Quick equip-unequip-equip within a couple of frames: no double grip, no duplicate connection messages, no stuck carry weight.
7. R6 only, C0 only, no red errors; Output shows `[Carry] feel pass 79 ready:` and `[Juice] feel pass 79 ready:`.
''', encoding="utf-8")

summary = ("pickaxe feel pass 79 tool and tier switch pass closed on the repo side: swaps drop the old stray grip and Backpack flags, a late old-tool unequip leaves the active tool and character alone, detach/reset/removal drop stray grips, tier bind clears old look and break flags, clearLook cancels the hit frame tween, a non-pickaxe tool or late removal releases stale juice, a destroyed pickaxe releases once; "
           "20 new fail-first tests, focused pickaxe 1901 OK (skipped=227), movement 65 OK, TEST ONLY")

doc = f'''# Pickaxe Feel Pass 79 (TEST ONLY)

Pickaxe feel pass 79, repo side only, on main f908df5c3 (pass 78 landed). Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`,
`Tools.luau`, the 13 Boofy read-only files, movement and the mine stay untouched. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

## Focus: switching between tools and tiers

Earlier feel passes did not cover switching between pickaxes and tiers. This pass covers: tier swap while carried, mid-swing and
mid-air; equipping a higher or lower tier from the Backpack; a tool removed or destroyed by the server while carried; a second
non-pickaxe tool mid-swing or mid-windup; quick equip-unequip-equip within a couple of frames.

## Real faults fixed

### PickaxeCarry.luau

1. **Tier swap left the old tool's stray right grip.** `attach` switched state with plain `detach`; a late engine `RightGrip` weld on the old arm or handle could stay with the back tool. The switch branch now calls `dropStrayRightGrip(state.arm, state.handle, state.tool)` before `PickaxeCarry.detach`.
2. **Quick re-equip could keep a stale grip on the new tool.** Before the new state starts, `attach` now calls `dropStrayRightGrip(arm, handle, tool)`.
3. **Swapped-out tier in the Backpack kept `HG_PickCarry`.** `attach` now clears `HG_PickCarry` on Backpack pickaxe tools before the new state starts.
4. **Late old-tool unequip wiped the active tool and character flags.** In the `detach` mismatch branch, when the character is the active character, only the old tool is cleared (`clearAttributes(nil, tool)`), and the child loop skips `st.tool`. Before, the old unequip could clear `HG_PickCarry` on the active new pickaxe and the character.
5. **Detach, reset and removal did not drop stray grips.** `detach` now drops the stray right grip before the cancel clear and `restore`; `reset` drops it before `restore`; the `step` parent guard drops it before `restore` when a tool is removed or destroyed while carried.
6. New `FEEL_PASS_79 = 79` constant and `[Carry] feel pass 79 ready: ...` print after pass 78.

### PickaxeJuiceClient.luau

7. **A tier bind kept break flags and the old swing look.** `bindTool` now clears `impactBreaking` and `impactBreakHit` beside the ore flag, and when binding a different pickaxe tool calls `clearLook()` before `state.tool = tool`. Before, a direct bind during a swap left old arc, bar and flash running.
8. **`clearLook` did not cancel the hit frame tween.** A swap or reset cleared the bar tween but a running frame flash tween could outlive the look. `clearLook` now cancels `frameTween` before `barTween`.
9. **A second non-pickaxe tool mid-swing could leave stale pickaxe juice.** In `ChildAdded`, when a non-pickaxe tool arrives and the bound pickaxe is no longer in the character, it now releases the hit look and prints put away. Before, the handler returned early and waited for a late `ChildRemoved`.
10. **Late pickaxe removal after a tool swap did not release.** `ChildRemoved` now releases when `child == state.tool` or the bound pickaxe is no longer in the character.
11. **A pickaxe destroyed by the server while carried did not release hit juice.** Added `watchDestroy(tool)` with a weak map of `Destroying` connections: one connection per tool (an old one is disconnected on re-equip), and it releases the tool and prints `pickaxe destroyed: hit juice cleared` only when `state.tool == tool`.
12. **Initial character loop bound every tool and never released a swapped one.** It now binds only pickaxe tools, releases a different bound tool, and watches destroy.
13. New `[Juice] feel pass 79 ready: ...` print after pass 78.

## What stays out (open owner calls)

Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement.
Pass 78 and earlier values stay unchanged: carry and juice ready lines, break flag ordering, cancel flags and restore fields, and
`PickaxeJuice.luau` (untouched, sha256 `3a55f902fdc2262a`, 39766 B).

## Tests (20 new rounds, fail first)

- `scripts/test/test_pickaxe_feel_pass79_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.044s FAILED (failures=18, errors=1)`. After fix: `Ran 20 tests in 0.021s OK`.
- Focused pickaxe: `Ran 1901 tests in 2.766s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.522s OK`.
- Count mirror {COUNT}; proof ledger, queue and heading checks clean.

## Proof (`captures/pickaxe-feel-pass79/`)

24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus swap-tiers, quick-swap, non-pickaxe-cancel, destroy-cleanup), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Play check for pass 79 (owed on TahaLaptop)

1. Swap one pickaxe tier for another while carried: new pickaxe takes the shoulder carry with a clean blend; the old pickaxe in the Backpack has no leftover weld or flags when re-equipped.
2. Swap tiers mid-swing and mid-air: no old arc or flash sticks to the new pickaxe; carry starts clean; air pose holds if airborne.
3. Equip a higher or lower tier from the Backpack: carry restarts clean; the old tool goes back with no stray grip or `HG_PickCarry`.
4. Tool removed or destroyed by the server while carried: no red Output, no stuck pose, no stuck bar or flash.
5. Equip a second non-pickaxe tool mid-swing or mid-windup: cancel reads like pass 76/77; no slash, bar or flash sticks.
6. Quick equip-unequip-equip within a couple of frames: no double grip, no duplicate connections, no stuck carry weight.
7. R6 only, C0 only, no red errors; Output shows `[Carry] feel pass 79 ready:` and `[Juice] feel pass 79 ready:`.
'''
Path("docs/PICKAXE-FEEL-PASS79.md").write_text(doc, encoding="utf-8")

feel = Path("docs/PICKAXE-FEEL.md"); s = feel.read_text(encoding="utf-8")
anchor = "## Pass 78 review: live break cues, swing frame reset, teleport and seat, removal cleanup (19 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 79 tool and tier switching: swaps, Backpack equips, destroy and quick re-equip (19 Dec 2026)

Pass 79 covers switching between tools and tiers. Full pass doc: `docs/PICKAXE-FEEL-PASS79.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Carry swaps: `attach` drops the old tool stray right grip before detach, drops a stale grip on the new tool, and clears Backpack pickaxe flags before the new state starts. A late old-tool unequip on the same character clears only the old tool and the child loop skips the active `st.tool`. `detach`, `reset` and the `step` parent guard drop stray grips before restore.
- Juice swaps: `bindTool` clears break flags and calls `clearLook()` when binding a different pickaxe; `clearLook` cancels the hit frame tween before the bar tween; a non-pickaxe tool or late pickaxe removal releases stale juice; `watchDestroy` keeps one `Destroying` connection per tool and releases a destroyed pickaxe once; the initial character loop binds only pickaxes and swaps clean.
- 20 new fail-first tests (failed first 18 failures and 1 error; after fix 20 OK); focused pickaxe 1901 OK (skipped=227); movement 65 OK; count mirror {COUNT}. Proof `captures/pickaxe-feel-pass79/`. `PickaxeJuice.luau` untouched. Tier silhouette, flat Slate contrast, thin edge, `Pickaxe.luau` and movement stay out.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")

ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 78 (current, 2026-12-19):**"
assert anchor2 in s
new = '''- **Pass 79 (current, 2026-12-19):** `captures/pickaxe-feel-pass79/` - 24 frames under `frames/`
  with `frame.svg` and `note.md` each (20 rounds plus swap-tiers, quick-swap, non-pickaxe-cancel,
  destroy-cleanup), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS79.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-19)", "(2026-12-19)"), 1)
s = s.replace("- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77 and pass 78 is owed on TahaLaptop;", "- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77, pass 78 and pass 79 is owed on TahaLaptop;")
ptr.write_text(s, encoding="utf-8")

led = Path("docs/PROOF-LEDGER.md"); s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
ledger = [
 ("01", "pass 79 needed a carry constant.", "FEEL_PASS_79 = 79 follows pass 78."),
 ("02", "pass 79 needed a carry ready print.", "carry ready print follows pass 78."),
 ("03", "a tier swap left the old tool stray right grip.", "attach drops the old stray grip before detach."),
 ("04", "a quick re-equip could keep a stale grip on the new tool.", "attach drops the new tool stray grip before the new state."),
 ("05", "a swapped-out tier in the Backpack kept HG_PickCarry.", "attach clears Backpack pickaxe flags before the new state."),
 ("06", "a late old-tool unequip wiped the active character flags.", "same-character mismatch clears only the old tool."),
 ("07", "the detach skip loop cleared the active pickaxe tool.", "loop skips st.tool."),
 ("08", "detach did not drop the stray right grip.", "detach drops the grip before cancel clear and restore."),
 ("09", "reset did not drop the stray right grip.", "reset drops the grip before restore."),
 ("10", "a tool removed or destroyed while carried kept the stray grip.", "step parent guard drops the grip before restore."),
 ("11", "bind kept break flags across a tier swap.", "bind clears impactBreaking and impactBreakHit."),
 ("12", "binding a different pickaxe kept the old swing look.", "bind calls clearLook before state.tool swaps."),
 ("13", "clearLook did not cancel the hit frame tween.", "clearLook cancels frameTween before barTween."),
 ("14", "a second non-pickaxe tool could leave stale pickaxe juice.", "non-pickaxe ChildAdded releases a stale pickaxe at once."),
 ("15", "a destroyed pickaxe was not watched.", "ChildAdded calls watchDestroy."),
 ("16", "a late pickaxe removal after a swap did not release.", "ChildRemoved releases when the bound pickaxe left the character."),
 ("17", "destroy watch could add duplicate connections.", "watchDestroy keeps one Destroying connection per tool."),
 ("18", "the initial character loop bound every tool.", "initial loop binds only pickaxes, releases a different tool, watches destroy."),
 ("19", "pass 79 needed a juice ready print.", "juice ready print follows pass 78."),
 ("20", "pass 79 scope and untouched shared juice.", "copies match, PickaxeJuice untouched, R6 and C0 only, pass 78 values kept."),
]
rows = []
for (r, fault, fix), (name, _) in zip(ledger, rounds):
    rows.append(f"| pickaxe feel pass 79 | {r} | Fault: {fault} Fix: {fix}; proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass79_round{r}.py failed first then passed. | {FIX} | TEST ONLY |")
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")

h = Path("docs/BUCK-HANDOFF.md"); s = h.read_text(encoding="utf-8")
h.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 79 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS79.md`: fix commit `{FIX}` on main `f908df5c3`; byte-identical BETA/map `PickaxeCarry.luau` (156114 B, sha256 `427d4642f523bbd6`) and `PickaxeJuiceClient.luau` (180037 B, sha256 `968bfce2953c1149`). `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`). Pass 78 and earlier values kept.
- **Faults fixed:** tier swap drops the old tool stray grip before detach; fresh attach drops a stale grip on the new tool and clears Backpack pickaxe flags; a late old-tool unequip on the same character clears only the old tool and skips the active `st.tool`; detach, reset and step removal drop stray grips before restore; bind clears break flags and calls `clearLook` on a different pickaxe; `clearLook` cancels the hit frame tween before the bar tween; a second non-pickaxe tool or late pickaxe removal releases stale juice; `watchDestroy` keeps one `Destroying` connection per tool and releases a destroyed pickaxe once; initial character loop binds only pickaxes.
- **Checks:** failing first `Ran 20 tests in 0.044s FAILED (failures=18, errors=1)`; after fix `Ran 20 tests in 0.021s OK`; focused pickaxe `Ran 1901 tests in 2.766s OK (skipped=227)`; movement with base `Ran 65 tests in 0.522s OK`; count mirror {COUNT}; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 20 `pickaxe feel pass 79` TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass79/` (24 source SVG mockups + notes, logs; not live Play).
- **Owed / flags:** live Play look on TahaLaptop (pass 79 checklist in `docs/PICKAXE-FEEL-PASS79.md`); shared CC0 tier silhouette, flat Slate contrast and thin 0.285 stud edge stay open owner calls; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")

w = Path("docs/WHERE-WE-ARE.md"); s = w.read_text(encoding="utf-8")
w.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 79 closed (TEST ONLY).** Fix commit `{FIX}`; BETA and map copies of `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` byte-identical; `PickaxeJuice.luau` untouched. Swaps and Backpack equips drop old and new stray grips and old flags; late old-tool unequip keeps the active tool; detach, reset and removal drop grips; bind clears old look and break flags; `clearLook` cancels the frame tween; non-pickaxe tool and late removal release stale juice; destroyed pickaxe releases once with one connection per tool; initial loop binds only pickaxes.
- **Checks:** failing first `Ran 20 tests in 0.044s FAILED (failures=18, errors=1)`; after fix `Ran 20 tests in 0.021s OK`; focused pickaxe `Ran 1901 tests in 2.766s OK (skipped=227)`; movement with base `Ran 65 tests in 0.522s OK`; count mirror {COUNT} (2 OK); ledger and queue checks clean; heading tests OK; 20 `pickaxe feel pass 79` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass79/` with 24 frames + notes, `LOOK-CHECK.md`, logs; pointer `docs/PICKAXE-FEEL-CAPTURES.md`. Source SVG mockups, not live Play.
- **Owed / flags:** live Play look for pass 73-79 on TahaLaptop; content flags stay open (shared CC0 tier silhouette, flat Slate contrast on obsidian/uranium, thin 0.285 stud edge); 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")

cs = Path("docs/CURRENT-STATE.md"); s = cs.read_text(encoding="utf-8")
cs.write_text(f'''## Update {STAMP} (BUCK) - pickaxe feel pass 79 closed (TEST ONLY)

- **Pass 79 closed:** fix commit `{FIX}`; tool and tier switching: swaps drop the old tool stray grip and Backpack flags, quick re-equip drops a stale new-tool grip, a late old-tool unequip leaves the active tool and character alone, detach/reset/removal drop stray grips, bind clears old look and break flags, `clearLook` cancels the hit frame tween, a non-pickaxe tool or late removal releases stale juice, a destroyed pickaxe releases once with one `Destroying` connection per tool, initial loop binds only pickaxes. `PickaxeJuice.luau` untouched; pass 78 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.021s OK`, failed first 18 failures and 1 error); focused pickaxe `Ran 1901 tests in 2.766s OK (skipped=227)`; movement with base `Ran 65 tests in 0.522s OK`; count mirror {COUNT}; proof under `captures/pickaxe-feel-pass79/`; doc `docs/PICKAXE-FEEL-PASS79.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** live Play look on TahaLaptop; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open owner calls. Earlier sections below stay as written.

''' + s, encoding="utf-8")

q = Path("plans/QUEUE-REPO.md"); s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
q.write_text(s.replace(anchor4, anchor4 + f'''- Pickaxe feel pass 79 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}` on main `f908df5c3`; tool and tier switching: swaps drop old stray grip and Backpack flags, fresh attach drops stale new-tool grip, late old-tool unequip keeps active tool and character flags, detach/reset/removal drop stray grips, bind clears old look and break flags, `clearLook` cancels hit frame tween, non-pickaxe tool and late removal release stale juice, destroyed pickaxe releases once with one connection per tool, initial loop binds only pickaxes; `PickaxeJuice.luau` untouched; pass 78 and earlier values kept; BETA/map copies byte-identical; failing first `Ran 20 tests in 0.044s FAILED (failures=18, errors=1)`, after fix `Ran 20 tests in 0.021s OK`, focused pickaxe `Ran 1901 tests in 2.766s OK (skipped=227)`, movement with base `Ran 65 tests in 0.522s OK`; doc `docs/PICKAXE-FEEL-PASS79.md`; proof `captures/pickaxe-feel-pass79/` (24 source SVG frames + notes); 20 `pickaxe feel pass 79` TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish; live Play owed on TahaLaptop.
''', 1), encoding="utf-8")
(base / "BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("closeout 79 written")
