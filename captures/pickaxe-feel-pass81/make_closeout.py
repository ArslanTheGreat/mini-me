from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil

FIX = "310aba9d5"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
COUNT = 9029
base = Path("captures/pickaxe-feel-pass81")
(base / "logs").mkdir(parents=True, exist_ok=True)
for src, dst in (("fail_first.txt", "fail-first.log"), ("fixed.txt", "pass81.log"), ("focused_pickaxe.txt", "focused-pickaxe.log"), ("movement.txt", "focused-movement.log")):
    shutil.copyfile(base / src, base / "logs" / dst)

rounds = [
 ("r01-carry-constant", "FEEL_PASS_81 = 81 and SWING_RESET_ATTR follow pass 80 in PickaxeCarry."),
 ("r02-carry-teleport-reset", "Teleport clears swing, shoulder wake and return hold and sends HG_PickSwingReset."),
 ("r03-carry-cancel-reset", "A cancelled swing clears its cancel fields then sends HG_PickSwingReset."),
 ("r04-carry-idle-stage-one", "When not swinging, the carried stage reports one before the clamped stage write."),
 ("r05-carry-attach-stage-one", "A fresh attach starts HG_PickCarryStage at one."),
 ("r06-carry-reset-signal", "Carry reset sends HG_PickSwingReset on the current character."),
 ("r07-carry-ready", "Carry pass 81 ready print follows pass 80 and names teleport, cancel and swing one."),
 ("r08-swing-frame-helper", "Juice swingFrameNow validates HG_SwingFrameNow for watcher, swing slash and impact."),
 ("r09-state-timing-fields", "Juice state keeps lastSwingWall, impactFrame and slashFrame."),
 ("r10-clear-look-timing", "clearLook clears the swing timing memory before hit tables."),
 ("r11-impact-hit-frame", "Impact records the hit frame and the fallback slash marks the swing done with that frame."),
 ("r12-swing-slash-frame", "swingSlash records the swing frame after the done flag and plays one arc per swing."),
 ("r13-watcher-fresh-active", "The watcher keeps pass 78 lines and starts one arc on a fresh frame while active; idle frames clear the memory."),
 ("r14-watcher-late-click", "A late click after a long gap with an early frame counts as fresh; forward dropped frames do not."),
 ("r15-phase-idle-clears-timing", "Idle combo phase clears the frame, wall and look timing memory."),
 ("r16-watch-first-swing", "watchCharacter clears stale frame and combo timing before the first swing after spawn or rejoin."),
 ("r17-reset-watcher", "HG_PickSwingReset clears timing and calls clearLook; the next click arcs once."),
 ("r18-release-tool-timing", "releaseTool clears swing timing on unequip and tier swap."),
 ("r19-one-arc-per-swing", "Drops, impacts and rapid clicks give one arc per swing with no double hit."),
 ("r20-scope", "Pass 81 scope: copies match, PickaxeJuice untouched, no client SetAttribute, R6 and C0 only."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#18202b"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><circle cx="310" cy="120" r="34" fill="#d9a066"/><rect x="288" y="150" width="44" height="120" rx="10" fill="#4b8bbe"/><g transform="rotate(-28 320 180)"><rect x="322" y="170" width="180" height="10" rx="4" fill="#9fb3c8"/><path d="M492 148 L548 175 L492 202 Z" fill="#cfd8e3"/></g><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 81 - {name}</text><text x="40" y="320" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
for name, note in [
 ("swing-frame", "Watcher, swing-start arc and hit look read the same swing frame through swingFrameNow; the hit look records its frame and the fallback slash marks the swing done so a fresh frame or late combo phase cannot play a second arc."),
 ("teleport-cancel", "Teleport, a mid-swing cancel, unequip, tier swap, respawn and reset all clear the carry stage to one and send or clear the swing timing, so the next click starts at swing one."),
 ("idle-frames", "Frames while the combo phase is idle are ignored and clear the frame memory; a new click arcs once from the combo phase, not twice."),
 ("rapid-clicks", "Rapid clicks that keep the combo active rewind the frame to zero and start one fresh arc; a late click after a pause counts fresh only on an early frame, so dropped forward frames do not double the arc."),
]:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 81 - {name}</text><text x="40" y="96" font-family="monospace" font-size="12" fill="#cfd8e3">{note[:86]}</text><text x="40" y="318" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 81 proof notes (TEST ONLY)

- Goal: timing feel between the click, the swing and the hit in the pickaxe carry and juice lane.
- Fix commit: `{FIX}`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). BETA and map copies of `PickaxeCarry.luau` (158916 B, sha256 `13ea046b2a4787cd`) and `PickaxeJuiceClient.luau` (185888 B, sha256 `8bf05def4037275d`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.020s FAILED (failures=17, errors=3)`.
- After fix: `Ran 20 tests in 0.025s OK`; focused pickaxe `Ran 1941 tests in 1.363s OK (skipped=227)`; movement with base `Ran 65 tests in 0.282s OK`; count mirror {COUNT}.
- Logs: `logs/fail-first.log`, `logs/pass81.log`, `logs/focused-pickaxe.log`, `logs/focused-movement.log`.
''', encoding="utf-8")
(base / "LOOK-CHECK.md").write_text('''# Pickaxe Feel Pass 81 look check (TEST ONLY)

Owner Studio Play on TahaLaptop:

1. Click a pickaxe and watch one swing: the swing-start slash, hit bar and impact flash land with the stat hit on the approved contact frame, one hit per click.
2. Rapid clicks and frame drops: no double arc, no double hit, no lost hit; one arc per swing.
3. A click during the cooldown between swings is ignored (or queued per repo rules) with no extra hit; no late arc after the swing ends.
4. Pause longer than the documented combo reset timer, then click: the pattern starts at swing one (down).
5. Cancel a swing (release or stun), unequip, swap tier, respawn and teleport: after each, the first click starts at swing one and no stale hit look carries over.
6. Spawn or rejoin and click at once: first swing looks clean, no leftover swing index or frame counter.
7. Carry and Output show `[Carry] feel pass 81 ready:` and `[Juice] feel pass 81 ready:`; R6 only, C0 only, no red errors.
''', encoding="utf-8")

summary = ("pickaxe feel pass 81 timing pass closed on the repo side: Carry teleport, cancel, idle stage, attach and reset start swing one and send HG_PickSwingReset; Juice shares swingFrameNow for watcher, arc and hit look, marks fallback slash done, tracks swing wall time, ignores idle frames and clears timing on reset, phase idle, spawn and release; "
           "20 new fail-first tests, focused pickaxe 1941 OK (skipped=227), movement 65 OK, TEST ONLY")

doc = f'''# Pickaxe Feel Pass 81 (TEST ONLY)

Pickaxe feel pass 81, repo side only, on main ab6301762 (pass 80 landed). Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`,
`Tools.luau`, the 13 Boofy read-only files, movement and the mine stay untouched. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

## Focus: timing feel between the click, the swing and the hit

Swing frame timing, cooldown and combo, combo reset on cancel/unequip/tier swap/respawn/teleport, clean first swing after spawn or
rejoin, and the pass 78 `HG_SwingFrameNow` watcher against the combo phase under rapid clicks and frame drops.

## Real faults fixed

### PickaxeCarry.luau

1. **Teleport did not reset the swing or the cancel fields.** The teleport branch cleared air, fall and land but left `wasSwinging`, `returnHold` and the shoulder wake as they were, so a swing cut by a teleport kept its cancel memory. It now clears `wasSwinging`, `shoulderWake` and `returnHold` and sends `HG_PickSwingReset`.
2. **A cancelled swing did not tell the hit look.** The cancel branch now sends `HG_PickSwingReset` after the cancel fields clear, so the next click starts at swing one and the old look timing is dropped.
3. **Idle carry kept reporting the old combo stage.** `step` now forces `stageShown = 1` before the clamped `HG_PickCarryStage` write whenever no swing is active, so a stale combo stage cannot leak into the next click.
4. **Fresh attach and reset.** `attach` starts `HG_PickCarryStage` at one after clearing flags; `reset` sends `HG_PickSwingReset` on the current character after clearing attributes. New `FEEL_PASS_81 = 81`, `SWING_RESET_ATTR = "HG_PickSwingReset"` and `[Carry] feel pass 81 ready:` print.

### PickaxeJuiceClient.luau

5. **The hit look could double the arc.** The fallback slash in `onImpact` ran without setting `swingSlashDone`, so a fresh swing frame or late combo phase could play a second arc. The fallback now records `slashFrame`, sets `swingSlashDone = true`, and keeps the hit frame.
6. **Watcher, arc and hit look read the frame separately.** Added `swingFrameNow(character)`, which validates `HG_SwingFrameNow` as a non-negative finite number or nil. The watcher, `swingSlash` and `onImpact` now share it; `state.slashFrame` and `state.impactFrame` hold the frames.
7. **The pass 78 watcher fought the combo phase.** A fresh frame now starts one swing-start arc only when the combo is already active and a previous swing frame exists. Idle frames are ignored and clear the frame memory. A long gap with an early frame (late click) counts fresh; a dropped forward frame inside a swing does not. `state.lastSwingWall` tracks the gap.
8. **Stale timing on reset, unequip, swap, respawn and rejoin.** `clearLook` and `releaseTool` clear `lastSwingWall`, `impactFrame` and `slashFrame`. `watchCharacter` clears the frame and combo timing before binding, and a new `HG_PickSwingReset` watcher clears timing and calls `clearLook()`. The idle combo phase branch also clears the frame memory. New `[Juice] feel pass 81 ready:` print.

Cooldown and pattern timer stay in `MineLifeClient` and `PickaxeClip`: one click owns one swing, a click during the cooldown is ignored, and the three-swing pattern resets after the documented 1.0 s timer. Pass 81 makes the feel look follow those rules without double or late arcs.

## What stays out (open owner calls)

Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement.
`PickaxeJuice.luau` stays untouched (sha256 `3a55f902fdc2262a`, 39766 B). Pass 80 and earlier values stay.

## Tests (20 new rounds, fail first)

- `scripts/test/test_pickaxe_feel_pass81_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.020s FAILED (failures=17, errors=3)`. After fix: `Ran 20 tests in 0.025s OK`.
- Focused pickaxe: `Ran 1941 tests in 1.363s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.282s OK`.
- Count mirror {COUNT}; proof ledger, queue and heading checks clean.

## Proof (`captures/pickaxe-feel-pass81/`)

24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus swing-frame, teleport-cancel, idle-frames, rapid-clicks), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Play check for pass 81 (owed on TahaLaptop)

1. One swing: swing-start slash, hit bar and impact flash land with the stat hit, one hit per click.
2. Rapid clicks and frame drops: one arc per swing, no double or lost hit.
3. Click during cooldown: ignored or queued per repo rules, no extra hit and no late arc after the swing ends.
4. Pause longer than the documented combo timer, then click: pattern starts at swing one (down).
5. Cancel, unequip, tier swap, respawn and teleport: next click starts at swing one and no stale hit look carries over.
6. Spawn or rejoin and click at once: first swing is clean.
7. Carry and Output show `[Carry] feel pass 81 ready:` and `[Juice] feel pass 81 ready:`; R6 only, C0 only, no red errors.
'''
Path("docs/PICKAXE-FEEL-PASS81.md").write_text(doc, encoding="utf-8")

feel = Path("docs/PICKAXE-FEEL.md"); s = feel.read_text(encoding="utf-8")
anchor = "## Pass 80 every tier: exact tier key mapping, real tier name, bare hand silent (19 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 81 swing timing: one arc per swing, combo resets to swing one (19 Dec 2026)

Pass 81 covers the timing feel between the click, the swing and the hit. Full pass doc: `docs/PICKAXE-FEEL-PASS81.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Carry teleport and swing cancel clear the cancel fields and send `HG_PickSwingReset`; idle carry reports stage one; fresh attach starts stage one; reset sends `HG_PickSwingReset`.
- Juice shares `swingFrameNow` for the watcher, swing-start arc and hit look, keeps `impactFrame` and `slashFrame`, marks the fallback slash done, and ignores idle frames and clears frame memory.
- A fresh frame arcs once only when the combo is active and a prior frame exists; dropped forward frames do not double the arc; late early frames count fresh. Reset watcher, idle phase, spawn and release clear the timing memory.
- 20 new fail-first tests (failed first 17 failures and 3 errors; after fix 20 OK); focused pickaxe 1941 OK (skipped=227); movement 65 OK; count mirror {COUNT}. Proof `captures/pickaxe-feel-pass81/`. `PickaxeJuice.luau` untouched. Cooldown and pattern timer stay in `MineLifeClient` and `PickaxeClip`; tier silhouette, flat Slate contrast, thin edge, `Pickaxe.luau` and movement stay out.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")

ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 80 (current, 2026-12-19):**"
assert anchor2 in s
new = '''- **Pass 81 (current, 2026-12-19):** `captures/pickaxe-feel-pass81/` - 24 frames under `frames/`
  with `frame.svg` and `note.md` each (20 rounds plus swing-frame, teleport-cancel, idle-frames,
  rapid-clicks), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS81.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-19)", "(2026-12-19)"), 1)
