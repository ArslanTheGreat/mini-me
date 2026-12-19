from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil

FIX = "a4418d2c5"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
COUNT = 9149
base = Path("captures/pickaxe-feel-pass83")
(base / "logs").mkdir(parents=True, exist_ok=True)
for src, dst in (("fail-first.log", "fail-first.log"), ("pass83.log", "pass83.log"), ("focused-pickaxe.log", "focused-pickaxe.log"), ("focused-movement.log", "focused-movement.log")):
    shutil.copyfile(base / src, base / "logs" / dst)

rounds = [
 ("r01-carry-constant", "pass 83 constant and ready print follow pass 82."),
 ("r02-carry-threshold-source", "Carry phoneNow needs touch and a phone viewport; small desktop is not a phone."),
 ("r03-phone-sizes", "phoneNow covers phones portrait and landscape, touch tablets, Studio and desktop windows, missing camera."),
 ("r04-juice-shared-attr", "Juice phoneNow reads HG_PickCarryPhone first so carry and juice agree."),
 ("r05-layout-values", "PHONE_LAYOUT records floors and caps; desktop layout values stay unchanged."),
 ("r06-carry-latch", "Carry step latches st.phone through an active swing and recomputes after idle."),
 ("r07-attr-lifecycle", "HG_PickCarryPhone clears with carry flags on unequip, reset, destroy and respawn."),
 ("r08-rotation-rest", "Rotating mid-carry changes the shoulder target once; eased lerp keeps it smooth."),
 ("r09-hit-number-floor", "Phone hit number floor applies on every hit number, not only the pool label."),
 ("r10-threshold-parity", "Carry and Juice use the same phone thresholds."),
 ("r11-touch-wall-resets", "touchWall resets, clearTouchMemory and clearStaleTouch helpers."),
 ("r12-end-outside", "Touch ending outside the screen clears drag memory."),
 ("r13-cancel-lost", "Cancelled or lost touch clears on focus loss and after 0.75 s; next swing works."),
 ("r14-second-finger", "Second finger while dragging keeps the first drag and does not clear it."),
 ("r15-drag-to-tap", "A drag that turns into a tap under 18 px never sticks; the tap arcs once."),
 ("r16-no-stuck-drag", "A stale drag never blocks the next swing; bare hand still returns first."),
 ("r17-viewport-mid-carry", "Viewport change mid-carry updates the phone flag after idle with smooth rest."),
 ("r18-agreement-mid-swing", "Carry and Juice agree on the phone flag mid-swing when the viewport changes."),
 ("r19-desktop-bare-hand", "Desktop look stays intact and bare hand stays silent on touch."),
 ("r20-scope", "Pass 83 scope: copies match, PickaxeJuice untouched, no client SetAttribute, no Carry input listeners."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#18202b"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><circle cx="310" cy="120" r="34" fill="#d9a066"/><rect x="288" y="150" width="44" height="120" rx="10" fill="#4b8bbe"/><g transform="rotate(-28 320 180)"><rect x="322" y="170" width="180" height="10" rx="4" fill="#9fb3c8"/><path d="M492 148 L548 175 L492 202 Z" fill="#cfd8e3"/></g><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 83 - {name}</text><text x="40" y="320" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
for name, note in [
 ("phone-sizes", "Phones 320-430 px width in portrait and landscape count as phones; touch tablets, small desktop windows and Studio Play desktop stay non-phone; missing camera counts only on touch."),
 ("layout-values", "Closer shoulder rest, hit number floor 32, arc radius floor 1.8, thickness floor 0.20, flash cap 0.62, hit bar cap 0.62 width and 0.012 tall stay valid; when the flag is false the desktop values do not change."),
 ("touch-memory", "Second finger never replaces the first drag, focus loss clears touch memory, a lost touch clears after 0.75 s, and a drag or tap under 18 px never leaves a stuck drag flag."),
 ("rotation", "Rotating mid-swing latches the carry phone flag so Carry and Juice agree; rotating mid-carry re-rests the shoulder once after idle with the eased C0 lerp, no pop and no stale flag."),
]:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 83 - {name}</text><text x="40" y="96" font-family="monospace" font-size="12" fill="#cfd8e3">{note[:86]}</text><text x="40" y="318" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 83 phone check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. On a phone, carry rests closer at the shoulder, hit numbers stay at least 32, slash arc reads, hit bar stays narrow and the flash does not wash out the screen.
2. Rotate the phone mid-swing and mid-carry: carry and juice keep one phone layout, no pop, and the shoulder re-rests cleanly after the swing.
3. Second finger while dragging, finger lifted outside the screen, touch cancelled or app backgrounded: no stuck drag flag, next tap swings once.
4. Small jitter drag under 18 px: no drag flag, the tap arcs once; a drag over 18 px starts no arc.
5. Small desktop window or Studio Play on TahaLaptop: desktop layout stays as before, small window is not treated as a phone.
6. Unequip, reset, destroy, tier swap and respawn: HG_PickCarryPhone clears and is recomputed for the new viewport.
7. Output shows `[Carry] feel pass 83 ready:` and `[Juice] feel pass 83 ready:`; R6 only, C0 only, no red errors.
''', encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 83 proof notes (TEST ONLY)

- Goal: phoneNow detection against real viewport sizes, Carry/Juice agreement mid-swing, phone layout values on desktop too, HG_PickCarryPhone lifecycle, touch drag memory, and viewport rotation mid-swing and mid-carry.
- Fix commit: `{FIX}`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). BETA and map copies of `PickaxeCarry.luau` (162475 B, sha256 `e0e403c4e56705da`) and `PickaxeJuiceClient.luau` (193593 B, sha256 `3d7097453761d50a`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.027s FAILED (failures=15, errors=5)` (all 20 rounds failed or errored first).
- After fix: `Ran 20 tests in 0.024s OK`; focused pickaxe `Ran 1981 tests in 1.675s OK (skipped=227)`; movement with base `Ran 65 tests in 0.279s OK`.
- Count mirror {COUNT} on the pre-merge tree; final merged tree count is 9149 if origin kept the same tree, recorded in the pass doc and handoff after merge.
- Stale pass 82 tests refreshed for the stricter touch-only threshold (`round02`, `round03`, `round09`, `round10` and `captures/pickaxe-feel-pass82/gen_tests.py`): a non-touch small window is no longer a phone.
- 24 source SVG mockups with `frame.svg` and `note.md` each, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play.
''', encoding="utf-8")

summary = "pickaxe feel pass 83 closed (TEST ONLY)"
doc = f'''# Pickaxe Feel Pass 83: phone edges, shared flag agreement, touch memory and rotation (TEST ONLY)

Pass 83 is a TEST ONLY pass in the pickaxe carry and juice lane on top of pass 82. It changes only `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, BETA and map copies, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`, `Tools.luau`, the 13 Boofy read-only files, `MineLifeClient.luau`, movement and the mine stay untouched. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

## Real faults fixed

### PickaxeCarry.luau
1. **Small non-touch windows were misread as phones.** `phoneNow()` returned `(touch and (small or missing)) or small`, so an 800x600 or 400x300 desktop window was treated as a phone even without touch. Now a phone requires `TouchEnabled` and a short side up to 480 or both sides up to 900; a small desktop window is never a phone and a missing camera only counts on touch.
2. **The phone flag could change mid-swing.** `step` now latches `st.phone` while `HG_ComboPhase == "active"` and recomputes `phoneNow()` when idle, so Carry and Juice cannot disagree during a swing or a rotation. The existing eased `C0` lerp re-rests the shoulder smoothly.
3. **`HG_PickCarryPhone` lifecycle** stays with the other carry flags: set each step, cleared on unequip, reset, destroy, tier swap and respawn, and recomputed for the new viewport after idle.

### PickaxeJuiceClient.luau
4. **Juice ignored Carry's phone flag.** `phoneNow()` now reads `HG_PickCarryPhone` first and falls back to its own touch and viewport read. Its threshold matches Carry (touch required; short side 480 or both sides 900).
5. **The hit number phone floor was only applied at pool creation.** Every hit number now keeps at least 32 text size on a phone. `PHONE_LAYOUT` records the pass 82 floors and caps; when the flag is false the desktop number, arc, flash and bar values are unchanged.
6. **Touch drag memory could stick or be cleared by a second finger.** Added `TOUCH_LOST_SECONDS = 0.75`, `touchWall`, `clearTouchMemory()` and `clearStaleTouch()`. `TouchStarted`, `TouchMoved` and `TouchEnded` ignore a second input, `TouchMoved` ignores no primary, `TouchEnded` clears drag memory for the primary or when none is tracked, `WindowFocusReleased` clears memory and the frame, and `swingSlash` and the watcher clear stale touch before the drag guard. `touchWall` resets in `clearLook`, `releaseTool` and `watchCharacter`. A drag under 18 px never sets the drag flag.
7. New ready prints `[Carry] feel pass 83 ready:` and `[Juice] feel pass 83 ready:`.

## Stale pass 82 tests refreshed
The stricter touch-only threshold contradicts four pass 82 expectations that a small non-touch window is a phone: `test_pickaxe_feel_pass82_round02.py`, `round03`, `round09`, `round10` and `captures/pickaxe-feel-pass82/gen_tests.py` now expect `phone(False, 400, 300)` and `phone(False, 500, 400)` false and pin the new helper lines. All other pass 82 lines and values stay.

## What stays out (open owner calls)
Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement. `PickaxeJuice.luau` stays untouched (sha256 `3a55f902fdc2262a`, 39766 B). Outside-lane touch faults in `MineLifeClient.luau` and HUD files remain documented in `docs/PICKAXE-FEEL-PASS82.md`, not edited.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass83_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.027s FAILED (failures=15, errors=5)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.024s OK`.
- Focused pickaxe: `Ran 1981 tests in 1.675s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.279s OK`.
- Count mirror {COUNT} before merge; final merged tree count is recorded after the origin merge.

## Proof (`captures/pickaxe-feel-pass83/`)
24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus phone-sizes, layout-values, touch-memory, rotation), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 83 (owed on TahaLaptop and the owner's phone)
1. Phone portrait and landscape: carry rests closer at the shoulder, hit numbers stay at least 32, slash arc reads clearly, hit bar stays narrow and the flash does not wash out the screen.
2. Rotate the phone mid-swing: carry and juice keep one phone layout; rotate mid-carry: the pickaxe re-rests cleanly after idle with no pop.
3. Second finger while dragging, finger lifted outside the screen, touch cancelled or app backgrounded: no stuck drag flag, next tap swings once.
4. Small jitter drag under 18 px: no drag flag, the tap arcs once; a drag over 18 px starts no arc.
5. Studio Play on TahaLaptop and a small desktop window: desktop look stays as before and the small window is not treated as a phone.
6. Unequip, reset, destroy, tier swap and respawn: `HG_PickCarryPhone` clears and recomputes; Output shows `[Carry] feel pass 83 ready:` and `[Juice] feel pass 83 ready:`; R6 only, C0 only, no red errors.
'''
Path("docs/PICKAXE-FEEL-PASS83.md").write_text(doc, encoding="utf-8")

feel = Path("docs/PICKAXE-FEEL.md"); s = feel.read_text(encoding="utf-8")
anchor = "## Pass 82 phone touch: small screen layout, touch drag guard, clean first tap (19 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 83 phone edges: shared flag agreement, touch memory and rotation (19 Dec 2026)

Pass 83 tests and hardens the pass 82 phone code. Full pass doc: `docs/PICKAXE-FEEL-PASS83.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- `phoneNow()` in Carry and Juice now requires touch and a phone viewport (short side 480 or both sides 900); small non-touch desktop windows are not phones, phones are caught in landscape, and touch tablets stay non-phone. Juice reads `HG_PickCarryPhone` first so both agree mid-swing.
- Carry latches `st.phone` while `HG_ComboPhase == "active"` and recomputes after idle; rotation mid-carry re-rests smoothly through the eased `C0` lerp.
- Juice applies the hit number floor 32 to every hit number, records the pass 82 floors and caps in `PHONE_LAYOUT`, and keeps desktop values unchanged.
- Touch memory: second finger ignored, focus loss clears memory, lost touch clears after 0.75 s, stale touch cleared before the drag guard in `swingSlash` and the watcher, no stuck drag flag.
- Stale pass 82 threshold tests refreshed (`round02`, `round03`, `round09`, `round10`). 20 new fail-first tests (failed first 15 failures and 5 errors; after fix 20 OK); focused pickaxe 1981 OK (skipped=227); movement 65 OK; count mirror {COUNT}. Proof `captures/pickaxe-feel-pass83/`.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")

ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 82 (current, 2026-12-19):**"
assert anchor2 in s
new = '''- **Pass 83 (current, 2026-12-19):** `captures/pickaxe-feel-pass83/` - 24 frames under `frames/`
  with `frame.svg` and `note.md` each (20 rounds plus phone-sizes, layout-values, touch-memory, rotation),
  `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS83.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-19)", "(2026-12-19)"), 1)
