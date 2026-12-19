# Pickaxe Feel Pass 94 - HG_Ride riding bridge (TEST ONLY)

Date: 2026-12-19 02:43 CST (Saturday). Fix commit `98a3c1170`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. Carry treats `HG_Ride` (non-nil, non-empty value, on player or character) as riding exactly like `HG_Riding == true`. `targetFor`, `ridingNow` and `suspendedFor` use both. `rideValue` treats nil and empty as off. Carry suspends on mount and clears only when both attributes are gone.
2. Juice keeps both pass 93 `HG_Riding` watchers and adds `HG_Ride` Changed watchers on player and character through `cancelRideLookIfActive` (non-empty only). `suspendedReasonNow` reads both attributes on both instances. `watchCharacter` reads the player and character ride again on respawn or rejoin. Arc, bar, number and sound stay off while suspended.
3. Switching straight from `HG_Ride` to `HG_Riding` or reverse does not flicker carry on because the check is OR-ed in one helper.
4. Respawn path: `attach` starts from `ridingNow(character)`, and `CharacterAdded` re-reads `ridingNow(target)` after reset and attach, so `HG_Ride` left non-nil keeps carry suspended until `Ride.drop` clears it. Pass 93 state watchers and `suspended = false` field stay.
5. Neither client writes `HG_Ride` or `HG_Riding`. Juice has no `SetAttribute`. Pass 94 markers and ready prints added after pass 93.

## Ride.luau facts (read only, not edited)
- `skates` are worn on the feet; no HipHeight change; `HG_Ride = "skates"` at mount.
- `bike` and `reli_bike` are mounted; save base HipHeight in Humanoid `BETA_RideHipBase`; set `HipHeight = base + R.seat`; `HG_Ride` = id.
- `hoverboard` in Ride uses board lift 0.35 and `HG_Ride = "hoverboard"`; separate Hoverboard.luau sets `HG_Riding`. Both work.
- `Ride.drop` restores HipHeight and clears `HG_Ride` to nil; `CharacterAdded` calls `Ride.drop`. No Seat dependency.
- Other Ride/Hoverboard attributes: `HG_RideSpeed`, `HG_RideWhy`, `HG_RideBlocked`, `HG_Gliding`, `HG_Focus`, `HG_FocusItem`, `BETA_RideHipBase`, `HG_HasBoard`. None is a second riding signal; reported, untouched.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau`, `SAVE-LOCK.md`, and the ride and map files.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass94_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.171s FAILED (failures=17, errors=3)`. After fix: `Ran 20 tests in 0.047s OK`.
- Focused pickaxe: `Ran 2201 tests in 4.572s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.441s OK (skipped=1)`.
- Count mirror 9789 before merge; 9829 final on the merged tree (origin NPC audit pass 53 and card audit pass 56 kept both sides).

## Proof (`captures/pickaxe-feel-pass94/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Studio Play check for pass 94 (owed on TahaLaptop and the owner's phone)
1. Mount skates while holding the pickaxe: carry suspends at once; dismount returns arm and grip to shoulder rest cleanly.
2. Mount bike and reli-bike: carry suspends at once while HipHeight rises; dismount returns cleanly with no snap.
3. Mount any ride mid-swing: swing look cancels at once; no arc, bar, number or sound sticks; next click starts at swing one.
4. Switch straight between ride types or between `HG_Ride` and `HG_Riding`: carry does not flicker on between them.
5. Respawn while `HG_Ride` is still set: carry stays suspended until `Ride.drop` clears it, then returns cleanly.
6. Hoverboard still suspends through `HG_Riding` true and returns cleanly on dismount.
7. Output shows `[Carry] feel pass 94 ready:` and `[Juice] feel pass 94 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