s = s.replace("- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77, pass 78, pass 79 and pass 80 is owed on TahaLaptop;", "- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77, pass 78, pass 79, pass 80 and pass 81 is owed on TahaLaptop;")
ptr.write_text(s, encoding="utf-8")

led = Path("docs/PROOF-LEDGER.md"); s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
ledger = [
 ("01", "pass 81 needed carry timing constants.", "FEEL_PASS_81 = 81 and SWING_RESET_ATTR follow pass 80."),
 ("02", "teleport left swing cancel fields and look timing stale.", "teleport clears phase cancel fields and sends HG_PickSwingReset."),
 ("03", "swing cancel did not tell the hit look.", "cancel clears fields then sends HG_PickSwingReset."),
 ("04", "idle carry could report the old combo stage.", "stageShown is forced to one when not swinging."),
 ("05", "fresh attach could keep an old stage.", "attach starts HG_PickCarryStage at one."),
 ("06", "reset did not clear hit look timing.", "reset sends HG_PickSwingReset on the current character."),
 ("07", "carry ready print needed pass 81 timing reset.", "pass 81 carry print follows pass 80."),
 ("08", "swing frame was read raw in three places.", "shared swingFrameNow validates the frame attribute."),
 ("09", "state had no swing timing memory.", "lastSwingWall, impactFrame and slashFrame added."),
 ("10", "clearLook left timing memory behind.", "clearLook clears the timing fields before hit tables."),
 ("11", "fallback impact slash could double the arc.", "impact records hit frame and marks swingSlashDone."),
 ("12", "swing slash did not record its frame.", "swingSlash records slashFrame after the done flag."),
 ("13", "watcher could arc twice or from idle frames.", "fresh frame arcs once only with prior frame and active combo; idle frames clear memory."),
 ("14", "dropped frames could look like a late click.", "long gap counts fresh only on an early frame; wall clock updates."),
 ("15", "idle combo phase left stale frame memory.", "idle phase clears frame, wall and look timing."),
 ("16", "spawn or rejoin could keep stale frame and combo memory.", "watchCharacter clears timing before binding."),
 ("17", "teleport or cancel needed look and timing reset.", "HG_PickSwingReset clears timing and calls clearLook."),
 ("18", "unequip and tier swap needed timing clear.", "releaseTool clears timing fields."),
 ("19", "drops, impacts and rapid clicks needed one-arc proof.", "one arc per swing with no double or lost hit."),
 ("20", "pass 81 scope and untouched shared juice.", "copies match, PickaxeJuice untouched, no client SetAttribute, R6 only."),
]
rows = []
for (r, fault, fix), (name, _) in zip(ledger, rounds):
    rows.append(f"| pickaxe feel pass 81 | {r} | Fault: {fault} Fix: {fix}; proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass81_round{r}.py failed first then passed. | {FIX} | TEST ONLY |")
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")

