# Pickaxe Feel Pass 93 notes (TEST ONLY)

Closed 2026-12-19 01:34 CST (Saturday). Fix commit `3c6985a83`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: carried pickaxe while not standing or walking normally (seated, owner's hoverboard, platform standing, climb, swim, low frame rate dt gaps, sitting or dismounting mid-swing) in `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`.

## Faults fixed (source was wrong)
1. **Seated or platform standing entered the swing drop pose.** `targetFor` returned 0, but `step` treats target 0 as the swing look, so it still wrote drop, lean and lift and the swing pose while seated. Added a suspended branch before the normal blend: drop any stray `RightGrip`, restore `HGGrip.C0` and `Right Shoulder.C0`, clear weight, drop, lean, lift and all motion memory, and report carry suspended with HeadUp 0. No C0 is written while suspended.
2. **No hoverboard handling.** The hoverboard server sets `HG_Riding` on the player and welds the root; carry never read it. Added `ridingNow` and `suspendedFor`; carry suspends while `HG_Riding` is true and returns clean on dismount.
3. **Climbing and swimming were not checked.** Added Humanoid state checks for Seated, PlatformStanding, Climbing and Swimming in both carry and juice.
4. **Sitting or mounting mid-swing did not cancel the held swing cleanly.** Carry now writes `HG_PickSwingReset` once when entering suspension from a swing and resets weight so the next click starts at swing one. Juice watches Humanoid `StateChanged`, `SeatPart`, `Sit`, `PlatformStand` and `HG_Riding` on the player and character; `cancelSuspendedLook` clears swing timing, touch drag and the look. `swingSlash` and `onImpact` also refuse suspended states, so no arc, bar, number or sound plays. Juice still writes no `SetAttribute`.
5. **Dismount stays smooth.** `st.suspended` clears on the normal step path; weight starts at 0 and the existing capped blend and monotonic ease return the shoulder carry without a snap or inversion.

## Seat, hoverboard, climb, swim and frame-gap findings (not edited outside lane)
- **Seat state:** `server/Hoverboard.luau` does not use a Seat; it welds `HumanoidRootPart` to the deck and sets `player.HG_Riding` true/false. Map props have seat-looking planks in `server/Clutter.luau` but no Seat instance code. No outside-lane file was edited.
- **Climbing and swimming:** this lane has no ladder or water script that reaches the player. Players can still enter Roblox Climbing if they touch a TrussPart (the map Outfitters has one); `server/People.luau` disables Climb/Swim only for NPCs. No Terrain water script exists in the repo. Carry handles both states if reached.
- **Low frame rate:** `step` clamps `dt` to 0.1 s with a 1/60 fallback; `smoothValue` also clamps to 0.1 s; `blendStep` is at most one third of the blend. A long gap cannot jump or invert the head or overfill weight; suspension resets weight to 0.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau`, `SAVE-LOCK.md`, `Hoverboard.luau` and map files, `Clutter.luau`, `People.luau`.

## Files
- `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and map copy (byte-identical).
- `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and map copy (byte-identical).
- `scripts/test/test_pickaxe_feel_pass93_round01..20.py`; carry hash pin refreshed in pass 85-91 scope tests.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.025s FAILED (failures=11, errors=9)`.
- After fix: `Ran 20 tests in 0.024s OK`.
- Focused pickaxe: `Ran 2181 tests in 2.359s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.276s OK (skipped=1)`.
- Count mirror 9709 before merge; 9749 final on the merged tree (origin map audit pass 54 and card audit pass 55 kept both sides).