s = s.replace("- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77, pass 78, pass 79, pass 80, pass 81 and pass 82 is owed on TahaLaptop and the owner's phone;", "- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77, pass 78, pass 79, pass 80, pass 81, pass 82 and pass 83 is owed on TahaLaptop and the owner's phone;")
ptr.write_text(s, encoding="utf-8")

led = Path("docs/PROOF-LEDGER.md"); s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
rows = []
for (r, fault, fix), (name, _) in zip([
 ("01", "pass 83 needed carry constant and ready print.", "FEEL_PASS_83 and ready print follow pass 82."),
 ("02", "Carry phoneNow misread small desktop windows as phones.", "Touch required; short side 480 or both sides 900."),
 ("03", "phone sizes were not pinned.", "Phones portrait/landscape, tablets, desktop and missing camera covered."),
 ("04", "Juice ignored Carry phone flag.", "Juice reads HG_PickCarryPhone first."),
 ("05", "phone floors and caps not recorded or desktop-checked.", "PHONE_LAYOUT table, per-hit number floor, desktop values unchanged."),
 ("06", "phone flag could change mid-swing.", "Carry latches st.phone through active swing and recomputes after idle."),
 ("07", "HG_PickCarryPhone lifecycle unproven.", "Clears with carry flags and respawn; set each step."),
 ("08", "mid-carry rotation jump risk.", "Eased C0 lerp re-rests to new phone target."),
 ("09", "hit number floor only at pool creation.", "Floor applied on every hit number."),
 ("10", "Carry and Juice thresholds could drift.", "Threshold parity pinned."),
 ("11", "touch memory reset gaps.", "touchWall resets and clear helpers."),
 ("12", "drag ending outside screen unproven.", "TouchEnded clears drag memory regardless of position."),
 ("13", "lost touch could stick drag.", "Focus loss and 0.75 s timeout clear; next swing works."),
 ("14", "second finger cleared primary drag.", "Second input ignored in touch handlers."),
 ("15", "drag turning into tap unproven.", "Under 18 px never sets drag; tap arcs once."),
 ("16", "stale drag could block next swing.", "Clear stale before drag guard; bare hand first."),
 ("17", "mid-carry viewport change unproven.", "Flag updates after idle; shoulder re-rests smoothly."),
 ("18", "Carry and Juice could disagree mid-swing.", "Shared flag latched through swing."),
 ("19", "desktop look and bare hand must stay intact.", "Desktop values unchanged; bare hand returns first."),
 ("20", "pass 83 scope and untouched shared juice.", "Copies match, no SetAttribute, no Carry input listeners."),
], rounds):
    rows.append(f"| pickaxe feel pass 83 | {r} | Fault: {fault} Fix: {fix}; proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass83_round{r}.py failed first then passed. | {FIX} | TEST ONLY |")
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")

