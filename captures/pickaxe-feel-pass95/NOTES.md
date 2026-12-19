# Pickaxe Feel Pass 95 notes (TEST ONLY)

Closed 2026-12-19 02:53 CST (Saturday). Fix commit `fac130d25`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: mid-swing interruption in carry and juice: tool swap/unequip, card or talk prompt open and close, fast clicks, suspended clicks and a server hit one frame late. Only `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` and their map copies changed.

## Faults fixed in lane
1. **Card/talk prompts were not watched.** Carry and Juice now detect `HG_RevealCardOpen == true` on PlayerGui and `TalkOpen == true` on the `HG_TalkBox` child. Carry refuses target and suspends with reason prompt while open. Juice watches PlayerGui `HG_RevealCardOpen`, existing and late-created `HG_TalkBox` `TalkOpen`, and cancels the held swing look at open. Closing leaves carry free and the next click starts at swing one.
2. **Suspended swing reset repeated every frame.** Carry suspended branch wrote `HG_PickSwingReset` whenever `wasSwinging` or the swing was active, but never cleared `st.wasSwinging`. It now writes once and clears the flag; a held suspended frame does not write again.
3. **Tool swap or unequip mid-swing did not reset from detach.** Carry detach now records whether a swing was active, restores arm and grip, drops stray RightGrip, clears state, and writes `HG_PickSwingReset` once before dropping state. Juice bindTool swaps clear the look; releaseTool clears swing timing, touch drag, arc clock, tool and tier.
4. **One-frame-late server hit could draw a second fallback arc.** Idle combo phase clears `swingSlashDone` for the next click, so a late Impact could run the fallback slash even after the click already showed its arc. Added `lastArcWall`; `swingSlash` records when the arc showed; `onImpact` skips the duplicate fallback arc within 0.45 s but still plays impact star, frame, number and sound once. New phase active or fresh rapid frame clears `lastArcWall` so the next click arcs normally. Cleared on look reset, releaseTool, suspend and `HG_PickSwingReset`.
5. **Rapid pattern frames.** Fresh frame watcher and new active phase reset click arc state so down, left, right clicks each arc once; duplicate signals for one click stay guarded by `swingSlashDone`. Pass 94 and 93 watchers unchanged.

## Outside-lane findings (reported, not edited)
- `MineLifeClient.luau` (outside lane) owns click input and the three-swing pattern. `swing()` ignores clicks during cooldown (`nextSwingAt`) and `PickaxeClip.patternTap` ignores taps while a swing is active; there is no click queue. Extra fast taps are dropped by design, so one hit per click stays true and the pattern cannot stick. This matches the Forge pattern and needs no lane change.
- `MineLifeClient.luau` checks only Sit/PlatformStand and `EdgeMenu` for input; it does not read `HG_Ride`, `HG_Riding`, `HG_RevealCardOpen` or TalkBox `TalkOpen`. A tap behind a card/talk prompt or while riding can still advance the pattern and send a Swing to the server; carry and Juice stay suspended and silent, so no visual look shows. Reported for buck/owner; `MineLifeClient.luau` was not edited.
- Talk prompt flag is `TalkOpen` on the ScreenGui child `HG_TalkBox`, not `HG_TalkOpen` on PlayerGui (pass 56 noted `HG_TalkOpen` has no writer). Juice and Carry read the real `TalkOpen` flag.
- `PickaxeSwing.luau` fires Impact at contact; a frame delay can land it after combo phase idle. Juice keeps the hit look and avoids the duplicate arc as above.
- Protected `Pickaxe.luau`, `PickaxeJuice.luau`, `PickaxeSwing.luau`, `PickaxeClip.luau`, `MineLifeClient.luau`, `PhysicalMining.luau`, `Ride.luau` and map files were only read.

## Forge pattern kept
One hit per click, one sound per click, stat-driven hit number from `Juice.hitPoints` and `LastHitPoints`, pick head position visual only (`pickaxeHeadPoint`), bare hand makes no arc and no sound, no Juice `SetAttribute`. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.075s FAILED (failures=15, errors=5)`.
- After fix: `Ran 20 tests in 0.043s OK`.
- Focused pickaxe: `Ran 2221 tests in 2.888s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.422s OK (skipped=1)`.
- Count mirror 9849 before merge; final merged count recorded in `docs/PICKAXE-FEEL-PASS95.md`.
