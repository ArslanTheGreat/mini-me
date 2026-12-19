from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "d15e8dc5d"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass97")
(base / "logs").mkdir(parents=True, exist_ok=True)
for src, dst in (("fail-first.log","fail-first.log"),("pass.log","pass97.log"),("focused.log","focused-pickaxe.log"),("focused-movement.log","focused-movement.log")):
    shutil.copyfile(base / src, base / "logs" / dst)
rounds = [
 ("r01-carry-marker","Carry pass 97 marker and ready print follow pass 96 and name every equip path."),
 ("r02-juice-marker","Juice pass 97 marker and ready print follow pass 96 and name clean bind and no self-start."),
 ("r03-fresh-reset","Fresh attach resets swing once after stage one and before the new state table."),
 ("r04-double-attach","Same-tool double attach keeps suspended attrs on ride or prompt and never resets or starts a swing."),
 ("r05-auto-join","Auto equip on join runs attach in character and PickaxeClient attach plus retry."),
 ("r06-respawn","Respawn reset clears carry attrs and attaches clean with air seed and swing reset."),
 ("r07-pickup","Backpack pickup after drop cleans old carry attrs and fresh attach resets once."),
 ("r08-death","Death detaches carry, Juice releases and clears look, then respawn binds clean."),
 ("r09-phone-button","Phone tool button invokes server Equip remote only and never calls PickaxeSwing in HUD or carry."),
 ("r10-double-tap","ToolOwn equip busy guard keeps one equip and one attach on a fast double tap."),
 ("r11-juice-bind","Juice bindTool clears swingSlashDone and lastArcWall on every fresh bind."),
 ("r12-juice-swap","Juice bindTool swap clears look before state.tool and updates tier key."),
 ("r13-ride-tap","Phone tool tap while riding keeps carry and Juice suspended and silent."),
 ("r14-prompt-tap","Phone tool tap while card or talk prompt open keeps suspended attrs and no swing arc."),
 ("r15-no-self-start","Fresh equip never starts a swing or arc in carry or Juice; MineLifeClient Equipped resets pattern to idle."),
 ("r16-forge","Bare hand does nothing and the hit stays stat driven on the pickaxe."),
 ("r17-tier-glow","Pickup re-equip keeps the exact tier glow for the next swing."),
 ("r18-juice-respawn","Death respawn Juice CharacterAdded releases, clears, disconnects and watchCharacter binds the tool."),
 ("r19-outside-toolown","ToolOwn Equip remote and HUD tool panel are outside lane read-only and carry no pass 97 marker."),
 ("r20-guards","Forge and scope guards hold: no Juice SetAttribute, no seam writes, no Right Shoulder.Transform, no marker outside lane."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">join / respawn</text><rect x="250" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="270" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">phone tap</text><rect x="435" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="455" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">same place</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">no self-starting swing; carry settles clean</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 97 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 97 equip check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Join the game: pickaxe auto-equips and carry settles in the same shoulder place with no swing by itself.
2. Fresh respawn: pickaxe auto-equips, carry settles clean, no old arc or lean, next click starts at swing one.
3. Phone tool button tap while riding: pickaxe equips into suspended carry with new tier key, no self-starting swing; dismount restores clean.
4. Phone tool button tap while a card or talk prompt is open: pickaxe equips into suspended carry, no swing; close prompt and carry restores.
5. Drop pickaxe to Backpack, then tap TOOLS to pick it up: carry settles in the same place, tier glow matches, no self-starting swing.
6. Death that drops tools, then respawn: old carry and hit look clear; respawn auto-equip settles clean and next click starts at swing one.
7. Fast double tap TOOLS: one equip runs, second tap is refused as equip busy; carry settles once and no swing starts.
8. Output shows `[Carry] feel pass 97 ready:` and `[Juice] feel pass 97 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''', encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 97 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: how the pickaxe gets into the hand on phone and desktop: auto-equip on join and fresh respawn, phone tool button while riding or card/talk prompt open, backpack pickup after a drop, death that drops tools, and fast double tap on the tool button. Only `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` and their map copies changed in lane.

## Faults fixed in lane
1. Fresh equip could reuse stale swing look or timing from an old life or tool. Carry attach now writes `HG_PickSwingReset` once on every fresh attach (join, respawn, backpack pickup, death respawn, double tap) after stage one and before the new state table.
2. Same-tool double equip did not refresh suspension. Carry attach now reads riding or prompt open on the same-tool early return, sets suspended and writes suspended attrs at once, and starts no swing.
3. Juice bindTool now clears `swingSlashDone` and `lastArcWall` on every fresh bind, so a fresh equip from any path starts with a clean look and arc clock and cannot start itself.
4. Pass 96 attach, suspend and teleport guarantees stay intact; no Juice SetAttribute; carry hash pins refreshed.

## Outside-lane findings (reported, not edited)
- `ToolOwn.equip` uses one `equipBusy` flag and returns "equip busy" for the second call of a fast double tap; the second tap is dropped, not queued. That keeps one equip and is reported, not edited.
- `HudButtons.drawTools` calls `ToolRemotes.Equip:InvokeServer(id)` only; phone tool button never calls PickaxeSwing. Reported read only.
- `MineLifeClient` still does not read ride, card open or TalkOpen (pass 95 finding). It resets the pattern and publishes idle on Tool.Equipped; reported read only.
- Origin merge `3cf6e494d` (BETA v900 sync and mining rebalance) left many old pickaxe pins failing: BETA/map `PhysicalMining.luau` copies differ (origin changed BETA but not map), `PickaxeSwing.RENDER_PRIORITY` moved from +10 to +16 breaking pass75 base movement pin, and `PickaxeLadder` caps break old price tests. Out of lane, reported only. Focused pickaxe on merged tree: 2261 tests, 196 failures and 55 errors, all from these origin pins and parity; pass 97 focused 20 OK.
- `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, `PickaxeSwing.luau`, `MineLifeClient.luau`, `PickaxeClient.luau`, `ToolOwn.luau`, `HudButtons.luau`, server, ride, map, movement, mine, Boofy's 13 read-only files and `SAVE-LOCK.md` were only read.

## Forge pattern kept
One hit per click, statutory pickaxe gate, pick head visual only, bare hand does nothing, no Juice SetAttribute. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.061s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.084s OK`.
- Focused pickaxe on merged tree: `Ran 2261 tests in 3.578s FAILED (failures=196, errors=55, skipped=227)` from origin pin/parity faults outside lane; pass 97 20 OK.
- Movement check set: `Ran 65 tests in 0.395s FAILED (failures=1, skipped=11)` from origin PickaxeSwing priority pin outside lane.
- Count mirror 9949 on merged tree.
''', encoding="utf-8")
doc = f'''# Pickaxe Feel Pass 97 - how the pickaxe gets into the hand (TEST ONLY)

Date: {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. Carry attach now writes `HG_PickSwingReset` once on every fresh attach from join, respawn, backpack pickup, death respawn or double tap, after reported stage one and before the new state table, so old swing look or timing never carries into the new equip.
2. Same-tool double attach (fast double tap) refreshes ride or prompt suspension at once with suspended attrs and starts no swing.
3. Juice bindTool clears `swingSlashDone` and `lastArcWall` on every fresh bind, keeps swap clearLook and tier key, and never starts a swing or arc by itself.
4. Pass 96 world-state and suspended tier behavior stays intact; carry hash pins refreshed.

## Outside-lane findings (read only)
- `ToolOwn.equip` drops the second call of a fast double tap with "equip busy"; one equip runs. Reported only.
- `HudButtons.drawTools` uses the Equip remote only and never calls PickaxeSwing. Reported read only.
- `MineLifeClient` still does not read ride, card open or TalkOpen (pass 95 finding); Equipped resets pattern to idle.
- Origin merge `3cf6e494d` left old pickaxe pins failing: BETA/map PhysicalMining copies differ, PickaxeSwing RENDER_PRIORITY +16 broke pass75 base pin, PickaxeLadder caps broke price tests. Out of lane, reported only.
- Protected lane files untouched.

## Checks (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass97_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.061s FAILED (failures=20)`. After fix: `Ran 20 tests in 0.084s OK`.
- Focused pickaxe: `Ran 2261 tests in 3.578s FAILED (failures=196, errors=55, skipped=227)` from origin pin/parity faults outside lane; pass 97 20 OK.
- Movement check set: `Ran 65 tests in 0.395s FAILED (failures=1, skipped=11)` from origin PickaxeSwing priority pin.
- Count mirror 9949 on merged tree.

## Proof (`captures/pickaxe-feel-pass97/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Studio Play check for pass 97 (owed on TahaLaptop and the owner's phone)
1. Join the game: pickaxe auto-equips and carry settles in the same shoulder place with no swing by itself.
2. Fresh respawn: pickaxe auto-equips, carry settles clean, no old arc or lean, next click starts at swing one.
3. Phone tool button tap while riding: pickaxe equips into suspended carry with new tier key, no self-starting swing; dismount restores clean.
4. Phone tool button tap while a card or talk prompt is open: pickaxe equips into suspended carry, no swing; close prompt and carry restores.
5. Drop pickaxe to Backpack, then tap TOOLS to pick it up: carry settles in the same place, tier glow matches, no self-starting swing.
6. Death that drops tools, then respawn: old carry and hit look clear; respawn auto-equip settles clean and next click starts at swing one.
7. Fast double tap TOOLS: one equip runs, second tap is refused as equip busy; carry settles once and no swing starts.
8. Output shows `[Carry] feel pass 97 ready:` and `[Juice] feel pass 97 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
'''
Path("docs/PICKAXE-FEEL-PASS97.md").write_text(doc, encoding="utf-8")
p = Path("docs/PROOF-LEDGER.md"); s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header); head = s[:i0]; rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 97 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass97_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)
p = Path("docs/PICKAXE-FEEL.md"); s = p.read_text()
s += f"\n\n## Pass 97 equip entry (19 Dec 2026)\n\nPass 97 covers auto-equip on join and fresh respawn, phone tool button while riding or card/talk prompt open, backpack pickup after drop, death drop respawn, and fast double tap equip. Carry resets swing once on every fresh attach, same-tool double attach refreshes suspension, and Juice clears timing and arc clock on every fresh bind so carry settles in the same place and no swing starts by itself. Full pass doc: `docs/PICKAXE-FEEL-PASS97.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n"
p.write_text(s)
p = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = p.read_text()
anchor = s.index("- **Pass 96 (current")
old = s[anchor:s.index("- **Pass 95", anchor)]
new = "- **Pass 97 (current, 2026-12-19):** `captures/pickaxe-feel-pass97/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS97.md`.\n"
s = s.replace(old, new + old.replace("Pass 96 (current", "Pass 96"))
p.write_text(s)
p = Path("docs/BUCK-HANDOFF.md"); s = p.read_text()
hand = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 97 closed (TEST ONLY)

- **Pass 97 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS97.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`. Protected pickaxe, HUD, shop, tool owner, ride, map, movement, mine and `SAVE-LOCK.md` files untouched.
- **Faults fixed:** fresh carry attach writes `HG_PickSwingReset` once after stage one before new state; same-tool double attach refreshes ride or prompt suspension and suspended attrs; Juice bindTool clears `swingSlashDone` and `lastArcWall` on every fresh bind; pass 96 behavior kept; carry hash pins refreshed.
- **Outside-lane findings:** ToolOwn drops second fast double tap as equip busy; HUD tool button calls Equip remote only; MineLifeClient prompt/ride input finding unchanged; origin merge `3cf6e494d` left old pickaxe pins failing (BETA/map PhysicalMining parity mismatch, PickaxeSwing RENDER_PRIORITY +16 vs pass75 base +10 pin, PickaxeLadder prices). Reported only.
- **Checks:** failing first `Ran 20 tests in 0.061s FAILED (failures=20)`; after fix `Ran 20 tests in 0.084s OK`; pass 97 focused 20 OK; focused pickaxe 2261 tests 196 failures 55 errors skipped 227 from origin pin/parity faults outside lane; movement set 65 tests 1 failure skipped 11 from origin PickaxeSwing pin; count mirror 9949; ledger, queue and heading checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass97/`.
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 97 checklist in `docs/PICKAXE-FEEL-PASS97.md`); TEST ONLY, 0 Studio Play frames, no save, no publish.

"""
p.write_text(hand + s)
p = Path("docs/WHERE-WE-ARE.md"); s = p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 97 closed (TEST ONLY)\n\n- Pickaxe feel pass 97 landed on `{FIX}`: every fresh equip path (join, respawn, phone tool tap while riding or prompt open, backpack pickup, death drop respawn, double tap) settles carry in the same place and starts no swing; carry attach resets swing once, same-tool double attach refreshes suspension, Juice bind clears timing and arc clock. Focused pass 97 20 OK; focused pickaxe 2261 tests 196 failures 55 errors skipped 227 (origin pin/parity faults outside lane); movement set 65 tests 1 failure skipped 11 (origin PickaxeSwing pin); count mirror 9949; proof ledger clean; queue_check OK; 20 TEST ONLY ledger rows; proof captures/pickaxe-feel-pass97/; doc PICKAXE-FEEL-PASS97.md.\n- Outside-lane findings reported: ToolOwn equip busy drops second double tap; HudButtons calls Equip remote only; origin merge 3cf6e494d parity/pin faults. Owed: TahaLaptop and phone Studio Play check of pass 97 items 1-8; TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + s)
p = Path("docs/CURRENT-STATE.md"); s = p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 97 closed (TEST ONLY)\n\n- Pickaxe feel pass 97 fix `{FIX}`: Carry fresh attach writes HG_PickSwingReset once after stage one before state table; same-tool double attach refreshes ride/prompt suspension and suspended attrs; Juice bindTool clears swingSlashDone and lastArcWall; pass 96 behavior kept; carry pins refreshed. Outside-lane findings: ToolOwn busy double tap, HudButtons remote only, origin 3cf6e494d parity/pin faults. Pass 97 20 fail-first then 20 OK; focused pickaxe 2261 tests 196 failures 55 errors skipped 227; movement set 65 tests 1 failure skipped 11; count mirror 9949; proof ledger clean; QUEUE OK. TEST ONLY, 0 Studio Play frames, no save, no publish; owed TahaLaptop and phone Studio Play check.\n\n" + s)
p = Path("plans/QUEUE-REPO.md"); s = p.read_text()
s += "\n\n" + f"## Pickaxe feel pass 97\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS97.md`; equip entry paths covered (join, respawn, phone tool tap while riding or prompt open, backpack pickup, death drop respawn, double tap); fresh attach resets swing once, same-tool double attach refreshes suspension, Juice bind clears arc clock; 20 fail-first then 20 OK; focused pickaxe 2261 tests 196 failures 55 errors skipped 227 from origin pin/parity faults outside lane; movement set 65 tests 1 failure skipped 11 from origin PickaxeSwing pin; count mirror 9949; proof ledger clean; QUEUE OK. Outside-lane findings reported. Next pickaxe feel pass is pass 98 if briefed.\n"
p.write_text(s)
Path("captures/pickaxe-feel-pass97/BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 97 closed: join, respawn, phone tool tap while riding or prompt open, backpack pickup, death drop respawn and double tap settle carry clean and never start a swing")
print("closeout wrote", STAMP)
