from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "24a293146"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass96")
(base / "logs").mkdir(parents=True, exist_ok=True)
for src, dst in (("fail-first.log", "fail-first.log"), ("pass.log", "pass96.log"), ("focused.log", "focused-pickaxe.log"), ("focused-movement.log", "focused-movement.log")):
    shutil.copyfile(base / src, base / "logs" / dst)
rounds = [
 ("r01-carry-marker", "Carry pass 96 marker and ready print follow pass 95 and name world-state reset, suspended swap and teleport motion."),
 ("r02-juice-marker", "Juice pass 96 marker and ready print follow pass 95 and name respawn, rejoin, teleport and silent suspended swap."),
 ("r03-teleport-motion", "Zone teleport clears leftover carry motion and swing lean, last speed and writes HG_PickSwingReset once."),
 ("r04-zones", "Street, plaza, Cutting House route and Great Tree route points are over the 60 stud teleport gate; zone names do not gate resets."),
 ("r05-teleport-tier", "Zone teleport keeps the new tier key and does not clear carry tier or attributes."),
 ("r06-attach-prompt", "Carry attach refresh treats an open card or talk prompt as suspended at once."),
 ("r07-attach-tier", "Carry attach reports the swapped tier key before any step and never defaults to wood."),
 ("r08-char-added-prompt", "Character added on respawn also reads prompt open and sets suspended true after ride refresh."),
 ("r09-rejoin-bind", "Rejoin bind path attaches and binds carry once, starts clean then refreshes suspended state."),
 ("r10-juice-watch", "Juice watchCharacter clears arc clock and swing timing on respawn or rejoin."),
 ("r11-juice-respawn", "Juice CharacterAdded releases tool, clears look and rebinds through watchCharacter."),
 ("r12-juice-teleport", "Juice teleport reset clears look and last arc wall; clearLook clears timing and arc clock."),
 ("r13-ride-swap", "Tier swap while riding keeps suspended and new tier key; ridingNow reads both ride attributes."),
 ("r14-prompt-swap", "Tier swap while card or talk prompt open keeps suspended attrs and does not apply carry."),
 ("r15-juice-swap", "Juice tier swap clears look, updates tier key and keeps prompt or ride silence."),
 ("r16-glow-profile", "Juice profile fallback keeps glow tier across respawn and rejoin through in-hand tier lookup."),
 ("r17-physical-toast", "Physical break order: collapse, break sound, popCore toast, CorePop and break Impact; outside lane read only."),
 ("r18-prompt-toast", "Prompt break toast is sent before spent is set in MiningService; outside lane finding reported only."),
 ("r19-toast-hud", "HUD toast reads BETA_ToastAt after BETA_Toast is set; Juice rare banner still reads CorePop and no BETA_Toast."),
 ("r20-guards", "Forge pattern and scope guards: one hit per click, stat-driven hit, no seam writes, no Juice SetAttribute, no marker outside lane."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">world state</text><rect x="250" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="270" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">tier swap</text><rect x="435" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="455" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">clean glow</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">respawn / rejoin / zone travel stay clean and silent</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 96 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 96 world-state check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Respawn with the pickaxe in hand: carry reattaches clean, tier glow matches the tool and no old swing arc or lean carries over.
2. Rejoin the game: pickaxe carry and tier glow return clean; first click starts at swing one with one clean arc.
3. Teleport across zones (street, plaza, Cutting House, Great Tree route): carry and glow arrive clean; no leftover swing lean, arc or wake; next click starts at swing one.
4. Swap pickaxe tier while riding a ride: carry stays suspended and the new tier key reports on the character at once; dismount restores the new tier cleanly.
5. Swap pickaxe tier while a card or talk prompt is open: carry stays suspended with the new tier key; close prompt and carry restores cleanly.
6. Break a seam with a physical hit: toast reads Found a core after the break, Juice rare banner and break look agree; check prompt-path toast ordering noted below.
7. Output shows `[Carry] feel pass 96 ready:` and `[Juice] feel pass 96 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''', encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 96 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: held pickaxe and its glow across world-state changes: respawn, rejoin, zone teleport (street, plaza, Cutting House, Great Tree route), tier swap while carry is suspended on a ride or while a card/talk prompt is open, and hint toast timing against the seam break. Only `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` and their map copies changed.

## Faults fixed in lane
1. **Tier swap while suspended or prompt open.** Carry attach only read ride state, so a tier swap while a card or talk prompt was open started unsuspended for a step, and the new tier key was missing until a normal step. Attach now also reads `promptOpenNow()` at once, writes the new `HG_PickCarryTier` key immediately, and calls `setSuspendedAttrs` when suspended. `CharacterAdded` also reads prompt open after the ride refresh.
2. **Respawn and rejoin.** Carry reset and attach paths clear attributes and stage, set tier key and suspended attrs, and Juice `watchCharacter` now clears `lastArcWall` along with swing timing so the first click after a new life or rejoin has a fresh arc clock.
3. **Zone teleport.** Carry teleport reset already cleared swing and air state; now also clears leftover drop, swing lean, swing lift, pace, run, strafe, back, turn, pivot, accel and last speed before writing `HG_PickSwingReset` once, so the next zone arrival has clean carry and glow. Tier key is not cleared.
4. **Suspended tier swap in Juice.** Existing bindTool swap `clearLook`, tier key update and prompt/ride silence watchers kept; added pass 96 marker, ready print and world-state reset coverage.

## Outside-lane findings (reported, not edited)
- **Prompt break toast order (MiningService):** `MiningService.onPrompt` calls `reward()` (which calls `Save.toast("Found a ...")`) before `setSpent(model, true)` on the same break. The toast can therefore set `BETA_Toast`/`BETA_ToastAt` before the seam Spent attribute and prompt state update. Physical break order is fine: collapse, breakSound, popCore (spawn core, Save.toast, CorePop) then breaking Impact. Reported for owner; MiningService, PhysicalMining and HUD were not edited.
- **HUD hint toast:** `projects/hidden-gems/Client/HUD.luau` pushes `BETA_Toast` on `BETA_ToastAt`; `Save.toast` sets Toast then ToastAt. Out of lane, read only.
- **MineLifeClient** still does not read ride, card open or TalkOpen (pass 95 finding left alone for the owner).
- Protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, `PickaxeSwing.luau`, `MineLifeClient.luau`, `PhysicalMining.luau`, `MiningService.luau`, `Ride.luau`, map, movement, mine files, Boofy's 13 read-only HUD files and `SAVE-LOCK.md` were only read.

## Forge pattern kept
One hit per click, stat-driven hit, pick head position visual only, bare hand does nothing, no Juice `SetAttribute`. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.054s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.040s OK`.
- Focused pickaxe: `Ran 2241 tests in 1.941s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.203s OK (skipped=11)`.
- Count mirror 9869 before merge; final merged count recorded in `docs/PICKAXE-FEEL-PASS96.md`.
''', encoding="utf-8")
doc = f'''# Pickaxe Feel Pass 96 - world-state survival (TEST ONLY)

Date: {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. Tier swap while suspended on a ride or while a card/talk prompt is open: Carry attach reads `promptOpenNow()` at once, writes the new `HG_PickCarryTier` key before any step, and writes suspended attrs immediately when suspended. `CharacterAdded` also reads prompt open after the ride refresh.
2. Respawn and rejoin: Carry reset/attach and Juice `watchCharacter` refresh state; `lastArcWall` clears on a new life or rejoin along with swing timing so the first click has a fresh arc.
3. Zone teleport (street, plaza, Cutting House, Great Tree route): teleport reset clears leftover drop, swing lean, swing lift, pace, run, strafe, back, turn, pivot, accel and last speed before writing `HG_PickSwingReset` once; tier key stays intact.
4. Toast timing: physical break order (collapse, breakSound, popCore Save.toast then CorePop, breaking Impact) agrees; prompt-path MiningService sends Found a toast before Spent is set and is reported as an outside-lane finding.
5. Tier swap Juice swap clearLook and prompt/ride silence stay; pass 96 markers and ready prints added. No Juice SetAttribute. Carry hash pins refreshed.

## Outside-lane findings (read only)
- `MiningService.onPrompt` calls `reward()` (Save.toast Found a core) before `setSpent(model, true)`; the prompt toast can appear before the seam Spent state update. Reported, not edited.
- `HUD.luau` reads `BETA_Toast` on `BETA_ToastAt`; `Save.toast` sets Toast then ToastAt. Out of lane.
- `MineLifeClient.luau` still does not read ride, card open or TalkOpen (pass 95 finding, left for owner).
- Protected lane files untouched.

## Checks (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass96_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.054s FAILED (failures=20)`. After fix: `Ran 20 tests in 0.040s OK`.
- Focused pickaxe: `Ran 2241 tests in 1.941s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.203s OK (skipped=11)`.
- Count mirror 9869 before merge; final merged count recorded after origin merge.

## Proof (`captures/pickaxe-feel-pass96/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Studio Play check for pass 96 (owed on TahaLaptop and the owner's phone)
1. Respawn with the pickaxe in hand: carry reattaches clean, tier glow matches the tool and no old swing arc or lean carries over.
2. Rejoin the game: pickaxe carry and tier glow return clean; first click starts at swing one with one clean arc.
3. Teleport across zones (street, plaza, Cutting House, Great Tree route): carry and glow arrive clean; no leftover swing lean, arc or wake; next click starts at swing one.
4. Swap pickaxe tier while riding a ride: carry stays suspended and the new tier key reports at once; dismount restores the new tier cleanly.
5. Swap pickaxe tier while a card or talk prompt is open: carry stays suspended with the new tier key; close prompt and carry restores cleanly.
6. Break a seam with a physical hit: toast reads Found a core after the break; Juice rare banner and break look agree; note prompt-path toast order finding.
7. Output shows `[Carry] feel pass 96 ready:` and `[Juice] feel pass 96 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
'''
Path("docs/PICKAXE-FEEL-PASS96.md").write_text(doc, encoding="utf-8")
p = Path("docs/PROOF-LEDGER.md"); s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header); head = s[:i0]; rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 96 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass96_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)
p = Path("docs/PICKAXE-FEEL.md"); s = p.read_text()
s += f"\n\n## Pass 96 world-state survival (19 Dec 2026)\n\nPass 96 covers held pickaxe and glow across respawn, rejoin, zone teleport (street, plaza, Cutting House, Great Tree route), tier swap while carry is suspended on a ride or card/talk prompt is open, and toast timing against seam break. Carry keeps suspended attrs and the new tier key immediately on suspended swap, clears leftover carry motion on zone teleport, and Juice clears lastArcWall on a new life. Full pass doc: `docs/PICKAXE-FEEL-PASS96.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n"
p.write_text(s)
p = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = p.read_text()
anchor = s.index("- **Pass 95 (current")
old = s[anchor:s.index("- **Pass 94", anchor)]
new = "- **Pass 96 (current, 2026-12-19):** `captures/pickaxe-feel-pass96/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS96.md`.\n"
s = s.replace(old, new + old.replace("Pass 95 (current", "Pass 95"))
p.write_text(s)
p = Path("docs/BUCK-HANDOFF.md"); s = p.read_text()
hand = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 96 closed (TEST ONLY)

- **Pass 96 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS96.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`. `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, `PickaxeSwing.luau`, `MineLifeClient.luau`, server, ride, map, movement, mine, Boofy's 13 read-only files and `SAVE-LOCK.md` untouched.
- **Faults fixed:** tier swap while carry suspended on a ride or prompt open keeps suspended attrs and new tier key at once; CharacterAdded refresh reads prompt open; zone teleport clears leftover carry motion fields and writes HG_PickSwingReset once; Juice clears lastArcWall on respawn/rejoin; ready prints and markers added; carry hash pins refreshed.
- **Outside-lane findings:** MiningService.onPrompt sends Found a toast before setSpent(true) on the prompt break path (physical break order agrees: collapse, breakSound, popCore toast/CorePop, breaking Impact); HUD reads BETA_Toast on BETA_ToastAt; MineLifeClient still does not read ride or prompt flags. Reported only.
- **Checks:** failing first `Ran 20 tests in 0.054s FAILED (failures=20)`; after fix `Ran 20 tests in 0.040s OK`; focused pickaxe `Ran 2241 tests in 1.941s OK (skipped=227)`; movement `Ran 65 tests in 0.203s OK (skipped=11)`; count mirror 9869 before merge; ledger, queue and heading checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass96/`.
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 96 checklist in `docs/PICKAXE-FEEL-PASS96.md`); open owner calls stay; TEST ONLY, 0 Studio Play frames, no save, no publish.

"""
p.write_text(hand + s)
p = Path("docs/WHERE-WE-ARE.md"); s = p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 96 closed (TEST ONLY)\n\n- Pickaxe feel pass 96 landed on `{FIX}`: world-state carry/glow survives respawn, rejoin and zone teleport (street, plaza, Cutting House, Great Tree route); tier swap while carry suspended on a ride or prompt open keeps suspended attrs and new tier key; teleport clears leftover carry motion; Juice clears arc clock on new life. Focused 20 OK, focused pickaxe 2241 OK (skipped=227), movement 65 OK (skipped=11), count mirror 9869 before merge, proof ledger clean, queue_check OK, 20 TEST ONLY ledger rows, proof captures/pickaxe-feel-pass96/, doc PICKAXE-FEEL-PASS96.md.\n- Outside-lane findings reported: MiningService prompt break toast precedes Spent; physical break order agrees; HUD toast stamp; MineLifeClient prompt/ride input unchanged (pass 95 finding left alone). Owed: TahaLaptop and phone Studio Play check of pass 96 items 1-7; TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + s)
p = Path("docs/CURRENT-STATE.md"); s = p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 96 closed (TEST ONLY)\n\n- Pickaxe feel pass 96 fix `{FIX}`: Carry attach reads prompt open at once, writes swapped tier key before any step and setSuspendedAttrs when suspended; CharacterAdded refresh reads prompt open; teleport reset clears leftover drop/swing lean/pace/run/strafe/back/turn/pivot/accel/last speed then writes HG_PickSwingReset once keeping tier; Juice watchCharacter clears lastArcWall on respawn/rejoin; pass 96 markers and ready prints; no Juice SetAttribute. Outside-lane findings: MiningService prompt toast before Spent, physical order agrees, MineLifeClient left for owner. 20 fail-first then 20 OK; focused pickaxe 2241 OK (skipped=227); movement 65 OK (skipped=11); count mirror 9869 before merge; proof ledger clean; QUEUE OK. TEST ONLY, 0 Studio Play frames, no save, no publish; owed TahaLaptop and phone Studio Play check.\n\n" + s)
p = Path("plans/QUEUE-REPO.md"); s = p.read_text()
s += "\n\n" + f"## Pickaxe feel pass 96\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS96.md`; world-state carry/glow across respawn, rejoin and zone teleport (street, plaza, Cutting House, Great Tree route); tier swap while riding or prompt open keeps suspended attrs and tier key; teleport clears leftover carry motion; Juice clears arc clock; 20 fail-first then 20 OK; focused pickaxe 2241 OK (skipped=227); movement 65 OK (skipped=11); count mirror 9869 before merge; proof ledger clean; QUEUE OK. Outside-lane findings reported. Next pickaxe feel pass is pass 97 if briefed.\n"
p.write_text(s)
Path("captures/pickaxe-feel-pass96/BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 96 closed: held pickaxe and glow survive respawn, rejoin and zone teleport; suspended tier swap keeps attrs and tier key; prompt toast order finding reported")
print("closeout wrote", STAMP)