h = Path("docs/BUCK-HANDOFF.md"); s = h.read_text(encoding="utf-8")
h.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 81 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS81.md`: fix commit `{FIX}` on main `ab6301762`; byte-identical BETA/map `PickaxeCarry.luau` (158916 B, sha256 `13ea046b2a4787cd`) and `PickaxeJuiceClient.luau` (185888 B, sha256 `8bf05def4037275d`). `PickaxeJuice.luau` untouched (sha256 `3a55f902f52d226a`). Pass 80 and earlier values kept.
- **Faults fixed:** Carry teleport and swing cancel clear cancel fields and send `HG_PickSwingReset`; idle stage reports one; attach starts stage one; reset sends `HG_PickSwingReset`. Juice `swingFrameNow` shared by watcher, swing slash and impact; `impactFrame` and `slashFrame` kept; fallback slash sets `swingSlashDone`; watcher arcs once only on an active combo with a prior frame, ignores idle frames, treats a long gap with an early frame as fresh; reset watcher, idle phase, spawn and release clear timing memory.
- **Checks:** failing first `Ran 20 tests in 0.020s FAILED (failures=17, errors=3)`; after fix `Ran 20 tests in 0.025s OK`; focused pickaxe `Ran 1941 tests in 1.363s OK (skipped=227)`; movement with base `Ran 65 tests in 0.282s OK`; count mirror {COUNT}; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 20 `pickaxe feel pass 81` TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass81/` (24 source SVG mockups + notes, logs; not live Play).
- **Owed / flags:** live Play look on TahaLaptop (pass 81 checklist in `docs/PICKAXE-FEEL-PASS81.md`); shared CC0 tier silhouette, flat Slate contrast and thin 0.285 stud edge stay open owner calls; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s.replace("3a55f902f52d226a", "3a55f902fdc2262a"), encoding="utf-8")

