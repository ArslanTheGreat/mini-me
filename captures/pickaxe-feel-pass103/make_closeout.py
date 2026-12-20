from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "973a58492"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass103")
(base / "logs").mkdir(parents=True, exist_ok=True)

rounds = [
 ("r01-scope", "Target 1-4 lane scope: pass 103 markers and ready prints in Carry and Juice, BETA/map copies identical, protected files carry no pass 103 marker, Juice size/hash unchanged and Carry hash pinned."),
 ("r02-mouse-slop", "Target 1: Juice mouse press records mouseStart from GetMouseLocation and uses straight-line (mousePos - startPos).Magnitude with the same strict > TOUCH_DRAG_SLOP as touch; no >= and no second input path."),
 ("r03-edge-same", "Target 1: mouse and touch give identical answers at the 18 px edge: 18 px and under false, 18.001 px true, same input array on both paths."),
 ("r04-mouse-reset", "Target 1: mouse press origin clears on release, focus loss, look reset and unequip; updateMouseDrag stays the only mouse path."),
 ("r05-juice-focus", "Target 2: Juice WindowFocusReleased clears touch and mouse memory, swing timing, combo phase, arc clock, bumps tierEpoch and calls clearLook."),
 ("r06-carry-focus", "Target 2: Carry WindowFocusReleased connects focusLostClean behind pcall; handler drops stray RightGrip, clears all swing and pose fields, restores arm and grip, clears attributes and writes one HG_PickSwingReset when a swing was active."),
 ("r07-focus-model", "Target 2: focus mid-drag or mid-swing leaves touchActive empty, touchDragging and mouseDragging false, mouseStart nil, swing timers nil and no live sound or frame tween."),
 ("r08-focus-keep", "Target 2: Carry focus cleanup keeps the equipped tool and state, restores C0 clean in both wasSwing and stowed branches, and never detaches or resets."),
 ("r09-multi-touch", "Target 3: Juice touchActive records every finger started, removes only the finger ended, keeps drag lock when another finger stays down and clears only on the final lift."),
 ("r10-two-finger-swing", "Target 3: two fingers during a swing then one lifting gives no second swing and no dropped swing; second TouchStarted returns before swing or drag timing writes."),
 ("r11-drag-lock", "Target 3: drag lock from one finger stays true through a secondary touch/move/lift and primary lift while the second stays, then clears when the last finger lifts."),
 ("r12-lost-second", "Target 3: after the primary lifts, a lost remaining finger times out through clearStaleTouch anyFinger wall check and clears drag lock and tracked fingers."),
 ("r13-glb-axis", "Target 4: all five owned pickaxe GLBs have longest native axis Y at 1.15 m; protected Pickaxe GripC1 uses size.X (under 0.1 grip X) while measured grip is 1.26489; Carry measures X, Y and Z."),
 ("r14-eight-tiers", "Target 4: all eight ladder tiers map to the five owned meshes, each fitted longest axis is 3.3 studs, grip X is 0.3833 * 3.3 = 1.26489 and fraction is 0.3833 for every tier."),
 ("r15-stowed-grip", "Target 4: Carry stowed carryBasis uses measured tierGripXFor for passC1X with matching C1 fallback and keeps the old size.X clamp line as fallback."),
 ("r16-protected-report", "Target 4: protected Pickaxe and Tools geometry mismatch is reported only; all five meshes Y-long, in-hand protected C1 mismatch over 1.16 studs, no protected edit."),
 ("r17-edge-strict", "Target 1: mouse and touch are the same strict > 18 comparison with the same edge cases at (118,100) false, (118.001,100) true, (100,82) false and (100,81.999) true."),
 ("r18-focus-sound", "Target 2: Juice focus calls clearLook which stops pooled sounds, increments soundEpoch, clears banner, numbers, slash pool and cancels frameTween; delayed callbacks check tierEpoch."),
 ("r19-carry-scope", "Target 2: Carry focus handler adds no forbidden input listener, no R15, no Transform and no direct CFrame writes; R6 and C0 only."),
 ("r20-guards", "Lane guards hold: 11 refreshed Carry hash pins match bd6320474f426ef4, Juice 39766 bytes and hash pinned, MineLifeClient untouched with owner faults still reported, pass 98 Part A stands."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">18 px slop</text><rect x="235" y="75" width="170" height="40" rx="8" fill="#4b5563"/><text x="255" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">focus clean-up</text><rect x="425" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="445" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">2 fingers + 8 tiers</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">same slop, clean focus, drag lock until all lift, Y-long mesh report</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 103 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 103 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Drag mouse and touch just past 18 px: both start dragging at the same distance; at exactly 18 px neither drags. A drag starting at the edge behaves the same on mouse and touch.
2. Lose window focus mid-drag or mid-swing: when focus comes back, Carry is restored with no stuck drag memory and Juice has no sound, arc, hit number or flash left running.
3. Put two fingers on the screen during a swing and lift one: no second swing, no dropped swing; drag lock stays until the last finger lifts.
4. Check all eight tiers (wood, stone, copper, iron, gold, crystal, obsidian, uranium) in hand and stowed. Stowed uses measured 3.3-stud grip X. In hand the five owned meshes are Y-long while protected Pickaxe uses size.X, so the protected geometry question is reported for all eight tiers.
5. Check output: `[Carry] feel pass 103 ready:` and `[Juice] feel pass 103 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''', encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 103 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: target 1 shared 18 px mouse/touch slop, target 2 focus loss mid-drag and mid-swing ends Carry and Juice clean, target 3 two fingers during a swing then one lifts, target 4 eight-tier 0.3833 grip fraction and real handle length measurement. MineLifeClient stays protected and unedited; one-hit-per-click, held mouse press repeat and pattern-reset faults stay reported owner decisions. Pass 98 Part A stands. No protected, ride, movement, mine, HUD, origin or Save file was touched.

## Fixes in lane
1. Target 1: Juice records `mouseStart` from `UserInputService:GetMouseLocation()` on press and measures straight-line `(mousePos - startPos).Magnitude` with the same strict `> TOUCH_DRAG_SLOP` (18) as touch `(pos - startPos).Magnitude`. Mouse and touch edge tests use the same numbers: 18 px and under false, 18.001 px true. GetMouseDelta accumulation remains only as fallback; no second input path. `mouseStart` clears on release, focus, look reset and character watch.
2. Target 2: Juice `WindowFocusReleased` clears touch and mouse memory, all finger records, swing/combo/arc timing, bumps tier epoch and calls `clearLook()`, cancelling frame tween, impact frame/bar, numbers, slash pool and pooled sounds. Carry adds `focusLostClean` on `WindowFocusReleased` behind pcall: keeps the tool, drops stray RightGrip, clears every swing and pose field, restores `HGGrip.C0` and `Right Shoulder.C0`, and on a live swing clears attributes, resets weight and writes one `HG_PickSwingReset`.
3. Target 3: Juice adds `touchActive` tracking every finger. Secondary touches and lifts never replace the primary drag or touch swing timing; primary lift with another finger down keeps drag lock and refreshes `touchWall`; drag lock clears only on the last finger lift. `clearStaleTouch` times out when primary is nil but another finger remains.
4. Target 4: Carry `tierGripXFor` measures the longest axis of `Handle.Size` (X, Y or Z) and computes `0.3833 * length`; stowed `carryBasis` uses that measured grip X with matching C1 fallback. All five owned GLBs measure 1.15 m tall (longest axis Y) and fit to 3.3 studs, so stowed grip is 1.26489 for all eight tiers. Protected `Pickaxe.luau` uses `size.X`, giving 0.0963-0.0993 for every borrowed Y-long tier mesh; in-hand fraction does not land on the shaft and is reported as a protected geometry question.
5. Carry hash pins refreshed to `bd6320474f426ef4` across 11 earlier test files.

## Real mesh measurements (native extents x root scale)
| Mesh | X | Y | Z | Longest | Protected in-hand C1 X | Measured grip X |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| starter | 0.088794 | 1.150000 | 0.562264 | Y | 0.09767 | 1.26489 |
| steel | 0.089132 | 1.150000 | 0.580522 | Y | 0.09804 | 1.26489 |
| titanium | 0.090263 | 1.150000 | 0.606409 | Y | 0.09928 | 1.26489 |
| obsidian | 0.087551 | 1.150000 | 0.577031 | Y | 0.09630 | 1.26489 |
| void | 0.088548 | 1.150000 | 0.604296 | Y | 0.09739 | 1.26489 |

## Outside-lane findings (reported only)
- Target 4 protected geometry: all five owned pickaxe meshes (all eight ladder tiers borrow them) have longest axis Y; protected `Pickaxe.luau` `GripC1 = GRIP_FROM_CENTRE * size.X` gives 0.0963-0.0993 instead of 1.26489 in hand. Protected `Pickaxe.luau` / `Tools.luau` geometry question. Studio placement of the five MeshParts is also owed per `ASSET-IDS.md`.
- Target 1 protected `MineLifeClient.luau`: mouse press repeat, touch-only drag cancel in `finishPress`, and no `HG_PickSwingReset` pattern reset listener. Owner decisions; no edit.
- Pass 98 Part A stands: 37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Arslan and Boofy decision.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's HUD files and SAVE-LOCK.md untouched.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.073s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.110s OK`.
- Focused pickaxe: `Ran 2381 tests in 3.086s FAILED (failures=195, errors=56, skipped=227)`; 2361 baseline tests + 20 pass 103 tests, same 251 baseline failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.235s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: 10334 tests (10314 + 20).
''', encoding="utf-8")

p = Path("docs/PICKAXE-FEEL-PASS103.md")
p.write_text(p.read_text() + f'''

## Close-out ({STAMP})

Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

### Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.073s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.110s OK`.
- Focused pickaxe: `Ran 2381 tests in 3.086s FAILED (failures=195, errors=56, skipped=227)`; 2361 baseline tests + 20 pass 103 tests, same 251 baseline failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.235s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
- Full count mirror: `10334` tests (10314 at pass 102 + 20 pass 103).

### Proof (`captures/pickaxe-feel-pass103/`)
20 source SVG mockups with `frame.svg` and `note.md` each under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/` (fail-first, after-fix, focused pickaxe, pass 95-98, parser), `fix.patch`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.

### Studio Play check for pass 103 (owed on TahaLaptop and the owner's phone)
1. Drag mouse and touch at and just past 18 px: both start dragging at the same distance; edge drags behave the same.
2. Lose focus mid-drag and mid-swing: Carry restores clean and Juice leaves no sound, arc, number or flash when focus returns.
3. Two fingers during a swing then one lifts: no second swing, no dropped swing; drag lock clears only when all fingers lift.
4. Stowed all eight tiers use measured grip X; in hand the Y-long owned meshes show the protected Pickaxe/Tools geometry fault for owner decision.
5. Ready prints: `[Carry] feel pass 103 ready:` and `[Juice] feel pass 103 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
''', encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head = s[:i0]
rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 103 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass103_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\n\n## Pass 103 shared 18 px slop, focus-loss clean-up, two-finger drag lock and measured tier grip (19 Dec 2026)\n\nPass 103 makes mouse and touch use the same strict 18 px straight-line slop, ends Carry and Juice clean on window focus loss mid-drag or mid-swing, keeps drag lock through two-finger swings until all fingers lift, and measures the real longest handle axis for stowed per-tier grip. All five owned pickaxe GLBs are Y-long, not X-long; stowed grip X is 1.26489 for all eight tiers, while protected `Pickaxe.luau` in-hand `GripC1` uses `size.X` and gives 0.0963-0.0993, reported as a protected geometry question. `MineLifeClient` owner faults stand. Pass 98 Part A parity report stands. Full doc `docs/PICKAXE-FEEL-PASS103.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n")

p = Path("docs/PICKAXE-FEEL-CAPTURES.md")
s = p.read_text()
s = s.replace("- **Pass 102 (current, 2026-12-19):**", "- **Pass 102, 2026-12-19:**")
marker = "- **Pass 102, 2026-12-19:**"
new = "- **Pass 103 (current, 2026-12-19):** `captures/pickaxe-feel-pass103/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS103.md`.\n"
s = s.replace(marker, new + marker, 1)
p.write_text(s)

hand = f'''## Update {STAMP} (BUCK) - pickaxe feel pass 103 closed (TEST ONLY)

- **Pass 103 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS103.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`; carry hash `bd6320474f426ef4`. Protected pickaxe, HUD, tool owner, ride, Save, movement, mine, origin files, `MineLifeClient.luau` and `SAVE-LOCK.md` untouched. Pass 98 Part A parity report stands.
- **Target 1:** Juice mouse press records `GetMouseLocation` origin and uses straight-line `(mousePos - startPos).Magnitude` with the same strict `> TOUCH_DRAG_SLOP` (18) as touch; same numbers at 18 px false and 18.001 px true; no second path; origin clears on release, focus, reset and unequip. Protected `MineLifeClient` mouse press repeat and touch-only drag cancel stay reported owner decisions.
- **Target 2:** Juice focus loss clears touch/mouse memory, all fingers, swing/combo/arc timing, tier epoch and `clearLook` (tween, flash, numbers, slash, pooled sounds). Carry focus handler keeps the tool, drops stray RightGrip, clears every swing/pose field, restores C0 and writes one swing reset when a swing was active.
- **Target 3:** Juice `touchActive` tracks every finger; second touch/lift never replaces primary drag or swing timing; primary lift with another finger down keeps drag lock; lock clears only on last lift; stale timeout covers a lost remaining finger.
- **Target 4:** Carry `tierGripXFor` measures longest Handle axis (X/Y/Z) and uses 0.3833 of it for stowed grip; all eight tiers measure 3.3 studs and stow at grip X 1.26489. All five owned GLBs are Y-long (1.15 m native), so protected `Pickaxe.luau` `size.X` gives in-hand C1 0.0963-0.0993; protected geometry question reported only.
- **Checks:** fail-first `Ran 20 tests in 0.073s FAILED (failures=20)`; after fix `Ran 20 tests in 0.110s OK`; focused pickaxe 2381 tests 195 failures 56 errors skipped 227 (2361 baseline + 20, same total 251 baseline, 0 new); pass 95/96/97/98 80 tests 20 failures all outside-lane PhysicalMining parity; parser skipped 3; 20 `pickaxe feel pass 103` TEST ONLY ledger rows; full count mirror 10334; proof `captures/pickaxe-feel-pass103/`.
- **Owed / flags:** phone and TahaLaptop Studio Play check of pass 103 items 1-5; owner decision on protected `MineLifeClient` mouse press repeat, touch-only drag cancel and pattern reset listener; owner and Boofy decide protected Pickaxe/Tools Y-long mesh geometry and pass 98 Part A map sync; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

'''
p = Path("docs/BUCK-HANDOFF.md")
p.write_text(hand + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 103 closed (TEST ONLY)\n\n- Pass 103 fix `{FIX}`: Juice mouse and touch share exact 18 px straight-line slop; Juice focus loss clears drag, swing, arc and sound; Carry focus loss restores arm and grip clean; two-finger touch keeps drag lock until all lift; Carry measures longest Handle axis for stowed tier grip, all eight stow at 1.26489, all five owned GLBs Y-long so protected Pickaxe `size.X` in-hand C1 0.0963-0.0993 reported. MineLife owner faults stand; Pass 98 Part A stands. Fail-first 20 then 20 OK; focused pickaxe 2381 tests 195 failures 56 errors skipped 227 (2361 baseline + 20, same total 251 baseline, 0 new); pass 95/96/97/98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10334; proof captures/pickaxe-feel-pass103/. TEST ONLY, 0 Studio Play frames, no save, no publish; owed phone and TahaLaptop check.\n\n" + p.read_text())
p = Path("docs/CURRENT-STATE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 103 closed (TEST ONLY)\n\n- Pass 103 fix `{FIX}`: Juice mouse/touch 18 px straight-line slop with same edge; Juice and Carry focus loss clean with no drag, arc or sound; Juice `touchActive` holds drag lock until all fingers lift; Carry measures longest Handle axis and uses 1.26489 stowed grip X for all eight tiers; protected Pickaxe `size.X` in-hand mismatch for all Y-long owned GLBs reported only. Protected `MineLifeClient` faults and Pass 98 Part A stand. 20 fail-first then 20 OK; focused pickaxe 2381 tests 195 failures 56 errors skipped 227 (2361 baseline + 20, same total 251 baseline, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; count 10334; proof captures/pickaxe-feel-pass103/. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\n\n## Pickaxe feel pass 103\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS103.md`. Target 1: mouse and touch share exact 18 px straight-line slop and edge; protected `MineLifeClient` mouse repeat and touch-only drag cancel stand. Target 2: Juice and Carry focus loss mid-drag or mid-swing ends clean with no drag memory, sound or arc. Target 3: two fingers during swing then one lift: no second or dropped swing, drag lock clears only when all fingers lift. Target 4: Carry measures longest Handle axis for stowed grip; all eight borrowed meshes are Y-long, protected Pickaxe/Tools in-hand `size.X` geometry reported only. 20 fail-first then 20 OK; focused pickaxe 2381 tests 195 failures 56 errors skipped 227 (2361 baseline + 20, same total 251 baseline, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; proof captures/pickaxe-feel-pass103/. Next pickaxe feel pass is pass 104 if briefed.\n")
(base / "BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 103 closed: shared 18 px mouse/touch slop, focus-loss clean-up, two-finger drag lock, eight-tier measured grip with Y-long mesh protected geometry fault reported; TEST ONLY")
print("closeout wrote", STAMP)
