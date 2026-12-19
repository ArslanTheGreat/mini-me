# Pickaxe Feel Pass 96 - world-state survival (TEST ONLY)

Date: 2026-12-19 03:10 CST (Saturday). Fix commit `24a293146`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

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
- Count mirror 9869 before merge; 9909 final on merged tree (origin card audit passes 57 and 58 plus 20 pass 96 tests).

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
