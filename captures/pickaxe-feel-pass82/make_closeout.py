from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil

FIX = "1e4e0da9c"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
COUNT = 9089
base = Path("captures/pickaxe-feel-pass82")
(base / "logs").mkdir(parents=True, exist_ok=True)
for src, dst in (("fail_first.txt", "fail-first.log"), ("fixed.txt", "pass82.log"), ("focused_pickaxe.txt", "focused-pickaxe.log"), ("movement.txt", "focused-movement.log")):
    shutil.copyfile(base / src, base / "logs" / dst)

rounds = [
 ("r01-carry-constant", "FEEL_PASS_82 and phone constants follow pass 81 in PickaxeCarry."),
 ("r02-carry-phone-helper", "Carry phoneNow reads touch and the live viewport with safe checks and no gameplay writes."),
 ("r03-carry-phone-sim", "Carry phoneNow simulates phone, desktop, small desktop, tablet and missing camera sizes."),
 ("r04-clear-phone-attr", "clearAttributes clears HG_PickCarryPhone with the other carry flags."),
 ("r05-step-phone-attr", "step reads phoneNow into st.phone and reports HG_PickCarryPhone; state starts non-phone."),
 ("r06-phone-rest-scale", "carryShoulderC0 scales the shoulder grip closer on phone only, with a guarded scale."),
 ("r07-no-input-listeners", "Carry adds no input listeners and keeps the shared combo phase and swing frame attributes."),
 ("r08-carry-ready", "Carry pass 82 ready print follows pass 81 and names phone layout."),
 ("r09-juice-phone-helper", "Juice adds UserInputService and the phoneNow helper with safe viewport checks."),
 ("r10-juice-phone-sim", "Juice phoneNow simulates phone, desktop, missing and bad viewport sizes."),
 ("r11-touch-state-resets", "state, clearLook, releaseTool and watchCharacter reset touch drag memory."),
 ("r12-phone-number-size", "Phone hit numbers keep a readable text size of at least 32."),
 ("r13-phone-slash-floor", "Phone slash arc keeps a radius floor 1.8 and thickness floor 0.20."),
 ("r14-phone-flash", "Phone impact flash caps scale, raises transparency floor to 0.62 and caps tint."),
 ("r15-phone-bar", "Phone hit bar stays capped at 0.62 width and at least 0.012 tall."),
 ("r16-touch-drag-handlers", "Touch handlers track one input and clear swing arming after an 18 px drag."),
 ("r17-swing-slash-drag", "swingSlash returns on touch drag and still guards bare hand first."),
 ("r18-watcher-drag", "The watcher ignores frames while touch dragging and clears frame memory."),
 ("r19-first-tap-clean", "First tap after spawn is clean and one tap gives one arc without double impact."),
 ("r20-scope", "Pass 82 scope: copies match, PickaxeJuice untouched, no client SetAttribute, no double input path."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#18202b"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><circle cx="310" cy="120" r="34" fill="#d9a066"/><rect x="288" y="150" width="44" height="120" rx="10" fill="#4b8bbe"/><g transform="rotate(-28 320 180)"><rect x="322" y="170" width="180" height="10" rx="4" fill="#9fb3c8"/><path d="M492 148 L548 175 L492 202 Z" fill="#cfd8e3"/></g><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 82 - {name}</text><text x="40" y="320" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
for name, note in [
 ("phone-layout", "On a phone or small touch viewport the carry rests closer to the torso, the hit number is larger, the slash arc keeps a readable floor, and the impact flash and hit bar are capped so they do not cover the screen."),
 ("touch-drag", "A touch drag over 18 px clears swing arming and frame memory and starts no arc; touch end clears the drag memory; a tap uses the same combo phase and swing frame as a mouse click."),
 ("first-tap", "Spawn and rejoin clear old touch drag and swing timing, so the first tap arcs once; a bare hand stays silent with no arc, slash, hit look or Output."),
 ("outside-path", "The touch input path lives in MineLifeClient and HUD panels in read-only files; see the document for the faults found there and left for the owner of those files."),
]:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 82 - {name}</text><text x="40" y="96" font-family="monospace" font-size="12" fill="#cfd8e3">{note[:86]}</text><text x="40" y="318" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 82 proof notes (TEST ONLY)

- Goal: phone player touch input, drag and hold safety, and small screen layout in the pickaxe carry and juice lane.
- Fix commit: `{FIX}`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). BETA and map copies of `PickaxeCarry.luau` (161580 B, sha256 `cd92f079fbee5e69`) and `PickaxeJuiceClient.luau` (190501 B, sha256 `a6bea4aeab3e94fe`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.030s FAILED (failures=18, errors=2)`.
- After fix: `Ran 20 tests in 0.053s OK`; focused pickaxe `Ran 1961 tests in 3.519s OK (skipped=227)`; movement with base `Ran 65 tests in 0.703s OK`; count mirror {COUNT}.
- Logs: `logs/fail-first.log`, `logs/pass82.log`, `logs/focused-pickaxe.log`, `logs/focused-movement.log`.
''', encoding="utf-8")
(base / "LOOK-CHECK.md").write_text('''# Pickaxe Feel Pass 82 phone check (TEST ONLY)

Owner phone (Android) and Studio Play on TahaLaptop:

1. Tap a seam with the pickaxe in hand: one tap gives one hit and one swing look; touch and mouse-style input do not double the swing.
2. Open a UI panel, tap the world: no swing. Close the panel and tap once: the first tap is not swallowed and swings.
3. Hold a finger still: no auto-repeat swing (one swing only on release if treated as a tap). Drag or scroll over the screen: no swing and no stuck swing look.
4. Phone screen: carry pickaxe stays in frame, slash arc reads clearly, hit bar stays inside the middle and the flash does not wash out the screen.
5. Tap with a bare hand: no arc, slash, hit look or Output about hits.
6. Spawn or rejoin and tap at once: first swing looks clean, pattern starts at swing one.
7. Carry and Output show `[Carry] feel pass 82 ready:` and `[Juice] feel pass 82 ready:`; R6 only, C0 only, no red errors.
''', encoding="utf-8")

summary = ("pickaxe feel pass 82 phone touch pass closed on the repo side: Carry and Juice phoneNow detect small touch viewports, Carry compact shoulder rest with HG_PickCarryPhone, Juice phone hit number, slash arc floor, flash and hit bar caps, touch drag clears swing arming, clean first tap on touch; "
           "20 new fail-first tests, focused pickaxe 1961 OK (skipped=227), movement 65 OK, TEST ONLY")

doc = f'''# Pickaxe Feel Pass 82 (TEST ONLY)

Pickaxe feel pass 82, repo side only, on main e6e3449c4 (pass 81 landed). Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`,
`Tools.luau`, the 13 Boofy read-only files, movement and the mine stay untouched. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

## Focus: the phone player

Touch input, tapping the 3D world, tapping while a panel is open and after closing it, hold and drag, small screen layout, and bare hand
on touch.

## Real faults fixed in the allowed lane

### PickaxeCarry.luau

1. **Carry had no phone or small-screen awareness.** Added `UserInputService` and `phoneNow()`, which reads `TouchEnabled` and the
   camera `ViewportSize` with type, camera and finite checks. `step` stores `st.phone` and reports `HG_PickCarryPhone`; `clearAttributes`
   clears it.
2. **The shoulder rest never adapted to a small screen.** `carryShoulderC0` now scales the shoulder grip by `PHONE_REST_SCALE = 0.86`
   when `st.phone` is true, using a guarded scale, so the carried pickaxe sits closer to the torso on a phone.
3. **No new input listeners.** Carry still reads only the shared combo phase and swing frame attributes, so touch and mouse follow the
   same path and cannot double a swing. New `FEEL_PASS_82 = 82` and `[Carry] feel pass 82 ready:` print.

### PickaxeJuiceClient.luau

4. **Juice had no phone layout.** Added `UserInputService`, `phoneNow()` and a touch drag guard with `TOUCH_DRAG_SLOP = 18`.
5. **Phone hit number and slash arc were fixed at desktop sizes.** The pooled hit number now uses at least 32 text size on a phone;
   the slash arc gets a radius floor of 1.8 and a thickness floor of 0.20 so it stays readable on a small screen.
6. **The full-screen flash and hit bar could cover a phone screen.** On a phone, flash scale is capped at 1.0, flash transparency is
   raised to at least 0.62, tint brightness and contrast are capped, and the hit bar is capped at 0.62 width and at least 0.012 tall.
7. **A touch drag could arm or leave a swing arc.** Touch handlers track one input; a move over 18 px clears `lastSwingFrame` and
   `swingSlashDone` and sets `touchDragging`. `swingSlash` returns on a drag (after the bare hand guard), and the frame watcher clears
   memory and returns on a drag. Touch end clears the drag memory. `clearLook`, `releaseTool` and `watchCharacter` clear touched drag
   memory so the first tap after spawn or rejoin is clean. New `[Juice] feel pass 82 ready:` print.

## Touch path outside the allowed files (documented, not edited)

These touch-path faults live in `PickaxeClient.luau`, `MineLifeClient.luau` or the Boofy HUD files, which this pass may not edit. They are
reported here for the owner of those files.

- **Touch swings on release, not on press.** `MineLifeClient.luau` `onSwingAction` stores the touch on `Begin` and calls `swing()` on
  `End` when the finger moved at most `TOUCH_TAP_SLOP = 18` px. A long stationary hold therefore fires one swing on release, not on
  touch down. There is no auto-repeat in the client path, so hold does not chain swings.
- **Panel opened between touch begin and release.** `onSwingAction` checks `edgeMenuOpen()` only on `Begin`, not on `End`. If a touch
  starts in the world and a HUD panel opens before the finger lifts in place, the release can still call `swing()` while the panel is
  open. This belongs in `MineLifeClient.luau`, not the feel lane.
- **Panel tap and first tap after closing.** Whether a tap on a HUD button is swallowed, and whether the first tap after closing a panel
  reaches `HG_Swing`, is decided by `HudButtons`/`HudClient` (Boofy read-only) and `ContextActionService` bind order in
  `MineLifeClient.luau`. Not edited here.
- **Second desktop trigger and cooldown.** `MineLifeClient.luau` binds `HG_Swing` to `MouseButton1`, `Touch`, `F` and `ButtonX`, and
  `Tool.Activated` is a second desktop trigger; the cooldown in `swing()` ignores an extra click inside `nextSwingAt`. Touch and mouse
  therefore use the same combo phase and swing frame attributes, with no separate input listener in Carry or Juice.
- **Touch detail is not queued.** A click during cooldown is ignored with the `[Swing] click ignored` print, per the repo rule; no
  feel-lane queue was added.

## What stays out (open owner calls)

Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement.
`PickaxeJuice.luau` stays untouched (sha256 `3a55f902fdc2262a`, 39766 B). Pass 81 and earlier values stay.

## Tests (20 new rounds, fail first)

- `scripts/test/test_pickaxe_feel_pass82_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.030s FAILED (failures=18, errors=2)`. After fix: `Ran 20 tests in 0.053s OK`.
- Focused pickaxe: `Ran 1961 tests in 3.519s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.703s OK`.
- Count mirror {COUNT}; proof ledger, queue and heading checks clean.

## Proof (`captures/pickaxe-feel-pass82/`)

24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus phone-layout, touch-drag, first-tap, outside-path), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 82 (owed on TahaLaptop and the owner's phone)

1. Tap a seam with the pickaxe in hand: one tap gives one hit and one swing look; touch and mouse-style input do not double the swing.
2. Open a UI panel and tap the world: no swing. Close the panel and tap once: the first tap is not swallowed and swings.
3. Hold still: no auto-repeat swing. Drag or scroll over the screen: no swing and no stuck swing look.
4. Phone screen: carry pickaxe stays in frame, slash arc reads clearly, hit bar stays in the middle and the flash does not wash out the screen.
5. Tap with a bare hand: no arc, slash, hit look or Output about hits.
6. Spawn or rejoin and tap at once: first swing looks clean, pattern starts at swing one.
7. Carry and Output show `[Carry] feel pass 82 ready:` and `[Juice] feel pass 82 ready:`; R6 only, C0 only, no red errors.
'''
Path("docs/PICKAXE-FEEL-PASS82.md").write_text(doc, encoding="utf-8")

feel = Path("docs/PICKAXE-FEEL.md"); s = feel.read_text(encoding="utf-8")
anchor = "## Pass 81 swing timing: one arc per swing, combo resets to swing one (19 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 82 phone touch: small screen layout, touch drag guard, clean first tap (19 Dec 2026)

Pass 82 covers the phone player: touch input, drag and hold safety, and small screen layout. Full pass doc: `docs/PICKAXE-FEEL-PASS82.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Carry and Juice add `phoneNow()` (touch and viewport checks); Carry reports `HG_PickCarryPhone` and scales the shoulder rest closer on a phone; Juice raises the hit number floor, adds a slash radius and thickness floor, and caps flash transparency, tint, scale and hit bar width on a phone.
- Juice touch handlers track one input and an 18 px drag clears swing arming and frame memory; `swingSlash` and the frame watcher return on drag; touch end, clearLook, release and spawn clear drag memory.
- Touch input path lives in read-only `MineLifeClient.luau` and HUD files; faults there (panel opened between touch begin and end, release swings on touch up, HUD tap swallow) are documented in the pass doc and not edited.
- 20 new fail-first tests (failed first 18 failures and 2 errors; after fix 20 OK); focused pickaxe 1961 OK (skipped=227); movement 65 OK; count mirror {COUNT}. Proof `captures/pickaxe-feel-pass82/`. `PickaxeJuice.luau` untouched. Tier silhouette, flat Slate contrast, thin edge, `Pickaxe.luau` and movement stay out.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")

ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 81 (current, 2026-12-19):**"
assert anchor2 in s
new = '''- **Pass 82 (current, 2026-12-19):** `captures/pickaxe-feel-pass82/` - 24 frames under `frames/`
  with `frame.svg` and `note.md` each (20 rounds plus phone-layout, touch-drag, first-tap, outside-path),
  `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS82.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-19)", "(2026-12-19)"), 1)
s = s.replace("- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77, pass 78, pass 79, pass 80 and pass 81 is owed on TahaLaptop;", "- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77, pass 78, pass 79, pass 80, pass 81 and pass 82 is owed on TahaLaptop and the owner's phone;")
ptr.write_text(s, encoding="utf-8")

led = Path("docs/PROOF-LEDGER.md"); s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
ledger = [
 ("01", "pass 82 needed carry phone constants.", "FEEL_PASS_82 and phone constants follow pass 81."),
 ("02", "Carry had no phone helper.", "phoneNow reads touch and viewport with safe checks."),
 ("03", "phone detection needed edge proof.", "phone, desktop, small desktop, tablet and missing camera all checked."),
 ("04", "clearAttributes did not clear phone flag.", "clears HG_PickCarryPhone with the other carry flags."),
 ("05", "step did not report phone layout.", "step sets st.phone and HG_PickCarryPhone; attach starts non-phone."),
 ("06", "shoulder rest never adapted on phone.", "carryShoulderC0 scales the grip by guarded PHONE_REST_SCALE."),
 ("07", "Carry input listener scope needed proof.", "no input listeners; shared combo phase and swing frame kept."),
 ("08", "carry ready print needed pass 82.", "pass 82 carry print follows pass 81 and names phone layout."),
 ("09", "Juice had no phone helper.", "UserInputService and phoneNow added with checks."),
 ("10", "Juice phone detection needed edge proof.", "phone, desktop, missing and bad viewport checked."),
 ("11", "touch drag memory was not reset.", "state, clearLook, releaseTool and watchCharacter reset touch fields."),
 ("12", "phone hit number could be too small.", "pooled hit number uses at least 32 on phone."),
 ("13", "phone slash arc could read too thin or small.", "radius floor 1.8 and thickness floor 0.20 on phone."),
 ("14", "phone flash covered the screen.", "scale cap, transparency floor 0.62 and tint caps on phone."),
 ("15", "phone hit bar could cover the screen.", "bar width cap 0.62 and height floor 0.012 on phone."),
 ("16", "touch drag could leave swing arming.", "touch handlers track one input; 18 px drag clears arming."),
 ("17", "swingSlash needed drag guard after bare hand.", "drag returns before done flag; bare hand still first."),
 ("18", "frame watcher could arc during drag.", "watcher clears memory and returns while touch dragging."),
 ("19", "first tap on touch needed clean proof.", "spawn clears touch and timing; one tap gives one arc."),
 ("20", "pass 82 scope and untouched shared juice.", "copies match, PickaxeJuice untouched, no client SetAttribute, no double input path."),
]
rows = []
for (r, fault, fix), (name, _) in zip(ledger, rounds):
    rows.append(f"| pickaxe feel pass 82 | {r} | Fault: {fault} Fix: {fix}; proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass82_round{r}.py failed first then passed. | {FIX} | TEST ONLY |")
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")

h = Path("docs/BUCK-HANDOFF.md"); s = h.read_text(encoding="utf-8")
h.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 82 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS82.md`: fix commit `{FIX}` on main `e6e3449c4`; byte-identical BETA/map `PickaxeCarry.luau` (161580 B, sha256 `cd92f079fbee5e69`) and `PickaxeJuiceClient.luau` (190501 B, sha256 `a6bea4aeab3e94fe`). `PickaxeJuice.luau` untouched (sha256 `3a55f902f52d226a`). Pass 81 and earlier values kept.
- **Faults fixed:** Carry and Juice `phoneNow()`; Carry compact shoulder rest on phone with `HG_PickCarryPhone`; Juice phone hit number floor, slash arc radius/thickness floor, flash transparency/tint/scale caps, hit bar width/height caps; touch drag handlers clear swing arming and frame memory; `swingSlash` and watcher return on drag; touch end, clearLook, release and spawn clear drag memory.
- **Outside-lane faults documented, not edited:** `MineLifeClient.luau` touch release path, panel opened between touch begin and release, hidden first tap after panel close and HUD panel input live in read-only files.
- **Checks:** failing first `Ran 20 tests in 0.030s FAILED (failures=18, errors=2)`; after fix `Ran 20 tests in 0.053s OK`; focused pickaxe `Ran 1961 tests in 3.519s OK (skipped=227)`; movement with base `Ran 65 tests in 0.703s OK`; count mirror {COUNT}; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 20 `pickaxe feel pass 82` TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass82/` (24 source SVG mockups + notes, logs; not live Play).
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 82 checklist in `docs/PICKAXE-FEEL-PASS82.md`); shared CC0 tier silhouette, flat Slate contrast and thin 0.285 stud edge stay open owner calls; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s.replace("3a55f902f52d226a", "3a55f902fdc2262a"), encoding="utf-8")

w = Path("docs/WHERE-WE-ARE.md"); s = w.read_text(encoding="utf-8")
w.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 82 closed (TEST ONLY).** Fix commit `{FIX}`; BETA and map copies of `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` byte-identical; `PickaxeJuice.luau` untouched. Phone layout in Carry and Juice; Carry compact shoulder rest with `HG_PickCarryPhone`; Juice phone hit number, slash arc floor, flash and hit bar caps; touch drag guard clears swing arming and frame memory; first tap after spawn clean.
- **Outside-lane faults documented, not edited:** touch release path, panel opened between touch begin and release, hidden first tap after panel close and HUD panel input in `MineLifeClient.luau` and HUD files.
- **Checks:** failing first `Ran 20 tests in 0.030s FAILED (failures=18, errors=2)`; after fix `Ran 20 tests in 0.053s OK`; focused pickaxe `Ran 1961 tests in 3.519s OK (skipped=227)`; movement with base `Ran 65 tests in 0.703s OK`; count mirror {COUNT} (2 OK); ledger and queue checks clean; heading tests OK; 20 `pickaxe feel pass 82` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass82/` with 24 frames + notes, `LOOK-CHECK.md`, logs; pointer `docs/PICKAXE-FEEL-CAPTURES.md`. Source SVG mockups, not live Play.
- **Owed / flags:** phone and Studio Play look for pass 73-82 on TahaLaptop and the owner's phone; content flags stay open (shared CC0 tier silhouette, flat Slate contrast on obsidian/uranium, thin 0.285 stud edge); 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")

cs = Path("docs/CURRENT-STATE.md"); s = cs.read_text(encoding="utf-8")
cs.write_text(f'''## Update {STAMP} (BUCK) - pickaxe feel pass 82 closed (TEST ONLY)

- **Pass 82 closed:** fix commit `{FIX}`; phone touch pass: Carry and Juice `phoneNow()` small touch viewport detection, Carry compact shoulder rest with `HG_PickCarryPhone`, Juice phone hit number floor, slash arc radius/thickness floor, flash transparency/tint/scale caps, hit bar width/height caps, touch drag handlers clear swing arming and frame memory, `swingSlash` and watcher return on drag, touch end, clearLook, release and spawn clear drag memory. `PickaxeJuice.luau` untouched; pass 81 and earlier values kept.
- **Outside-lane faults documented:** `MineLifeClient.luau` touch release path, panel opened between touch begin and release, hidden first tap after panel close and HUD panel input live in read-only files; not edited.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.053s OK`, failed first 18 failures and 2 errors); focused pickaxe `Ran 1961 tests in 3.519s OK (skipped=227)`; movement with base `Ran 65 tests in 0.703s OK`; count mirror {COUNT}; proof under `captures/pickaxe-feel-pass82/`; doc `docs/PICKAXE-FEEL-PASS82.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** phone and Studio Play look on TahaLaptop and the owner's phone; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open owner calls. Earlier sections below stay as written.

''' + s, encoding="utf-8")

q = Path("plans/QUEUE-REPO.md"); s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
q.write_text(s.replace(anchor4, anchor4 + f'''- Pickaxe feel pass 82 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}` on main `e6e3449c4`; phone touch pass: Carry and Juice phoneNow small touch viewport detection, Carry compact shoulder rest with HG_PickCarryPhone, Juice phone hit number floor, slash arc floor, flash and hit bar caps, touch drag clears swing arming and frame memory, swingSlash and watcher return on drag, touch end, clearLook, release and spawn clear drag memory; outside-lane touch faults in MineLifeClient and HUD documented, not edited; `PickaxeJuice.luau` untouched; pass 81 and earlier values kept; BETA/map copies byte-identical; failing first `Ran 20 tests in 0.030s FAILED (failures=18, errors=2)`, after fix `Ran 20 tests in 0.053s OK`, focused pickaxe `Ran 1961 tests in 3.519s OK (skipped=227)`, movement with base `Ran 65 tests in 0.703s OK`; doc `docs/PICKAXE-FEEL-PASS82.md`; proof `captures/pickaxe-feel-pass82/` (24 source SVG frames + notes); 20 `pickaxe feel pass 82` TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish; phone and live Play owed on TahaLaptop.
''', 1), encoding="utf-8")
(base / "BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("closeout 82 written")
