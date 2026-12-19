# Pickaxe Feel Pass 94 notes (TEST ONLY)

Closed 2026-12-19 02:43 CST (Saturday). Fix commit `98a3c1170`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: the second riding attribute `HG_Ride` from `Server/Ride.luau`, and the suspended-state bridge across skates, bike, reli_bike, hoverboard, ride switching and respawn.

## What changed
1. **Carry** (`PickaxeCarry.luau`): `ridingNow` now treats `HG_Riding == true` or a non-empty `HG_Ride` on the player or character as riding. `rideValue` treats nil and empty as off. `targetFor` refuses non-empty `HG_Ride` on player and character while keeping `HG_Riding`. `suspendedFor` uses `ridingNow`, so carry suspends on mount and clears only when both attributes are gone.
2. **Respawn**: `attach` starts from `ridingNow(character)` after keeping the pass 93 `suspended = false` field. The `CharacterAdded` path calls `ridingNow(target)` again after `reset` and attach, so a ride left set on the player keeps the carry suspended until `Ride.drop` clears it.
3. **Juice** (`PickaxeJuiceClient.luau`): keeps both pass 93 `HG_Riding` watchers; adds `player` and `character` `GetAttributeChangedSignal("HG_Ride")` watchers through `cancelRideLookIfActive`, which only cancels for a non-empty id. `suspendedReasonNow` reads `HG_Ride` on player and character. `watchCharacter` reads the player and character ride again on respawn or rejoin and cancels a stale held look. `swingSlash` and `onImpact` guards still use `suspendedReasonNow`. Juice has no `SetAttribute`.
4. **Switch bridge**: both attributes are OR-ed in one helper, so setting `HG_Ride` then `HG_Riding` (or reverse) keeps carry suspended with no false frame. Both gone clears.
5. **No ride writes**: neither client writes `HG_Ride` or `HG_Riding`. Pass 94 markers and ready prints added in order after pass 93. Carry hash pins refreshed; pass 91 writer scan now includes map scripts because the map server `Ride.luau` writes `HG_Ride`.

## Ride.luau behavior read from the real mount code (not edited)
- `Server/Ride.luau` exists in the map; `Client/RideClient.luau` listens to `HG_Ride`.
- `skates`: worn on both feet; saves `{ walk }`; no `HipHeight` change; sets WalkSpeed and then `player:SetAttribute("HG_Ride", "skates")`.
- `bike` and `reli_bike`: mounted models under the rider per the comments; save jump values and WalkSpeed, set `UseJumpPower = false`, `JumpHeight = 0`, store base in `hum:SetAttribute("BETA_RideHipBase", base)`, set `HipHeight = base + R.seat` (1.0), set WalkSpeed, then `HG_Ride` to the id.
- `hoverboard`: Ride kind board uses `dressBoard`, adds `R.boardLift` (0.35) to HipHeight, and sets `HG_Ride = "hoverboard"`. Separately `server/Hoverboard.luau` sets `HG_Riding` true/false. Both are supported.
- `Ride.drop` restores base HipHeight, clears `HG_Ride` to nil, and clears `HG_RideSpeed`, `HG_RideWhy`, `HG_RideBlocked` and `HG_Gliding`. `CharacterAdded` calls `Ride.drop`.
- No `Seat` is used by Ride.luau. Carry and juice do not depend on Roblox Seat for any ride.
- Other attributes found by grep in Ride.luau / Hoverboard.luau: `HG_RideSpeed`, `HG_RideWhy`, `HG_RideBlocked`, `HG_Gliding` (glide phase only), `HG_Focus`, `HG_FocusItem` (camera hold), `BETA_RideHipBase` (Humanoid base height bookkeeping), `HG_HasBoard`. None is a second riding signal, so carry and juice do not read them as ride state. Reported, not modified.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau`, `SAVE-LOCK.md`, and the ride and map files.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.171s FAILED (failures=17, errors=3)`.
- After fix: `Ran 20 tests in 0.047s OK`.
- Focused pickaxe: `Ran 2201 tests in 4.572s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.441s OK (skipped=1)`.
- Count mirror 9789 before merge; 9829 final on the merged tree (origin NPC audit pass 53 and card audit pass 56 kept both sides).
