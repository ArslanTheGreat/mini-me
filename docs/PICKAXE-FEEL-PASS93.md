# Pickaxe Feel Pass 93 - suspended carry states (TEST ONLY)

Date: 2026-12-19 01:34 CST (Saturday). Fix commit `3c6985a83`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. Carry gets a suspended branch for seat, platform stand, climb, swim and owner hoverboard riding. It drops stray `RightGrip`, restores arm and grip C0, clears blend and motion state, and reports `HG_PickCarryState = "suspended"` with HeadUp 0, IdleRest false and Blend 0. No arm or grip C0 is written while suspended.
2. `targetFor` refuses Climbing, Swimming and `HG_Riding` as well as Sit, PlatformStand and SeatPart. `ridingNow` reads `HG_Riding` on the player and character.
3. Sitting or mounting mid-swing writes `HG_PickSwingReset` once from carry and resets weight; the next click starts at swing one. Dismount clears suspended and blends the carry back without a snap.
4. Juice watches Humanoid `StateChanged` (Seated, PlatformStanding, Climbing, Swimming), `SeatPart`, `Sit`, `PlatformStand` and `HG_Riding` on player and character. It clears swing timing, touch drag and the look. `swingSlash` and `onImpact` refuse suspended states, so no arc, bar, number or sound sticks. Juice has no `SetAttribute` writes.
5. Low frame rate dt spikes stay clamped to 0.1 s (1/60 fallback), `smoothValue` also clamps, and blend step is at most one third. Suspension clears weight so no weight is stuck.
6. Added pass 93 markers and ready prints in both files; carry hash pins refreshed.

## Seat, hoverboard, climb, swim and frame-gap findings (outside lane untouched)
- Hoverboard is not a Seat: `server/Hoverboard.luau` welds the root to the deck and sets `player.HG_Riding`. Server and map copies were read only, not edited.
- No ladder or water script reaches the player in this repo. Climbing can still occur on a TrussPart (one exists in the map Outfitters); `People.luau` disables Climb/Swim for NPCs only. No Terrain water script exists. Carry handles both if reached.
- Scenario checks cover Seat (`Sit`, `SeatPart`, Seated state), PlatformStanding, Climbing, Swimming and frame gaps (0.1 s cap).

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau`, `SAVE-LOCK.md`, `Hoverboard.luau` and map files, `Clutter.luau`, `People.luau`.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass93_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.025s FAILED (failures=11, errors=9)`. After fix: `Ran 20 tests in 0.024s OK`.
- Focused pickaxe: `Ran 2181 tests in 2.359s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.276s OK (skipped=1)`.
- Count mirror 9709 before merge; 9749 final on the merged tree (origin map audit pass 54 and card audit pass 55 kept both sides).

## Proof (`captures/pickaxe-feel-pass93/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Studio Play check for pass 93 (owed on TahaLaptop and the owner's phone)
1. Sit in a seat: arm and grip return to rest; pickaxe does not stick in the seat; no stray grip.
2. Ride the owner's hoverboard: carry suspends while riding and returns cleanly on dismount.
3. Sit down mid-swing: swing look cancels; no arc, bar, number or sound sticks; next click starts at swing one.
4. Stand up or dismount: carry blends back smoothly; head clear; no inverted pose.
5. Low frame rate or long gap: head does not jump or invert; blend completes cleanly.
6. If climb or swim is reached: carry stays off during the state and returns cleanly after.
7. Output shows `[Carry] feel pass 93 ready:` and `[Juice] feel pass 93 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
