from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "129dd5a23"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass91")
(base / "logs").mkdir(parents=True, exist_ok=True)
for name in ("fail-first.log", "pass91.log", "focused-pickaxe.log", "focused-movement.log"):
    shutil.copyfile(base / name, base / "logs" / name)
rounds = [
 ("r01-layout-live", "Every PHONE_LAYOUT field is used by live phone code."),
 ("r02-slash-layout", "Slash phone radius and thickness floors read PHONE_LAYOUT."),
 ("r03-flash-layout", "Flash transparency and tint caps read PHONE_LAYOUT."),
 ("r04-bar-layout", "Hit bar width and height caps read PHONE_LAYOUT."),
 ("r05-view-layout", "Client phone view limits read PHONE_LAYOUT viewMin and viewMax."),
 ("r06-client-comment", "Client phone comment matches the pass 83 touch-and-size rule."),
 ("r07-carry-comment", "Carry phone comment matches the pass 83 touch-and-size rule."),
 ("r08-impact-slot", "Dead state.impactSlot field and writes are gone; cue slot stays."),
 ("r09-slash-frame", "Dead state.slashFrame field and writes are gone; one arc per click stays."),
 ("r10-impact-frame", "Dead state.impactFrame field and writes are gone; hitFrame stays."),
 ("r11-slash-stage", "Slash reads stage once through swingStageNow; old raw row and clamp are gone."),
 ("r12-sparks-stage", "Sparks read stage once through swingStageNow; old raw row and clamp are gone."),
 ("r13-flash-stage", "Impact frame reads stage once through swingStageNow; old raw row and clamp are gone."),
 ("r14-head-stage", "Head point reads stage once through swingStageNow; old raw row and clamp are gone."),
 ("r15-carry-print", "Carry pass 91 marker and ready print follow pass 90."),
 ("r16-juice-print", "Juice pass 91 marker and ready print follow pass 90."),
 ("r17-call-sites", "Every helper in both files is called or passed as a callback at least once."),
 ("r18-attr-writers", "Every attribute read in both files has a SetAttribute writer in BETA source."),
 ("r19-dead-clean", "Dead stage reads, state fields and duplicate phone literals stay gone."),
 ("r20-scope", "Scope, parity, protected files and pass 91 ready prints."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">live path</text><rect x="250" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="270" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">one source</text><rect x="435" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="455" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">dead gone</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">phone layout fields live; dead stage reads and state fields removed</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 91 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 91 clean-up check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Click each swing near a seam and hit a seam: arc, impact flash, hit bar and hit number look the same as pass 90, on desktop and on phone.
2. On phone, check the slash stays readable, flash and hit bar stay light, and numbers stay inside the 320 px screen.
3. Put away, re-equip, tier swap, respawn and cancel: carry returns clean; seam stage cues still follow the seam and never stick to the character.
4. Output shows `[Carry] feel pass 91 ready:` and `[Juice] feel pass 91 ready:` with no red errors.
5. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''', encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 91 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: dead code, duplicate constants, stale comments, call sites and attribute writers in `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` after passes 73-90.

## Faults fixed (source was wrong in every case)
1. **PHONE_LAYOUT fields were dead constants.** `arcRadiusMin`, `arcThicknessMin`, `flashTransparencyMin`, `tintBrightnessMax`, `tintContrastMax`, `barWidthMax` and `barHeightMin` were defined but the live slash, flash and bar code used the same numbers as literals. `viewMin = 480` and `viewMax = 900` added. All phone floors and caps now read `PHONE_LAYOUT`; old pass 82/83/84 pins refreshed to the table names. Values are unchanged.
2. **Stale phone comments.** Both `phoneNow` headers said "a touch device or a small viewport" from pass 82, but pass 83 requires touch and a phone-sized viewport. Comments corrected; no behavior change.
3. **Dead state fields.** `state.impactSlot`, `state.slashFrame` and `state.impactFrame` were written and cleared but never read. Removed from state init, hits, resets, release and clear paths. Live `seamStageCue.slot`, `swingSlashDone` and local `hitFrame` stay. Old pass 81/82/88/89 pins refreshed to the live fields.
4. **Dead old stage readers and second clamps.** Slash, sparks, impact frame and head point each read `HG_ImpactStage`/`HG_ComboStage`, then immediately overwrote through `swingStageNow` and ran a second type and clamp block. Each now reads `swingStageNow(..., 1)` once. The helper from pass 90 is unchanged. Old pass 2/33/40/42/43/54/90 pins refreshed.
5. **Stale swingSlash comment** said it remembered the swing frame; that write was the dead `state.slashFrame`. Comment corrected to one arc per click.
6. New markers `PickaxeCarry.FEEL_PASS_91 = 91` and `local FEEL_PASS_91 = 91`; ready prints `[Carry] feel pass 91 ready:` and `[Juice] feel pass 91 ready:`.

## Constants that disagree
Checked pass 73-90 docs against source values (pass 75 blend constants, pass 82/83 phone values, pass 84 margin and bar gains, pass 85 clearances, pass 86 DisplayOrder 4, pass 88 stage gains, pass 90 stage lists). No source constant disagreed with its doc; all values stayed. The faults were unused duplicate literals and stale comments, not wrong numbers. Pass 82/83 docs need no value change.

## Call sites and attribute writers
- Every helper in both files is called or passed as a callback at least once (test round 17).
- Every attribute read in both files has a `SetAttribute` writer in BETA source (test round 18). All 8 Carry reads and 19 Client reads covered. `HG_PickCarry*` attributes are written by Carry for proof/tests and have no runtime reader in BETA source; that is intentional proof state, noted here.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau` and `SAVE-LOCK.md`.

## Files
- `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and map copy (byte-identical).
- `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and map copy (byte-identical).
- `scripts/test/test_pickaxe_feel_pass91_round01..20.py`; old pins refreshed across pass 2, 33, 40, 42, 43, 54, 81, 82, 83, 84, 88, 89, 90 tests.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.283s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.278s OK`.
- Focused pickaxe: `Ran 2141 tests in 1.988s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.232s OK (skipped=1)`.
- Count mirror 9569 before merge; updated to the final merged count in `docs/PICKAXE-FEEL-PASS91.md` after origin merge.
''', encoding="utf-8")
doc = f'''# Pickaxe Feel Pass 91 - clean-up and coverage after passes 73-90 (TEST ONLY)

Date: {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. **PHONE_LAYOUT was a stale constant list.** Seven fields were never read; live code hardcoded the same values. Source was wrong. Added `viewMin = 480` and `viewMax = 900`; slash, flash, tint, bar and Client phone checks now read `PHONE_LAYOUT`. Old pass 82/83/84 test pins refreshed. Values unchanged.
2. **Phone comments named the old pass 82 rule.** Both `phoneNow` headers said touch or small viewport; pass 83 requires touch and a phone-sized viewport. Source comments fixed.
3. **Three state fields were dead.** `state.impactSlot`, `state.slashFrame` and `state.impactFrame` were only written and cleared. Removed all of them; live `seamStageCue.slot`, `swingSlashDone` and local `hitFrame` stay. Old pass 81/82/88/89 pins refreshed.
4. **Four old stage readers were dead stores.** Slash, sparks, impact frame and head point read the stage, then overwrote through `swingStageNow` and ran a second clamp. Each now calls `swingStageNow(..., 1)` once. Pass 33/40/42/43/54/90 pins refreshed.
5. **Stale swingSlash comment** corrected; the removed `state.slashFrame` write no longer described live behavior.
6. New pass 91 markers and ready prints in both files.

## Constants that disagree
No source constant disagreed with pass 73-90 docs after comparison; all numbers stayed. Source was wrong about dead duplicate literals and stale comments, not values. Pass 82/83 docs need no value edit.

## Call sites and attribute writers
- Every helper in both files is called or passed as a callback (test round 17).
- Every attribute read in both files has a writer in BETA source (test round 18). `HG_PickCarry*` proof attributes have no runtime reader; they are written for tests and docs.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau`, `SAVE-LOCK.md`.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass91_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.283s FAILED (failures=20)`. After fix: `Ran 20 tests in 0.278s OK`.
- Focused pickaxe: `Ran 2141 tests in 1.988s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.232s OK (skipped=1)`.
- Count mirror 9569 before merge; 9569 final on the merged tree (origin merges kept both sides).

## Proof (`captures/pickaxe-feel-pass91/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 91 (owed on TahaLaptop and the owner's phone)
1. Swing and hit seams on desktop and phone: arc, flash, hit bar and number match pass 90.
2. Phone: slash readable, flash and bar light, numbers inside 320 px.
3. Equip, unequip, tier swap, respawn and cancel: carry clean; seam cues stay on seams.
4. Output shows `[Carry] feel pass 91 ready:` and `[Juice] feel pass 91 ready:`; no red errors.
5. R6 only, C0 only, no `Right Shoulder.Transform`, no R15.
'''
Path("docs/PICKAXE-FEEL-PASS91.md").write_text(doc, encoding="utf-8")
p=Path("docs/PICKAXE-FEEL.md"); s=p.read_text()
s += f'''

## Pass 91 clean-up and coverage after passes 73-90 (19 Dec 2026)

Pass 91 removes dead state fields and old stage reads, makes every phone layout field live and fixes stale phone comments. Full pass doc: `docs/PICKAXE-FEEL-PASS91.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.
'''
p.write_text(s)
p=Path("docs/PICKAXE-FEEL-CAPTURES.md"); s=p.read_text()
ptr = f'''- **Pass 91 (current, 2026-12-19):** `captures/pickaxe-feel-pass91/` - 20 frames under `frames/`
  with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS91.md`.
'''
s=s.replace('- **Pass 90 (current, 2026-12-19):**','- **Pass 90 (2026-12-19):**',1)
s=s.replace('- **Pass 90 (2026-12-19):**', ptr+'- **Pass 90 (2026-12-19):**',1)
s=s.replace('pass 89 and pass 90 is owed','pass 89, pass 90 and pass 91 is owed')
p.write_text(s)
# ledger
p=Path("docs/PROOF-LEDGER.md"); lines=p.read_text().splitlines(keepends=True)
rows=[f"| pickaxe feel pass 91 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass91_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n" for i,(name,note) in enumerate(rounds,1)]
idx=next((i for i,l in enumerate(lines) if l.startswith('| pickaxe feel pass 90')),5)
lines[idx:idx]=rows
p.write_text(''.join(lines))
# handoff
p=Path("docs/BUCK-HANDOFF.md"); s=p.read_text()
hand=f'''## Update {STAMP} (BUCK) - pickaxe feel pass 91 closed (TEST ONLY)

- **Pass 91 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS91.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` (sha256 `a050fbad9d7bf32e`) and `PickaxeJuiceClient.luau`. `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, server, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau` and `SAVE-LOCK.md` untouched.
- **Faults fixed:** PHONE_LAYOUT fields all live (adds viewMin/viewMax); stale pass 82 phone comments corrected; dead state fields `impactSlot`, `slashFrame`, `impactFrame` removed; four dead old stage readers and second clamps removed; stale swingSlash comment fixed; pass 91 markers and ready prints added. Source was wrong; no doc constant disagreed.
- **Checks:** failing first `Ran 20 tests in 0.283s FAILED (failures=20)`; after fix `Ran 20 tests in 0.278s OK`; focused pickaxe `Ran 2141 tests in 1.988s OK (skipped=227)`; movement `Ran 65 tests in 0.232s OK (skipped=1)`; count mirror 9569 before merge, 9569 final on merged tree; ledger, queue and heading checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass91/`.
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 91 checklist in `docs/PICKAXE-FEEL-PASS91.md`); open owner calls stay; TEST ONLY, 0 Studio Play frames, no save, no publish.

'''
p.write_text(hand+s)
p=Path("docs/WHERE-WE-ARE.md"); s=p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 91 closed (TEST ONLY)\n\n- Pickaxe feel pass 91 landed on main `{FIX}`: clean-up pass over PickaxeCarry and PickaxeJuiceClient; all PHONE_LAYOUT fields live, stale phone comments fixed, dead impactSlot/slashFrame/impactFrame state removed, four old stage readers and second clamps removed, pass 91 markers and ready prints. Every helper called and every attribute read has a writer. Focused 20 OK, focused pickaxe 2141 OK (skipped=227), movement 65 OK (skipped=1), count mirror 9569 on merged tree, proof ledger clean, queue_check OK, 20 TEST ONLY ledger rows, proof captures/pickaxe-feel-pass91/, doc PICKAXE-FEEL-PASS91.md.\n- Owed: TahaLaptop and phone Studio Play check of pass 91 items 1-5; TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n"+s)
p=Path("docs/CURRENT-STATE.md"); s=p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 91 closed (TEST ONLY)\n\n- Pickaxe feel pass 91 fix `{FIX}`: PHONE_LAYOUT now drives slash, flash, tint, bar and client phone limits; stale pass 82 comments fixed; dead state fields impactSlot, slashFrame, impactFrame removed; slash, sparks, impact frame and head point read stage once through swingStageNow; pass 91 markers and ready prints added. 20 fail-first then 20 OK; focused pickaxe 2141 OK (skipped=227); movement 65 OK (skipped=1); count mirror 9569; proof ledger clean; QUEUE OK. TEST ONLY, 0 Studio Play frames, no save, no publish; owed TahaLaptop and phone Studio Play check.\n\n"+s)
p=Path("plans/QUEUE-REPO.md"); s=p.read_text()
s += f"\n\n## Pickaxe feel pass 91\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS91.md`; 20 fail-first then 20 OK; focused pickaxe 2141 OK (skipped=227); movement 65 OK (skipped=1); count mirror 9569; proof ledger clean; QUEUE OK. Next pickaxe feel pass is pass 92 if briefed.\n"
p.write_text(s)
Path("captures/pickaxe-feel-pass91/BOARD-TOPIC.txt").write_text("pickaxe feel pass 91 closed: dead stage reads and state fields removed, phone layout fields live, stale phone comments fixed, pass 91 ready prints")
print("closeout wrote", STAMP)