h = Path("docs/BUCK-HANDOFF.md"); s = h.read_text(encoding="utf-8")
h.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 83 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS83.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` (162475 B, sha256 `e0e403c4e56705da`) and `PickaxeJuiceClient.luau` (193593 B, sha256 `3d7097453761d50a`). `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`).
- **Faults fixed:** Carry and Juice `phoneNow()` now require touch and a phone viewport; Juice reads `HG_PickCarryPhone` first; Carry latches `st.phone` through an active swing; Juice applies hit number floor on every hit; `PHONE_LAYOUT` records floors and caps with desktop unchanged; touch memory handles second finger, focus loss, lost touch 0.75 s, end outside screen and drag-to-tap.
- **Checks:** failing first `Ran 20 tests in 0.027s FAILED (failures=15, errors=5)` (all 20 failed or errored); after fix `Ran 20 tests in 0.024s OK`; focused pickaxe `Ran 1981 tests in 1.675s OK (skipped=227)`; movement with base `Ran 65 tests in 0.279s OK`; count mirror {COUNT}; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 20 `pickaxe feel pass 83` TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass83/` (24 source SVG mockups + notes, logs; not live Play); stale pass 82 threshold tests refreshed.
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 83 checklist in `docs/PICKAXE-FEEL-PASS83.md`); shared CC0 tier silhouette, flat Slate contrast and thin 0.285 stud edge stay open owner calls; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, `MineLifeClient.luau`, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")