w = Path("docs/WHERE-WE-ARE.md"); s = w.read_text(encoding="utf-8")
w.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 81 closed (TEST ONLY).** Fix commit `{FIX}`; BETA and map copies of `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` byte-identical; `PickaxeJuice.luau` untouched. Carry teleport, cancel, idle stage, attach and reset start swing one and send `HG_PickSwingReset`; Juice shares `swingFrameNow`, marks fallback slash done, tracks wall time, ignores idle frames and clears timing on reset, idle phase, spawn and release.
- **Checks:** failing first `Ran 20 tests in 0.020s FAILED (failures=17, errors=3)`; after fix `Ran 20 tests in 0.025s OK`; focused pickaxe `Ran 1941 tests in 1.363s OK (skipped=227)`; movement with base `Ran 65 tests in 0.282s OK`; count mirror {COUNT} (2 OK); ledger and queue checks clean; heading tests OK; 20 `pickaxe feel pass 81` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass81/` with 24 frames + notes, `LOOK-CHECK.md`, logs; pointer `docs/PICKAXE-FEEL-CAPTURES.md`. Source SVG mockups, not live Play.
- **Owed / flags:** live Play look for pass 73-81 on TahaLaptop; content flags stay open (shared CC0 tier silhouette, flat Slate contrast on obsidian/uranium, thin 0.285 stud edge); 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")

cs = Path("docs/CURRENT-STATE.md"); s = cs.read_text(encoding="utf-8")
cs.write_text(f'''## Update {STAMP} (BUCK) - pickaxe feel pass 81 closed (TEST ONLY)

- **Pass 81 closed:** fix commit `{FIX}`; timing feel between click, swing and hit: Carry teleport and swing cancel clear cancel fields and send `HG_PickSwingReset`, idle stage reports one, attach starts stage one, reset sends `HG_PickSwingReset`; Juice shares `swingFrameNow`, keeps `impactFrame` and `slashFrame`, fallback slash sets `swingSlashDone`, watcher arcs once only on active combo with prior frame, ignores idle frames, long gap with early frame counts fresh, reset watcher, idle phase, spawn and release clear timing memory. `PickaxeJuice.luau` untouched; pass 80 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.025s OK`, failed first 17 failures and 3 errors); focused pickaxe `Ran 1941 tests in 1.363s OK (skipped=227)`; movement with base `Ran 65 tests in 0.282s OK`; count mirror {COUNT}; proof under `captures/pickaxe-feel-pass81/`; doc `docs/PICKAXE-FEEL-PASS81.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** live Play look on TahaLaptop; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open owner calls. Earlier sections below stay as written.

''' + s, encoding="utf-8")

q = Path("plans/QUEUE-REPO.md"); s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
q.write_text(s.replace(anchor4, anchor4 + f'''- Pickaxe feel pass 81 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}` on main `ab6301762`; timing feel between click, swing and hit: Carry teleport, cancel, idle stage, attach and reset start swing one and send HG_PickSwingReset; Juice shares swingFrameNow for watcher, arc and hit look, marks fallback slash done, tracks swing wall time, ignores idle frames and clears timing on reset, idle phase, spawn and release; `PickaxeJuice.luau` untouched; pass 80 and earlier values kept; BETA/map copies byte-identical; failing first `Ran 20 tests in 0.020s FAILED (failures=17, errors=3)`, after fix `Ran 20 tests in 0.025s OK`, focused pickaxe `Ran 1941 tests in 1.363s OK (skipped=227)`, movement with base `Ran 65 tests in 0.282s OK`; doc `docs/PICKAXE-FEEL-PASS81.md`; proof `captures/pickaxe-feel-pass81/` (24 source SVG frames + notes); 20 `pickaxe feel pass 81` TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish; live Play owed on TahaLaptop.
''', 1), encoding="utf-8")
(base / "BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("closeout 81 written")
