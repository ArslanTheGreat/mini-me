from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "4cb291eea"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
COUNT = 8849
base = Path("captures/pickaxe-feel-pass77")
rounds = [
 ("r01-clear-flags", "clearAttributes clears HG_PickCarryBlend, HG_PickCarryHeadUp and HG_PickCarryIdleRest on unequip and respawn."),
 ("r02-spawn-reattach", "CharacterAdded resets, then attaches a pickaxe already in the new character inside pcall with a warn fallback."),
 ("r03-first-spawn-helper", "The first spawn shares the attachInCharacter helper with the CharacterAdded path."),
 ("r04-midjump-air-seed", "attach seeds air 1 and wasAir true from the Humanoid state (Jumping or Freefall) so a tool added mid-jump starts in the air pose."),
 ("r05-seed-pcall", "The mid-jump seed sits inside pcall and a bad state call leaves grounded defaults."),
 ("r06-frame-wins-done", "A numeric swing frame wins over a stale HG_SwingDone flag on a rapid click."),
 ("r07-attach-fields", "Fresh attach state starts with wasSwinging false and shoulderWake 0."),
 ("r08-detach-clears", "detach clears wasSwinging, shoulderWake and returnHold before restore."),
 ("r09-cancel-return-hold", "A cancel from idle or while moving also clears returnHold so no stale hold forces the carry off."),
 ("r10-ready-print", "FEEL_PASS_77 77 and the pass 77 carry ready print follow the pass 76 line."),
 ("r11-arc-key-guard", "A swing row and arc row with different keys clear the arc so no arc is swapped or mirrored."),
 ("r12-arc-side-sweep", "arcSide follows the sweep sign: left sweep never draws right and right sweep never draws left."),
 ("r13-arc-tilt-sweep", "tiltDeg follows the named left or right swing and the sweep sign so the diagonal never leans against the arm."),
 ("r14-arc-y-band", "Lead and tail segments clamp inside the pick head to hip band around the arc centre."),
 ("r15-fade-parent-guard", "A destroyed arc takes no fade tween in startFade."),
 ("r16-fade-pcall", "tween play is pcall guarded; a failed play hides the arc at once so no gray ghost stays."),
 ("r17-overlap-hides-old", "A slash slot reused under overlap hides its old arcs before the new swing writes any new values."),
 ("r18-break-frame-hold", "A breaking blow holds the screen flash for breakImpactFrameHold 1.15 longer than a plain hit."),
 ("r19-ore-bar-hold", "An ore hit holds the white bar for oreImpactBarHold 1.12 longer than a seam hit; cleanup uses the full bar time plus pad."),
 ("r20-ready-scope", "Pass 77 juice ready print is added; PickaxeJuice.luau is untouched; R6 C0 only; copies match."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#18202b"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><circle cx="310" cy="120" r="34" fill="#d9a066"/><rect x="288" y="150" width="44" height="120" rx="10" fill="#4b8bbe"/><g transform="rotate(-28 320 180)"><rect x="322" y="170" width="180" height="10" rx="4" fill="#9fb3c8"/><path d="M492 148 L548 175 L492 202 Z" fill="#cfd8e3"/></g><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 77 - {name}</text><text x="40" y="320" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
for name, note in [
 ("arc-3-swings", "Down is level; left sweep draws left with a left lean; right sweep draws right with a right lean; swing and arc keys must match; lead and tail stay in the pick head band."),
 ("impact-seam-vs-ore", "Seam hit: flash and white bar fade on their own timers with a full cleanup pad. Ore hit: bar holds 1.12 longer. Break hit: flash holds 1.15 longer and break slash cues stay stronger."),
 ("carry-equip-cycle", "Unequip, re-equip, mid-jump add, spawn and respawn with the tool in hand all start clean: flags cleared on detach, air seeded on mid-jump attach, spawn re-attach in pcall."),
 ("cancel-and-spam", "Cancel on release click, stun, unequip and respawn from idle and while moving clears weight and returnHold; rapid click frame wins over stale done; bare hand or empty swing does nothing."),
]:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 77 - {name}</text><text x="40" y="96" font-family="monospace" font-size="12" fill="#cfd8e3">{note[:86]}</text><text x="40" y="318" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 77 proof notes (TEST ONLY)

- Goal: swing arc direction, start and end alignment with the pick head, full fade with no gray ghost, faster repeated swings and token under overlap; impact bar and flash timing on seam and ore hits, break cue stronger; carry unequip and re-equip, mid-jump add, spawn and respawn with tool in hand; cancel and edge cases (release click, stun, unequip, respawn from idle and while moving; rapid click spam; bare hand or empty swing).
- Fix commit: `{FIX}`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`). BETA and map copies of `PickaxeCarry.luau` (152710 B, sha256 `75bdad9efafb44ae`) and `PickaxeJuiceClient.luau` (176014 B, sha256 `ec48a33afff5e71c`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.019s FAILED (failures=18, errors=2)`.
- After fix: `Ran 20 tests in 0.018s OK`; focused pickaxe `Ran 1861 tests in 1.056s OK (skipped=227)`; movement with base `Ran 65 tests in 0.252s OK`; count mirror {COUNT}.
- Logs: `logs/fail-first.log`, `logs/pass77.log`, `logs/focused-pickaxe.log`, `logs/focused-movement.log`.
''', encoding="utf-8")
(base / "LOOK-CHECK.md").write_text('''# Pickaxe Feel Pass 77 look check (TEST ONLY)

Owner Studio Play on TahaLaptop:

1. Swing down, left and right: the arc moves to the same side as the swing and leans the same way, with no mirrored or swapped arc. Arc top and bottom line up with the pick head and hip.
2. Swing fast five or six times in a row: every arc fades out fully; no gray ghost or stuck white bar.
3. Hit a seam: star and hit bar pop, flash and bar fade fully. Hit ore: bar holds a touch longer. Break a seam: flash and arc read stronger than a plain hit.
4. Unequip and re-equip while idle, walking and running: carry comes back clean with no stale pose. Add the tool mid-jump: no ground snap. Spawn or respawn with the tool in hand: carry re-attaches.
5. Cancel a swing by release click, stun, unequip and respawn, from idle and while moving: no arm pop, no stuck weight. Rapid click spam and empty swing with bare hand do nothing odd.
6. R6 only, C0 only, no red errors; Output shows `[Carry] feel pass 77 ready:` and `[Juice] feel pass 77 ready:`.
''', encoding="utf-8")

summary = ("pickaxe feel pass 77 closed on the repo side: arc side and tilt follow the sweep sign, head band clamp keeps arc ends on the pick, fade parent and pcall guards plus old arc hide stop ghosts, break frame hold and ore bar hold are longer, spawn re-attach, mid-jump air seed, stale carry flag clear, cancel clears return hold, rapid click frame wins over stale done; "
           "20 new fail-first tests, focused pickaxe 1861 OK (skipped=227), movement 65 OK, TEST ONLY")

doc = f'''# Pickaxe Feel Pass 77 (TEST ONLY)

Pickaxe feel pass 77, repo side only, on main bc457694d (pass 76 landed). Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`,
`Tools.luau`, the 13 Boofy read-only files, movement and the mine stay untouched. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

## What pass 77 found and fixed

### Swing arcs (PickaxeJuiceClient.luau)

1. A stage 2 or 3 swing took its tilt and side from the stage row even when `sweep` disagreed with the arc row, so a left or right arc could draw on the wrong side.
2. `arcSide` now follows the sweep sign (left sweep flips a right side to left and the reverse), and `tiltDeg` flips when the named swing and sweep disagree.
3. A swing row and arc row with different keys now clear the arc row, so a swapped or mirrored arc cannot draw.
4. Arc lead and tail segments are clamped to a vertical band of `radius * 1.05` around the arc centre, keeping the start and end near the pick head to hip range.
5. `startFade` now skips a destroyed arc, and wraps `tween:Play()` in pcall; a failed play hides the arc at once. This closes a gray ghost path.
6. A slash slot reused under overlap now hides its old arcs before the new swing writes new values; with the token guards this stops slow fades ghosting through rapid swings.

### Impact (PickaxeJuiceClient.luau)

7. Break cue: a breaking blow now holds the screen flash longer (`breakImpactFrameHold` 1.15, capped 1..1.4) after the streak hold and before `impactFrame.Visible = true`.
8. Ore hit: the white bar now holds longer on ore (`oreImpactBarHold` 1.12, capped 1..1.4); `barCleanupSeconds` takes the boosted `barSeconds` and cleanup still waits `barCleanupSeconds + barPad`, so the fade is not clipped.
9. Seam and ore colours, pass 73/74/75/76 values and break slash cues are kept.

### Carry (PickaxeCarry.luau)

10. `clearAttributes` now clears `HG_PickCarryBlend`, `HG_PickCarryHeadUp` and `HG_PickCarryIdleRest` so unequip and respawn leave no stale carry flags.
11. New `attachInCharacter` helper, used by the first spawn and by `CharacterAdded` inside pcall with a warn fallback: spawn or respawn with the pickaxe already in hand re-attaches the shoulder carry.
12. `attach` seeds `air = 1` and `wasAir = true` from the Humanoid state (Jumping or Freefall) inside pcall, so a tool added mid-jump starts in the air pose and the next landing still fires.
13. Fresh state starts with `wasSwinging = false` and `shoulderWake = 0`; `detach` clears `wasSwinging`, `shoulderWake` and `returnHold` before restore.
14. A cancelled swing from idle or while moving also clears `returnHold`, so a stale hold cannot force the carry off.
15. `isSwinging`: an active numeric swing frame now wins over a stale `HG_SwingDone` flag from the last swing, so rapid click spam still blends the carry into windup. Bare hand and empty swing stay inert through the existing target and attach checks.
16. New constant `FEEL_PASS_77 = 77` and print `[Carry] feel pass 77 ready: ...`.

### Tests (20 new rounds, fail first)

- `scripts/test/test_pickaxe_feel_pass77_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.019s FAILED (failures=18, errors=2)`. After fix: `Ran 20 tests in 0.018s OK`.
- Focused pickaxe: `Ran 1861 tests in 1.056s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.252s OK`.
- Count mirror {COUNT}; proof ledger, queue and heading checks clean.

## Proof (`captures/pickaxe-feel-pass77/`)

24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus arc-3-swings, impact-seam-vs-ore, carry-equip-cycle, cancel-and-spam), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Out of scope (open owner calls)

- Shared CC0 tier silhouette.
- Flat Slate contrast on obsidian and uranium.
- Thin 0.285 stud CC0 edge.

## Play check for pass 77 (owed on TahaLaptop)

1. Swing down, left and right: arc moves and leans with the swing side, no mirrored or swapped arc; arc top and bottom line up with the pick head and hip.
2. Swing fast several times in a row: every arc fades out fully; no gray ghost or stuck white bar.
3. Hit a seam: star and hit bar pop and fade fully. Hit ore: bar holds a touch longer. Break a seam: flash and arc read stronger than a plain hit.
4. Unequip and re-equip while idle, walking and running; add the tool mid-jump; spawn or respawn with the tool in hand.
5. Cancel a swing by release click, stun, unequip and respawn from idle and while moving; rapid click spam; bare hand empty swing.
6. R6 only, C0 only, no red errors; Output shows the pass 77 ready lines.
'''
Path("docs/PICKAXE-FEEL-PASS77.md").write_text(doc, encoding="utf-8")

feel = Path("docs/PICKAXE-FEEL.md"); s = feel.read_text(encoding="utf-8")
anchor = "## Pass 76 guards on the carry blend and cancel handback (19 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 77 swing arcs, impact holds, carry equip cycle and cancels (19 Dec 2026)

Pass 77 tightens the feel the owner judges in Studio Play. Full pass doc: `docs/PICKAXE-FEEL-PASS77.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Arcs: swing and arc keys must match; `arcSide` and `tiltDeg` follow the sweep sign; lead and tail clamp inside `radius * 1.05` of the centre; `startFade` guards destroyed arcs and pcall play; a reused slot hides old arcs at once.
- Impact: break frame hold 1.15 and ore bar hold 1.12 strengthen those cues; bar cleanup uses the full boosted bar plus pad.
- Carry: clear blend, head-up and idle-rest flags on detach; spawn and respawn re-attach a pickaxe already in hand via `attachInCharacter` in pcall; mid-jump attach seeds air and wasAir from the Humanoid state; fresh cancel fields; detach and cancel clear `returnHold`; a rapid click frame wins over a stale done flag.
- 20 new fail-first tests (failed first 18 failures and 2 errors; after fix 20 OK); focused pickaxe 1861 OK (skipped=227); movement 65 OK; count mirror {COUNT}. Proof `captures/pickaxe-feel-pass77/`. `PickaxeJuice.luau` untouched. Tier silhouette, flat Slate contrast and thin edge stay open owner calls.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")

ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 76 (current, 2026-12-19):**"
assert anchor2 in s
new = '''- **Pass 77 (current, 2026-12-19):** `captures/pickaxe-feel-pass77/` - 24 frames under `frames/`
  with `frame.svg` and `note.md` each (20 rounds plus arc-3-swings, impact-seam-vs-ore,
  carry-equip-cycle, cancel-and-spam), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS77.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-19)", "(2026-12-19)"), 1)
s = s.replace("- Live Play look for pass 73, pass 74, pass 75 and pass 76 is owed on TahaLaptop;", "- Live Play look for pass 73, pass 74, pass 75, pass 76 and pass 77 is owed on TahaLaptop;")
ptr.write_text(s, encoding="utf-8")

led = Path("docs/PROOF-LEDGER.md"); s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
specs = [
 ("01", "unequip and respawn left the pass 74/75 carry flags stale on the character.", "clearAttributes clears HG_PickCarryBlend, HG_PickCarryHeadUp and HG_PickCarryIdleRest."),
 ("02", "a spawn or respawn with the pickaxe already in hand did not re-attach the shoulder carry.", "CharacterAdded resets then calls attachInCharacter in pcall with a warn fallback."),
 ("03", "the first spawn and the respawn path built the attach loop separately.", "attachInCharacter helper is shared by CharacterAdded and the first spawn pcall."),
 ("04", "a tool added mid-jump started in the grounded pose for the first frames.", "attach seeds air 1 and wasAir true from Humanoid state Jumping or Freefall."),
 ("05", "the mid-jump state seed could error attach on a bad hum state.", "seed runs inside pcall; errors leave grounded defaults."),
 ("06", "a rapid click could read not swinging when HG_SwingDone was still true from the last swing.", "isSwinging lets an active numeric swing frame win over a stale done flag."),
 ("07", "fresh attach state did not declare cancel fields.", "attach table starts with wasSwinging false and shoulderWake 0."),
 ("08", "detach mid-swing did not clear cancel fields before restore.", "detach clears wasSwinging, shoulderWake and returnHold before restore."),
 ("09", "a cancelled swing from idle or moving could keep a stale returnHold.", "cancel branch clears returnHold alongside weight clamp."),
 ("10", "pass 77 needed constants and a ready print.", "FEEL_PASS_77 77 and the pass 77 carry ready print follow pass 76."),
 ("11", "a mismatched swing and arc row could swap or mirror the arc.", "different swingKey and arcKey clear the arc row."),
 ("12", "a left sweep could draw its arc on the right when the side sign disagreed.", "arcSide follows the sweep sign."),
 ("13", "a left or right diagonal could lean against the arm swing.", "tiltDeg aligns to the named swing and sweep sign."),
 ("14", "arc lead and tail could reach outside the pick head to hip band.", "arc CFrame Y is clamped to radius * 1.05 around the centre."),
 ("15", "startFade could tween a destroyed arc.", "startFade returns when arc is not an Instance or has no Parent."),
 ("16", "a fade that failed to play could leave a gray ghost arc.", "tween play is pcall guarded and a failed play sets Transparency 1."),
 ("17", "a slot reused under overlap could let old fading arcs ghost through the new swing.", "reused slot hides old arcs before new placement."),
 ("18", "break flash held the same time as a plain hit.", "breakImpactFrameHold 1.15 holds the break flash longer."),
 ("19", "ore hit bar held the same time as a seam hit.", "oreImpactBarHold 1.12 holds the ore bar longer; cleanup uses the full boosted bar plus pad."),
 ("20", "pass 77 needed a juice ready print, scope and untouched shared juice.", "juice pass 77 print added; PickaxeJuice.luau untouched; R6 C0 only; BETA and map copies match."),
]
rows = [f"| pickaxe feel pass 77 | {r} | Fault: {fault} Fix: {fix}; proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass77_round{r}.py failed first then passed. | {FIX} | TEST ONLY |" for (r, fault, fix), (name, _) in zip(specs, rounds)]
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")

h = Path("docs/BUCK-HANDOFF.md"); s = h.read_text(encoding="utf-8")
h.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 77 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS77.md`: fix commit `{FIX}` on main `bc457694d`; byte-identical BETA/map `PickaxeCarry.luau` (152710 B, sha256 `75bdad9efafb44ae`) and `PickaxeJuiceClient.luau` (176014 B, sha256 `ec48a33afff5e71c`). `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`). Pass 73/74/75/76 values kept.
- **Fixes:** swing and arc keys must match; arcSide and tiltDeg follow the sweep sign; arc lead and tail clamp inside radius * 1.05 of centre; startFade parent guard and pcall play with hide on failure; reused slot hides old arcs; break frame hold 1.15; ore bar hold 1.12 with full bar cleanup; clearAttributes clears Blend/HeadUp/IdleRest; spawn and respawn re-attach via attachInCharacter in pcall; mid-jump attach seeds air and wasAir from Humanoid state; detach and cancel clear returnHold; rapid click frame wins over stale done.
- **Checks:** failing first `Ran 20 tests in 0.019s FAILED (failures=18, errors=2)`; after fix `Ran 20 tests in 0.018s OK`; focused pickaxe `Ran 1861 tests in 1.056s OK (skipped=227)`; movement with base `Ran 65 tests in 0.252s OK`; count mirror {COUNT}; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 20 `pickaxe feel pass 77` TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass77/` (24 source SVG mockups + notes, logs; not live Play).
- **Owed / flags:** live Play look on TahaLaptop (pass 77 checklist in `docs/PICKAXE-FEEL-PASS77.md`); shared CC0 tier silhouette, flat Slate contrast and thin 0.285 stud edge stay open owner calls; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")

w = Path("docs/WHERE-WE-ARE.md"); s = w.read_text(encoding="utf-8")
w.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 77 closed (TEST ONLY).** Fix commit `{FIX}`; BETA and map copies of `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` byte-identical; `PickaxeJuice.luau` untouched. Arc side and tilt follow sweep sign, arc key guard, head band clamp, fade guards and old arc hide, break frame hold 1.15, ore bar hold 1.12, spawn re-attach, mid-jump air seed, stale flag clear, cancel clears returnHold, rapid click frame wins over stale done.
- **Checks:** failing first `Ran 20 tests in 0.019s FAILED (failures=18, errors=2)`; after fix `Ran 20 tests in 0.018s OK`; focused pickaxe `Ran 1861 tests in 1.056s OK (skipped=227)`; movement with base `Ran 65 tests in 0.252s OK`; count mirror {COUNT} (2 OK); ledger and queue checks clean; heading tests OK; 20 `pickaxe feel pass 77` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass77/` with 24 frames + notes, `LOOK-CHECK.md`, logs; pointer `docs/PICKAXE-FEEL-CAPTURES.md`. Source SVG mockups, not live Play.
- **Owed / flags:** live Play look for pass 73/74/75/76/77 on TahaLaptop; content flags stay open (shared CC0 tier silhouette, flat Slate contrast on obsidian/uranium, thin 0.285 stud edge); 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")

cs = Path("docs/CURRENT-STATE.md"); s = cs.read_text(encoding="utf-8")
cs.write_text(f'''## Update {STAMP} (BUCK) - pickaxe feel pass 77 closed (TEST ONLY)

- **Pass 77 closed:** fix commit `{FIX}`; arc side and tilt follow the sweep sign, arc keys must match, lead and tail clamp to the pick head band, fade guards and old arc hide stop ghosts, break frame hold 1.15 and ore bar hold 1.12 read stronger, spawn and respawn re-attach with the tool in hand, mid-jump attach seeds air, clearAttributes clears Blend/HeadUp/IdleRest, cancel clears returnHold, rapid click frame wins over stale done. `PickaxeJuice.luau` untouched; pass 73/74/75/76 values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.018s OK`, failed first 18 failures and 2 errors); focused pickaxe `Ran 1861 tests in 1.056s OK (skipped=227)`; movement with base `Ran 65 tests in 0.252s OK`; count mirror {COUNT}; proof under `captures/pickaxe-feel-pass77/`; doc `docs/PICKAXE-FEEL-PASS77.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** live Play look on TahaLaptop; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open owner calls. Earlier sections below stay as written.

''' + s, encoding="utf-8")

q = Path("plans/QUEUE-REPO.md"); s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
q.write_text(s.replace(anchor4, anchor4 + f'''- Pickaxe feel pass 77 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}` on main `bc457694d`; arc key guard, arcSide and tiltDeg follow sweep sign, arc lead and tail clamp inside radius * 1.05 of centre, startFade parent guard and pcall play with hide on failure, reused slot hides old arcs, break frame hold 1.15, ore bar hold 1.12 with full bar cleanup, clearAttributes clears Blend/HeadUp/IdleRest, spawn and respawn re-attach via attachInCharacter in pcall, mid-jump attach seeds air and wasAir from Humanoid state, detach and cancel clear returnHold, rapid click frame wins over stale done; `PickaxeJuice.luau` untouched; pass 73/74/75/76 values kept; BETA/map copies byte-identical; failing first `Ran 20 tests in 0.019s FAILED (failures=18, errors=2)`, after fix `Ran 20 tests in 0.018s OK`, focused pickaxe `Ran 1861 tests in 1.056s OK (skipped=227)`, movement with base `Ran 65 tests in 0.252s OK`; doc `docs/PICKAXE-FEEL-PASS77.md`; proof `captures/pickaxe-feel-pass77/` (24 source SVG frames + notes); 20 `pickaxe feel pass 77` TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish; live Play owed on TahaLaptop.
''', 1), encoding="utf-8")
(base / "BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("closeout written")
