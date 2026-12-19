from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "46180166d"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
COUNT = 8909
base = Path("captures/pickaxe-feel-pass78")
rounds = [
 ("r01-teleport-clears", "A teleport over TELEPORT_DIST clears fallSpeed, air, wasAir, land, landHold, landBoost and shoulderWake so arrival has no slam burst."),
 ("r02-seated-clears", "A Seated Humanoid state clears airborne, wasAir and fallSpeed so sitting down mid-air is not a landing."),
 ("r03-disabled-detach", "A tool that becomes Enabled false detaches the carry clean: restore, clearAttributes, dropDiedConn, state nil."),
 ("r04-disabled-stray-grip", "The disabled-tool detach drops the stray right grip before restore."),
 ("r05-restore-clears", "restore(st) clears wasSwinging, shoulderWake and returnHold in every path before joint and shoulder restore."),
 ("r06-reset-backpack", "reset() also clears HG_PickCarry on an unequipped pickaxe left in the Backpack."),
 ("r07-carry-ready", "FEEL_PASS_78 78 and the pass 78 carry ready print follow the pass 77 line."),
 ("r08-break-flag-slash", "The break flag is raised again for the slash so break slash cues run, then lowered after the slash."),
 ("r09-break-flag-frame", "The break flag is raised for impactFrameFlash so break frame hold 1.15 runs, then lowered; ore flag still clears after the frame."),
 ("r10-swing-frame-reset", "A new swing frame (0 or lower than the last) resets swingSlashDone so rapid clicks get a fresh swing-start slash."),
 ("r11-last-swing-frame", "clearLook and releaseTool forget lastSwingFrame beside swingSlashDone."),
 ("r12-ancestry-cleanup", "A character removed from the game clears hit juice at once through AncestryChanged."),
 ("r13-player-removing", "A leaving player releases the tool, clears the character and clears the hit look before closing remotes."),
 ("r14-impact-tool-left", "When onImpact sees the tool left the character it sets state.tool nil and calls clearLook at once."),
 ("r15-release-break-flags", "releaseTool clears impactBreaking and impactBreakHit beside impactOreHit."),
 ("r16-single-use", "breakImpactFrameHold and oreImpactBarHold stay single-use and in order; barCleanupSeconds is set once from the boosted bar."),
 ("r17-break-slash-live", "Break slash blocks in slash are live: the flag is raised before slash and lowered after it."),
 ("r18-step-exits-restore", "Every early step exit restores the carry joint before state nil."),
 ("r19-swing-slash-once", "swingSlash still fires once per swing; only a new frame or a phase reset clears the done flag."),
 ("r20-ready-scope", "Pass 78 carry and juice ready prints, byte-identical BETA/map copies, PickaxeJuice.luau untouched, R6 C0 only, pass 74-77 values kept."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#18202b"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><circle cx="310" cy="120" r="34" fill="#d9a066"/><rect x="288" y="150" width="44" height="120" rx="10" fill="#4b8bbe"/><g transform="rotate(-28 320 180)"><rect x="322" y="170" width="180" height="10" rx="4" fill="#9fb3c8"/><path d="M492 148 L548 175 L492 202 Z" fill="#cfd8e3"/></g><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 78 - {name}</text><text x="40" y="320" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
for name, note in [
 ("break-cues-live", "Break flag now reaches slash and impact frame: break slash cues (wider span, thicker body, lead flare, crest lift, rim white) and break frame hold 1.15 are live code again; ore bar hold 1.12 stays single-use."),
 ("swing-frames", "Each new swing frame (0 or lower) resets swingSlashDone so rapid clicks get a swing-start slash; done flag still blocks a second slash inside one swing."),
 ("teleport-seat", "Teleport over 60 studs and sitting down mid-air clear air, fall and land so no carry slam bursts on arrival."),
 ("removal-cleanup", "Character removal and player leaving clear tool, look and remotes; a disabled tool detaches with the stray grip cleared; reset clears Backpack pickaxe flags."),
]:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 78 - {name}</text><text x="40" y="96" font-family="monospace" font-size="12" fill="#cfd8e3">{note[:86]}</text><text x="40" y="318" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 78 proof notes (TEST ONLY)

- Goal: review own lane notes pass 73-77 for unfixed real faults; fix timing and ordering slips, dead break cues, and nearby untouched state paths (tool activation timing, teleport and seat, character removal cleanup).
- Fix commit: `{FIX}`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`). BETA and map copies of `PickaxeCarry.luau` (154442 B, sha256 `69d191f19d6b2f64`) and `PickaxeJuiceClient.luau` (178106 B, sha256 `e6797a5336ad6df4`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.019s FAILED (failures=14, errors=4)`.
- After fix: `Ran 20 tests in 0.019s OK`; focused pickaxe `Ran 1881 tests in 1.019s OK (skipped=227)`; movement with base `Ran 65 tests in 0.246s OK`; count mirror {COUNT}.
- Logs: `logs/fail-first.log`, `logs/pass78.log`, `logs/focused-pickaxe.log`, `logs/focused-movement.log`.
''', encoding="utf-8")
(base / "LOOK-CHECK.md").write_text('''# Pickaxe Feel Pass 78 look check (TEST ONLY)

Owner Studio Play on TahaLaptop:

1. Break a seam: the final breaking hit should now read clearly stronger than a plain hit: wider, thicker white arc with brighter lead and crest, and a longer screen flash. Plain hits should stay calm.
2. Hit ore: white bar holds a touch longer than a seam hit and fades fully.
3. Click fast five or six times: each swing shows its swing-start slash; one arc per swing, no double arc inside one swing.
4. Teleport or sit in a seat: no carry slam or hop on arrival; carry settles over the shoulder.
5. Unequip a disabled tool or reset while the pickaxe is in the Backpack: carry flags clear, no stale pose on re-equip.
6. Respawn or leave: hit look clears at once, no leftover white bar or flash.
7. R6 only, C0 only, no red errors; Output shows `[Carry] feel pass 78 ready:` and `[Juice] feel pass 78 ready:`.
''', encoding="utf-8")

summary = ("pickaxe feel pass 78 review closed on the repo side: break flag reaches slash and hit frame so break cues and break frame hold are live again, new swing frame resets swing-start slash, teleport and seat clear air/fall/land, disabled tool detaches with stray grip clear, restore clears cancel state, reset clears Backpack pickaxe flags, removed character and leaving player clean hit juice, impact tool-left clears look; "
           "20 new fail-first tests, focused pickaxe 1881 OK (skipped=227), movement 65 OK, TEST ONLY")

doc = f'''# Pickaxe Feel Pass 78 (TEST ONLY)

Pickaxe feel pass 78, repo side only, on main 7724a3efa (pass 77 landed). Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`,
`Tools.luau`, the 13 Boofy read-only files, movement and the mine stay untouched. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

## Review of own lane notes (pass 73 through 77)

Read: `docs/PICKAXE-FEEL-PASS75.md`, `PASS76.md`, `PASS77.md`, `docs/PICKAXE-FEEL.md`, every `LOOK-CHECK.md` and `NOTES.md` under
`captures/pickaxe-feel-pass73..77/`, and the pickaxe items in `plans/QUEUE-REPO.md`. Pass 73 and 74 have no separate pass doc; their
values live in `docs/PICKAXE-FEEL.md`.

Concerns left in those notes that are real code faults and fixed here:

1. **Break cues were dead code (ordering slip across passes).** `onImpact` set `state.impactBreaking = breaking == true` for the crack, ring, break dust and break shade, then cleared it to false before calling `slash` and `impactFrameFlash`. Every break boost in `slash` from passes 69 to 73 and the pass 77 `breakImpactFrameHold` therefore never ran. The pass 77 doc says the break flash holds 1.15 longer; in the source it did not. Fixed: a local `breakingHit` raises the flag again around the slash, lowers it after, raises it around the impact frame and lowers it after. The existing pass 57/62/63 flag lines stay where they were.
2. **Second and later rapid clicks lost the swing-start slash.** `state.swingSlashDone` was cleared only when `HG_ComboPhase` left "active". Under click spam the phase can stay active, so `swingSlash()` ran only once. Fixed: a new `HG_SwingFrameNow` watcher clears `swingSlashDone` when the frame is 0 or lower than the last frame. `lastSwingFrame` is reset in `clearLook` and `releaseTool`.
3. **Tool-left-character impact left the hit look running.** When `onImpact` found the tool no longer in the character it set `state.tool = nil` and returned without clearing the slash, bar or flash. Fixed: call `clearLook()` there.
4. **Putting the tool away kept break flags.** `releaseTool` cleared `impactOreHit` but not `impactBreaking` or `impactBreakHit`. Fixed: both cleared before `table.clear(impactTimes)`.
5. **Character removal and player leaving did not clean hit juice.** `watchCharacter` had no `AncestryChanged` path and `PlayerRemoving` closed only remotes. Fixed: removed character releases the tool, clears the look and disconnects; a leaving player releases the tool, clears the character and look, then closes remotes.
6. **Teleport read as a jump and landing.** `motionNow` skipped speed and rise over `TELEPORT_DIST` 60 but kept air, fallSpeed, land, landHold, landBoost and shoulderWake, so a teleport could arrive with an air pose or slam burst. Fixed: the teleport branch clears all of them.
7. **Seated mid-air read as a landing.** Sitting down from freefall left `wasAir` true and `fallSpeed` hot. Fixed: a Seated Humanoid state clears airborne, wasAir and fallSpeed.
8. **Disabled tool kept the carry running (tool activation timing).** A tool set `Enabled = false` while held left `step` driving the shoulder and handle until the parent changed. Fixed: a disabled tool drops the stray right grip, restores, clears attributes, drops the died link and clears state.
9. **Restore paths did not clear cancel fields.** `restore(st)` now clears `wasSwinging`, `shoulderWake` and `returnHold`, so `detach`, `reset` and bad-joint exits all leave clean state.
10. **`reset()` did not clear an unequipped pickaxe in the Backpack.** Fixed: reset also clears `HG_PickCarry` on pickaxe tools in `player.Backpack`.

Concerns that stay open owner calls and are kept out of this pass: shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium,
thin 0.285 stud edge, protected `Pickaxe.luau`, movement, and live Studio Play look on TahaLaptop. Pass 75/76 notes also list a
"13 read-only files" scope line; that is kept. No doc value mismatch between pass 73-77 docs and source was found besides item 1
(break frame hold documented but not reached at run time).

## What changed

### PickaxeCarry.luau (BETA + map, byte-identical)

- New constant `FEEL_PASS_78 = 78`; new print `[Carry] feel pass 78 ready: ...` after pass 77.
- `motionNow`: teleport branch clears `fallSpeed`, `air`, `wasAir`, `land`, `landHold`, `landBoost` (1) and `shoulderWake`; Seated state clears `airborne`, `wasAir` and `fallSpeed` after the rise check.
- `step`: a `tool.Enabled == false` guard after the parent guard runs `dropStrayRightGrip`, `restore`, `clearAttributes`, `dropDiedConn`, `state = nil`.
- `restore(st)`: clears `wasSwinging`, `shoulderWake`, `returnHold` before joint and shoulder restore.
- `reset()`: also clears `HG_PickCarry` on pickaxe tools in the Backpack.

### PickaxeJuiceClient.luau (BETA + map, byte-identical)

- `onImpact`: `breakingHit` re-raises `state.impactBreaking` around the slash and around the impact frame, lowering it after each, so break slash cues and break frame hold run.
- `onImpact`: tool-left branch calls `clearLook()`.
- `watchCharacter`: new `HG_SwingFrameNow` watcher with `lastSwingFrame`; new `AncestryChanged` cleanup for a removed character.
- `clearLook` and `releaseTool`: clear `lastSwingFrame`; `releaseTool` clears `impactBreaking` and `impactBreakHit`.
- `PlayerRemoving`: calls `releaseTool()`, clears `state.character`, calls `clearLook()` before closing remotes.
- New print `[Juice] feel pass 78 ready: ...`.

### Tests (20 new rounds, fail first)

- `scripts/test/test_pickaxe_feel_pass78_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.019s FAILED (failures=14, errors=4)`. After fix: `Ran 20 tests in 0.019s OK`.
- Focused pickaxe: `Ran 1881 tests in 1.019s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.246s OK`.
- Count mirror {COUNT}; proof ledger, queue and heading checks clean.

## Proof (`captures/pickaxe-feel-pass78/`)

24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus break-cues-live, swing-frames, teleport-seat, removal-cleanup), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Play check for pass 78 (owed on TahaLaptop)

1. Break a seam: final breaking hit reads clearly stronger than a plain hit (wider, thicker, brighter arc and longer flash). Plain hits stay calm.
2. Hit ore: bar holds a touch longer than a seam hit and fades fully.
3. Click fast five or six times: each swing shows its swing-start slash; one arc per swing.
4. Teleport or sit in a seat: no carry slam or hop on arrival.
5. Unequip a disabled tool or reset while the pickaxe is in the Backpack: no stale pose on re-equip.
6. Respawn or leave: hit look clears at once.
7. R6 only, C0 only, no red errors; Output shows the pass 78 ready lines.
'''
Path("docs/PICKAXE-FEEL-PASS78.md").write_text(doc, encoding="utf-8")

feel = Path("docs/PICKAXE-FEEL.md"); s = feel.read_text(encoding="utf-8")
anchor = "## Pass 77 swing arcs, impact holds, carry equip cycle and cancels (19 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 78 review: live break cues, swing frame reset, teleport and seat, removal cleanup (19 Dec 2026)

Pass 78 is a review pass over passes 73-77 notes. Full pass doc: `docs/PICKAXE-FEEL-PASS78.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Break cues live again: `onImpact` cleared `impactBreaking` before the slash and impact frame, so pass 69-73 break slash boosts and the pass 77 break frame hold 1.15 never ran. A local `breakingHit` re-raises the flag around both.
- Rapid clicks: a new `HG_SwingFrameNow` watcher resets `swingSlashDone` on a fresh frame; `lastSwingFrame` clears on look reset and release.
- Cleanup: tool-left-character impact calls `clearLook`; `releaseTool` clears break flags; removed character and leaving player clear tool and hit look.
- Carry: teleport over 60 studs and Seated state clear air, fall and land; a disabled tool detaches with stray grip clear; `restore` clears cancel fields; `reset` clears Backpack pickaxe flags.
- 20 new fail-first tests (failed first 14 failures and 4 errors; after fix 20 OK); focused pickaxe 1881 OK (skipped=227); movement 65 OK; count mirror {COUNT}. Proof `captures/pickaxe-feel-pass78/`. `PickaxeJuice.luau` untouched. Tier silhouette, flat Slate contrast, thin edge, `Pickaxe.luau` and movement stay out.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")

ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 77 (current, 2026-12-19):**"
assert anchor2 in s
new = '''- **Pass 78 (current, 2026-12-19):** `captures/pickaxe-feel-pass78/` - 24 frames under `frames/`
  with `frame.svg` and `note.md` each (20 rounds plus break-cues-live, swing-frames, teleport-seat,
  removal-cleanup), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS78.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-19)", "(2026-12-19)"), 1)
s = s.replace("- Live Play look for pass 73, pass 74, pass 75, pass 76 and pass 77 is owed on TahaLaptop;", "- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77 and pass 78 is owed on TahaLaptop;")
ptr.write_text(s, encoding="utf-8")

led = Path("docs/PROOF-LEDGER.md"); s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
rows = []
ledger = [
 ("01", "a teleport over TELEPORT_DIST kept air, fall, land and wake so arrival could slam.", "teleport branch clears fallSpeed, air, wasAir, land, landHold, landBoost and shoulderWake."),
 ("02", "sitting down mid-air left wasAir true and fallSpeed hot.", "Seated state clears airborne, wasAir and fallSpeed."),
 ("03", "a disabled tool kept the carry running until the parent changed.", "step detaches a tool with Enabled false cleanly."),
 ("04", "the disabled-tool detach did not clear the stray right grip.", "dropStrayRightGrip runs before restore on the disabled branch."),
 ("05", "restore paths did not clear cancel fields.", "restore clears wasSwinging, shoulderWake and returnHold."),
 ("06", "reset did not clear an unequipped pickaxe in the Backpack.", "reset clears HG_PickCarry on Backpack pickaxe tools."),
 ("07", "pass 78 needed a carry constant and ready print.", "FEEL_PASS_78 78 and the pass 78 carry print follow pass 77."),
 ("08", "impactBreaking was cleared before the slash so break slash cues were dead.", "breakingHit re-raises the flag around slash and lowers it after."),
 ("09", "impactBreaking was cleared before the hit frame so break frame hold 1.15 never ran.", "breakingHit re-raises the flag around impactFrameFlash and lowers it after; ore clears after the frame."),
 ("10", "rapid clicks lost the swing-start slash when HG_ComboPhase stayed active.", "HG_SwingFrameNow watcher resets swingSlashDone on frame 0 or a lower frame."),
 ("11", "clearLook and releaseTool kept a stale lastSwingFrame.", "both reset lastSwingFrame beside swingSlashDone."),
 ("12", "a removed character did not clear hit juice until the next CharacterAdded.", "AncestryChanged cleanup releases tool, clears character and look, disconnects."),
 ("13", "a leaving player closed remotes but kept tool and look.", "PlayerRemoving releases tool, clears character and look before closing remotes."),
 ("14", "tool-left impact left the hit look running.", "onImpact tool-left branch calls clearLook after state.tool nil."),
 ("15", "releaseTool cleared ore flag but not break flags.", "releaseTool clears impactBreaking and impactBreakHit."),
 ("16", "break and ore hold boosts needed to stay single-use and ordered.", "one breakFrameHold, one oreBarHold, one barCleanupSeconds assignment."),
 ("17", "break slash cues must be live code in slash.", "slash break blocks kept; flag raised before slash and lowered after."),
 ("18", "early step exits restore the carry joint before state nil.", "all early exits restore; disabled branch added."),
 ("19", "swing start slash must still fire once per swing.", "swingSlash done flag order kept; new frame or phase reset clears it."),
 ("20", "pass 78 needed ready prints, copies, untouched shared juice and R6.", "both pass 78 prints added; PickaxeJuice untouched; copies match; constants kept."),
]
for (r, fault, fix), (name, _) in zip(ledger, rounds):
    rows.append(f"| pickaxe feel pass 78 | {r} | Fault: {fault} Fix: {fix}; proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass78_round{r}.py failed first then passed. | {FIX} | TEST ONLY |")
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")

h = Path("docs/BUCK-HANDOFF.md"); s = h.read_text(encoding="utf-8")
h.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 78 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS78.md`: fix commit `{FIX}` on main `7724a3efa`; byte-identical BETA/map `PickaxeCarry.luau` (154442 B, sha256 `69d191f19d6b2f64`) and `PickaxeJuiceClient.luau` (178106 B, sha256 `e6797a5336ad6df4`). `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`). Pass 73-77 values kept.
- **Review faults fixed:** break flag was cleared before slash and impact frame so pass 69-73 break slash boosts and pass 77 break frame hold were dead (now `breakingHit` re-raises around both); rapid-click swing-start slash reset on a new swing frame; tool-left impact calls clearLook; releaseTool clears break flags; removed character and leaving player clean hit juice; teleport and Seated clear air/fall/land; disabled tool detaches with stray grip clear; restore clears cancel fields; reset clears Backpack pickaxe flags.
- **Checks:** failing first `Ran 20 tests in 0.019s FAILED (failures=14, errors=4)`; after fix `Ran 20 tests in 0.019s OK`; focused pickaxe `Ran 1881 tests in 1.019s OK (skipped=227)`; movement with base `Ran 65 tests in 0.246s OK`; count mirror {COUNT}; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 20 `pickaxe feel pass 78` TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass78/` (24 source SVG mockups + notes, logs; not live Play).
- **Owed / flags:** live Play look on TahaLaptop (pass 78 checklist in `docs/PICKAXE-FEEL-PASS78.md`); shared CC0 tier silhouette, flat Slate contrast and thin 0.285 stud edge stay open owner calls; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")

w = Path("docs/WHERE-WE-ARE.md"); s = w.read_text(encoding="utf-8")
w.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 78 closed (TEST ONLY).** Fix commit `{FIX}`; BETA and map copies of `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` byte-identical; `PickaxeJuice.luau` untouched. Break cues live again, swing frame reset, ancestry and leave cleanup, impact tool-left clearLook, release break flags, teleport and seat clear, disabled tool detach, restore cancel clear, reset Backpack clear.
- **Checks:** failing first `Ran 20 tests in 0.019s FAILED (failures=14, errors=4)`; after fix `Ran 20 tests in 0.019s OK`; focused pickaxe `Ran 1881 tests in 1.019s OK (skipped=227)`; movement with base `Ran 65 tests in 0.246s OK`; count mirror {COUNT} (2 OK); ledger and queue checks clean; heading tests OK; 20 `pickaxe feel pass 78` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass78/` with 24 frames + notes, `LOOK-CHECK.md`, logs; pointer `docs/PICKAXE-FEEL-CAPTURES.md`. Source SVG mockups, not live Play.
- **Owed / flags:** live Play look for pass 73-78 on TahaLaptop; content flags stay open (shared CC0 tier silhouette, flat Slate contrast on obsidian/uranium, thin 0.285 stud edge); 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")

cs = Path("docs/CURRENT-STATE.md"); s = cs.read_text(encoding="utf-8")
cs.write_text(f'''## Update {STAMP} (BUCK) - pickaxe feel pass 78 closed (TEST ONLY)

- **Pass 78 closed:** fix commit `{FIX}`; review of pass 73-77 notes fixed live break cues (flag was cleared before slash and frame), rapid-click swing-start slash reset, tool-left impact clearLook, release break flags, removed character and leaving player cleanup, teleport and seat clear air/fall/land, disabled tool detach with stray grip clear, restore cancel clear, reset Backpack clear. `PickaxeJuice.luau` untouched; pass 73-77 values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.019s OK`, failed first 14 failures and 4 errors); focused pickaxe `Ran 1881 tests in 1.019s OK (skipped=227)`; movement with base `Ran 65 tests in 0.246s OK`; count mirror {COUNT}; proof under `captures/pickaxe-feel-pass78/`; doc `docs/PICKAXE-FEEL-PASS78.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** live Play look on TahaLaptop; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open owner calls. Earlier sections below stay as written.

''' + s, encoding="utf-8")

q = Path("plans/QUEUE-REPO.md"); s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
q.write_text(s.replace(anchor4, anchor4 + f'''- Pickaxe feel pass 78 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}` on main `7724a3efa`; review of pass 73-77 notes: break flag reaches slash and hit frame (break slash cues and break frame hold 1.15 live again), new swing frame resets swing-start slash, clearLook and releaseTool reset lastSwingFrame, release clears break flags, tool-left impact calls clearLook, removed character and leaving player clean hit juice, teleport and Seated clear air/fall/land, disabled tool detaches with stray grip clear, restore clears cancel fields, reset clears Backpack pickaxe flags; `PickaxeJuice.luau` untouched; pass 73-77 values kept; BETA/map copies byte-identical; failing first `Ran 20 tests in 0.019s FAILED (failures=14, errors=4)`, after fix `Ran 20 tests in 0.019s OK`, focused pickaxe `Ran 1881 tests in 1.019s OK (skipped=227)`, movement with base `Ran 65 tests in 0.246s OK`; doc `docs/PICKAXE-FEEL-PASS78.md`; proof `captures/pickaxe-feel-pass78/` (24 source SVG frames + notes); 20 `pickaxe feel pass 78` TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish; live Play owed on TahaLaptop.
''', 1), encoding="utf-8")
(base / "BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("closeout written")
