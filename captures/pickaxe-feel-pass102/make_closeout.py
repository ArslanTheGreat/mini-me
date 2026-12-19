from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil

FIX = "61a425065"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass102")
(base / "logs").mkdir(parents=True, exist_ok=True)
for src, dst in (("pre.log", "fail-first.log"), ("pass102.log", "pass.log"), ("focused-pickaxe.log", "focused.log"), ("pass95-98.log", "pass-prev.log"), ("parse.log", "parse.log")):
    p = base / "logs" / src
    if p.exists() and p.resolve() != (base / "logs" / dst).resolve():
        shutil.copyfile(p, base / "logs" / dst)

rounds = [
 ("r01-drag-helper", "Target 1: Juice mouse drag helper polls MouseButton1 and GetMouseDelta with the 18 px slop, sets mouseDragging and clears frame memory with no second input path."),
 ("r02-drag-guards", "Target 1: swingSlash, HG_SwingFrameNow watcher and onImpact return on mouseDragging; look reset, focus loss and release clear mouse drag memory."),
 ("r03-mine-owner", "Target 1: protected MineLifeClient mouse beginPress, held pattern loop and touch-only drag cancel are reported only; no pattern listener or edit added."),
 ("r04-attach-other", "Target 2: Carry clearOtherPickaxes clears every non-equipped pickaxe in character and Backpack on double attach and fresh attach."),
 ("r05-attach-swap", "Target 2: fast two-tool swap detaches the old carry state and drops old stray grip before the new state starts."),
 ("r06-juice-bind", "Target 2: Juice bindTool requires tool.Parent == player.Character; ChildAdded releases old tool before binding and ChildRemoved releases at once."),
 ("r07-markers", "Carry and Juice pass 102 markers and ready prints follow pass 101 and name drag, fast swap, impact swap and tier grip X."),
 ("r08-detach-clean", "Target 3: matching detach clears swing, lean, drop, weight, swapAbort, suspend and all pose fields before restore and drops state."),
 ("r09-detach-late", "Target 3: late old-tool unequip keeps the active tool and clears other pickaxe flags through clearOtherPickaxes."),
 ("r10-watchers", "Target 3: removed and unequip watchers detach once when state matches; step missing-parent branch restores, resets once and drops state."),
 ("r11-impact-swap", "Target 3: Juice onImpact drops the old tool on parent mismatch, bumps tier epoch and clears arc clock, and rechecks parent after tier sync."),
 ("r12-release-clean", "Target 3: releaseTool and clearLook clear swing timing, touch and mouse memory, bump tier epoch and clear tier lock so no swing runs."),
 ("r13-swap-on-impact", "Target 3: tool swap on impact ends carry clean with one swing reset and no orphan state or live juice swing."),
 ("r14-grip-helper", "Target 4: tierGripXFor reads GripC1 attribute, joint C1 or Handle size with 0.25..1.5 clamp and 1.265 fallback."),
 ("r15-basis-grip", "Target 4: carryBasis stowed passC1X follows live tier grip X and uses a matching C1 fallback while old clamp pin stays."),
 ("r16-eight-tiers", "Target 4: all eight tiers share the 0.3833 grip fraction in hand and stowed with no float or sink."),
 ("r17-in-hand", "Target 4: in-hand carry keeps protected per-tier joint C1 and GripC0 rest frame through resolve and step."),
 ("r18-protected", "Target 4: protected Pickaxe, Tools, PickaxeJuice, MineLife, Save and PickaxeSwing stay unedited; protected geometry question reported only."),
 ("r19-old-pins", "Earlier pass 72, 73, 74 and 76 geometry pins stay intact alongside the pass 102 tier grip X."),
 ("r20-guards", "Lane guards hold: no Juice SetAttribute, no protected edits, parity lane copies match and carry hash pin matches."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="160" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">mouse drag</text><rect x="245" y="75" width="160" height="40" rx="8" fill="#4b5563"/><text x="265" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">fast swap</text><rect x="425" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="445" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">swap + 8 tiers</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">one equipped carry, clean impact swap, same grip all tiers</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 102 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 102 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Hold the mouse button on a rock and drag: no swing arc or hit juice starts on the drag; click once gives one clean swing look. Gameplay repeated swings on a held mouse press are a protected MineLifeClient owner item reported in the doc.
2. Put two pickaxes in the Backpack and swap them quickly one after the other: only the equipped one carries, no second attach is left behind and no ghost pickaxe sits in hand.
3. Make a swing land exactly when the server changes the tool under the player: carry ends clean with no orphan pose and no swing arc, sound or delayed effect left running.
4. Check all eight tiers (wood, stone, copper, iron, gold, crystal, obsidian, uranium) in hand and stowed: the head sits on the shaft the same way, with no tier where the head floats or sinks into the grip.
5. Check output: `[Carry] feel pass 102 ready:` and `[Juice] feel pass 102 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''', encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 102 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: target 1 mouse hold and drag, target 2 two pickaxes in the Backpack swapped quickly, target 3 swing lands exactly when the server changes the tool, target 4 head-to-shaft offset for all eight tiers in hand and stowed. MineLifeClient stays protected and unedited; pattern-reset need stays a reported owner decision. Pass 98 Part A parity report stands and no origin file or map copy outside the lane was touched.

## Fixes in lane
1. Target 1: Juice adds mouse drag memory (`mouseHeld`, `mouseDragDistance`, `mouseDragging`) polled on Heartbeat with `IsMouseButtonPressed(MouseButton1)` and `GetMouseDelta()`, same 18 px slop as touch, no second input path. `swingSlash`, `HG_SwingFrameNow` watcher and `onImpact` return while dragging; look reset, focus loss, release and character reset clear the memory. Protected `MineLifeClient` mouse press starts with `beginPress(input, false)`, held press pattern loop repeats and `finishPress` applies the slop cancel only to touch: reported owner decision, not edited.
2. Target 2: Carry `clearOtherPickaxes(character, keepTool)` clears carry flags on every non-equipped pickaxe in character and Backpack on double attach and fresh attach; old state detaches before new state starts. Juice `bindTool` rejects a pickaxe not parented to `player.Character`; ChildAdded releases old before binding; ChildRemoved releases at once.
3. Target 3: Carry matching detach clears every swing, lean, drop, weight, swapAbort, suspend and pose field before restore and drops state; late old-tool unequip keeps active tool; watchers detach only when state matches; step missing-parent branch restores, resets once and drops state. Juice `onImpact` drops old tool on parent mismatch and after tier sync, bumps tier epoch, clears impact tier and arc clock; releaseTool and clearLook clear swing timing, touch and mouse memory and bump tier epoch.
4. Target 4: Carry `gripXFromCFrame` and `tierGripXFor(st)` read live per-tier grip X from `GripC1` attribute, `joint.C1` or `0.3833 * Handle.Size.X` with 0.25..1.5 clamp and 1.265 fallback. Stowed `carryBasis` overrides `passC1X` with the live tier value and uses a matching C1 fallback; in hand keeps protected `GripC0` and `joint.C1`, so all eight tiers share the same 0.3833 grip fraction in hand and stowed.
5. Carry hash pins refreshed to `67db11f168ba770b`.

## Outside-lane findings (reported only)
- Target 1 mouse hold repeat and mouse drag cancel in protected `MineLifeClient.luau`: `onSwingAction` calls `beginPress(input, false)`, held press starts `startPatternLoop()` and keeps swinging after recovery/server confirmation, and `finishPress` applies `TOUCH_TAP_SLOP` only when `press.touch` is true. Owner decision; not edited.
- Target 1 pattern reset: protected `MineLifeClient.luau` still has no `HG_PickSwingReset` listener; owner decision, not edited.
- Target 4 protected geometry: `Pickaxe.luau` uses `GripC1.X = 0.3833 * Handle.Size.X` after fitting the longest axis to 3.3; if a tier mesh's longest axis is not X, its in-hand grip fraction belongs to protected `Pickaxe.luau` / `Tools.luau`. Reported only.
- Pass 98 Part A stands: 37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Decision stays with Arslan and Boofy.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's 13 HUD files and `SAVE-LOCK.md` untouched.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.066s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.070s OK`.
- Focused pickaxe: `Ran 2361 tests in 5.233s FAILED (failures=195, errors=56, skipped=227)`; 2341 baseline tests + 20 pass 102 tests, same total 251 baseline failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.260s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.002s OK (skipped=3)` (no Luau parser binary).
''', encoding="utf-8")

p = Path("docs/PICKAXE-FEEL-PASS102.md")
p.write_text(p.read_text() + f'''\n\n## Close-out ({STAMP})\n\nFix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.\n\n### Checks\n- Fail-first on pre-fix lane source: `Ran 20 tests in 0.066s FAILED (failures=20)`.\n- After fix: `Ran 20 tests in 0.070s OK`.\n- Focused pickaxe: `Ran 2361 tests in 5.233s FAILED (failures=195, errors=56, skipped=227)`; 2341 baseline tests + 20 pass 102 tests, same total 251 baseline failures and errors, 0 new failure names.\n- Pass 95/96/97/98 set: `Ran 80 tests in 0.260s FAILED (failures=20)`; all 20 are outside-lane PhysicalMining parity failures.\n- Parser test: `Ran 3 tests in 0.002s OK (skipped=3)` (no Luau parser binary).\n\n### Proof (`captures/pickaxe-feel-pass102/`)\n20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n### Studio Play check for pass 102 (owed on TahaLaptop and the owner's phone)\n1. Hold mouse on a rock and drag: no drag arc or hit juice; click once gives one clean swing look. Held mouse repeat is a protected MineLifeClient owner item.\n2. Two pickaxes in Backpack swapped quickly: only equipped one carries, no second attach or ghost in hand.\n3. Swing lands as server changes tool: carry ends clean, no orphan state or live swing.\n4. All eight tiers in hand and stowed: head sits on shaft same way, no float or sink.\n5. Ready prints: `[Carry] feel pass 102 ready:` and `[Juice] feel pass 102 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.\n''', encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head = s[:i0]
rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 102 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass102_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\n\n## Pass 102 mouse drag, fast two-tool swap, impact tool swap and eight-tier grip X (19 Dec 2026)\n\nPass 102 covers mouse hold and drag, two pickaxes swapped quickly from the Backpack, a swing that lands exactly when the server changes the tool, and the head-to-shaft offset for all eight tiers in hand and stowed. Juice adds a Heartbeat mouse drag poll with the 18 px slop and blocks swing arcs and hit juice while dragging; protected `MineLifeClient` mouse press repeat and touch-only drag cancel are reported as an outside-lane owner decision. Carry clears every other pickaxe in character and Backpack, detaches old state before new attach, clears every swing and pose field before restore and drops state. Juice binds only a pickaxe parented to the current character and drops old impact on a parent mismatch before and after tier sync. Carry reads live per-tier `GripC1` / joint C1 / Handle size for stowed `passC1X` with a matching C1 fallback so all eight tiers share the 0.3833 grip fraction in hand and stowed. Pass 98 Part A parity report stands. Full doc `docs/PICKAXE-FEEL-PASS102.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n")

p = Path("docs/PICKAXE-FEEL-CAPTURES.md")
s = p.read_text()
s = s.replace("- **Pass 101 (current, 2026-12-19):**", "- **Pass 101, 2026-12-19:**")
marker = "- **Pass 101, 2026-12-19:**"
new = "- **Pass 102 (current, 2026-12-19):** `captures/pickaxe-feel-pass102/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS102.md`.\n"
s = s.replace(marker, new + marker, 1)
p.write_text(s)

hand = f'''## Update {STAMP} (BUCK) - pickaxe feel pass 102 closed (TEST ONLY)

- **Pass 102 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS102.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`; carry hash `67db11f168ba770b`. Protected pickaxe, HUD, tool owner, ride, Save, movement, mine, origin files, `MineLifeClient.luau` and `SAVE-LOCK.md` untouched. Pass 98 Part A parity report stands.
- **Target 1:** Juice Heartbeat mouse drag poll with 18 px slop clears frame memory and blocks swing arcs and hit juice while dragging; look reset, focus loss, release and reset clear mouse memory. Protected `MineLifeClient` mouse press repeat and touch-only drag cancel reported as outside-lane owner decision, no edit.
- **Target 2:** Carry `clearOtherPickaxes` clears non-equipped pickaxes in character and Backpack on double and fresh attach; old state detaches before new state. Juice binds only a pickaxe parented to the current character with no ghost in hand.
- **Target 3:** Carry detach clears every swing, lean, drop, weight, swapAbort, suspend and pose field before restore and drops state; late unequip keeps active tool; watchers detach once. Juice onImpact drops old tool before and after tier sync and bumps tier epoch; release and clearLook clear swing timing, touch and mouse memory.
- **Target 4:** Carry reads live per-tier grip X from `GripC1`, joint C1 or Handle size for stowed `passC1X` with matching C1 fallback; in hand keeps protected `GripC0` and `joint.C1`, so all eight tiers share the 0.3833 grip fraction in hand and stowed. Protected geometry question reported only.
- **Checks:** fail-first `Ran 20 tests in 0.066s FAILED (failures=20)`; after fix `Ran 20 tests in 0.070s OK`; focused pickaxe 2361 tests 195 failures 56 errors skipped 227 (2341 baseline + 20, same total 251 baseline, 0 new); pass 95/96/97/98 80 tests 20 failures all outside-lane PhysicalMining parity; parser skipped 3; 20 `pickaxe feel pass 102` TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass102/`.
- **Owed / flags:** phone and TahaLaptop Studio Play check of pass 102 items 1-5; owner decision on protected `MineLifeClient` mouse press repeat and drag cancel and pattern reset listener; owner and Boofy decide pass 98 Part A map sync and old pins; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

'''
p = Path("docs/BUCK-HANDOFF.md")
p.write_text(hand + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 102 closed (TEST ONLY)\n\n- Pass 102 fix `{FIX}`: Juice mouse drag poll blocks drag arcs and hit juice; protected MineLife mouse press repeat and drag cancel reported; Carry clears other pickaxes and old state on fast swap; Carry detach clears swing and pose fields on impact swap and Juice drops old impact with tier epoch; Carry stowed `passC1X` follows live per-tier GripC1 X with matching C1 fallback so all eight tiers share the 0.3833 grip fraction in hand and stowed. Pass 98 Part A stands. Fail-first 20 then 20 OK; focused pickaxe 2361 tests 195 failures 56 errors skipped 227 (2341 baseline + 20, same total 251 baseline, 0 new); pass 95/96/97/98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; proof captures/pickaxe-feel-pass102/. TEST ONLY, 0 Studio Play frames, no save, no publish; owed phone and TahaLaptop check.\n\n" + p.read_text())
p = Path("docs/CURRENT-STATE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 102 closed (TEST ONLY)\n\n- Pass 102 fix `{FIX}`: Juice mouse drag guard; Carry clears other pickaxes and old state on fast two-tool swap; Carry detach cleans swing and pose fields on impact swap and Juice drops old impact; Carry stowed per-tier grip X with matching C1 fallback for all eight tiers in hand and stowed. Protected `MineLifeClient` mouse press repeat and drag cancel stay outside-lane owner decisions; no listener added. Pass 98 Part A stands. 20 fail-first then 20 OK; focused pickaxe 2361 tests 195 failures 56 errors skipped 227 (2341 baseline + 20, same total 251 baseline, 0 new); pass 95/96/97/98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; proof captures/pickaxe-feel-pass102/. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\n\n## Pickaxe feel pass 102\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS102.md`. Target 1: Juice mouse drag guard; protected `MineLifeClient` mouse press repeat and touch-only drag cancel reported as outside-lane owner decision (no edit). Target 2: Carry clearOtherPickaxes and fast two-tool swap detaches old state; Juice binds only current-character pickaxe. Target 3: Carry detach clears swing and pose fields; Juice impact drops old tool before and after tier sync with tier epoch. Target 4: stowed `passC1X` follows live per-tier GripC1 X with matching C1 fallback for all eight tiers in hand and stowed. 20 fail-first then 20 OK; focused pickaxe 2361 tests 195 failures 56 errors skipped 227 (2341 baseline + 20, same total 251 baseline, 0 new); pass 95/96/97/98 20 outside-lane PhysicalMining failures; proof captures/pickaxe-feel-pass102/. Next pickaxe feel pass is pass 103 if briefed.\n")
(base / "BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 102 closed: mouse drag guard, fast two-tool swap only equipped carries, impact swap clean, eight-tier grip X same in hand and stowed; protected MineLife mouse press repeat and pattern reset outside-lane owner decisions; TEST ONLY")
print("closeout wrote", STAMP)