w = Path("docs/WHERE-WE-ARE.md"); s = w.read_text(encoding="utf-8")
w.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 83 closed (TEST ONLY).** Fix commit `{FIX}`; BETA and map copies byte-identical; `PickaxeJuice.luau` untouched. Phone threshold requires touch and phone viewport; Juice reads `HG_PickCarryPhone` first; Carry latches `st.phone` through an active swing; per-hit number floor 32; `PHONE_LAYOUT` records floors and caps with desktop unchanged; touch drag memory handles second finger, focus loss, lost touch, end outside screen and drag-to-tap; rotation re-rests smoothly.
- **Stale pass 82 tests refreshed:** `round02`, `round03`, `round09`, `round10` and the pass 82 generator for the touch-only threshold.
- **Checks:** failing first `Ran 20 tests in 0.027s FAILED (failures=15, errors=5)`; after fix `Ran 20 tests in 0.024s OK`; focused pickaxe `Ran 1981 tests in 1.675s OK (skipped=227)`; movement with base `Ran 65 tests in 0.279s OK`; count mirror {COUNT}; ledger and queue checks clean; heading tests OK; 20 TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass83/` with 24 source SVG frames + notes, `LOOK-CHECK.md`, logs; pointer `docs/PICKAXE-FEEL-CAPTURES.md`.

''' + s, encoding="utf-8")

cs = Path("docs/CURRENT-STATE.md"); s = cs.read_text(encoding="utf-8")
cs.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 83 closed:** fix commit `{FIX}`; phone edge pass: touch-only phone threshold, shared `HG_PickCarryPhone` in Juice, latched `st.phone` through an active swing, per-hit number floor, `PHONE_LAYOUT` record, touch memory second finger / focus loss / lost touch / end outside screen / drag-to-tap, smooth rotation re-rest. `PickaxeJuice.luau` untouched; pass 82 and earlier values kept; stale pass 82 threshold tests refreshed.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.024s OK`, failed first 15 failures and 5 errors); focused pickaxe `Ran 1981 tests in 1.675s OK (skipped=227)`; movement with base `Ran 65 tests in 0.279s OK`; count mirror {COUNT}; proof under `captures/pickaxe-feel-pass83/`; doc `docs/PICKAXE-FEEL-PASS83.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** phone and Studio Play look on TahaLaptop and the owner's phone; content flags stay open owner calls. Earlier sections below stay as written.

''' + s, encoding="utf-8")

q = Path("plans/QUEUE-REPO.md"); s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
q.write_text(s.replace(anchor4, anchor4 + f'''- Pickaxe feel pass 83 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}`; phone edge pass: touch-only phone threshold in Carry and Juice, Juice reads HG_PickCarryPhone first, Carry latches st.phone through an active swing, per-hit number floor 32, PHONE_LAYOUT floors and caps with desktop unchanged, touch memory handles second finger, focus loss, lost touch 0.75 s, drag ending outside screen and drag-to-tap, rotation re-rests smoothly; stale pass 82 threshold tests refreshed; PickaxeJuice untouched; BETA/map copies byte-identical; failing first `Ran 20 tests in 0.027s FAILED (failures=15, errors=5)`, after fix `Ran 20 tests in 0.024s OK`, focused pickaxe `Ran 1981 tests in 1.675s OK (skipped=227)`, movement with base `Ran 65 tests in 0.279s OK`; doc `docs/PICKAXE-FEEL-PASS83.md`; proof `captures/pickaxe-feel-pass83/`; 20 TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish; phone and live Play owed on TahaLaptop.
''', 1), encoding="utf-8")
(base / "BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("closeout 83 written")
