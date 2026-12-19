# Pickaxe Feel Pass 87: one click, one hit look and the right event order (TEST ONLY)

Pass 87 changes only `PickaxeJuiceClient.luau` (BETA and map copies), tests, proof and docs. `PickaxeJuice.luau`, `PickaxeCarry.luau`, protected `Pickaxe.luau`, `Tools.luau`, Boofy read-only files, `MineLifeClient.luau`, movement, mine and server stay untouched. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `0b1ac7e8b`. Date: 2026-12-19 00:27 CST (Saturday).

## Event names and order (read from files outside the lane, none changed)
- Remote: `ReplicatedStorage.MineLifeRemotes.Impact(face, tier, trail, breaking)`; `CorePop(at, rank)` is the rare ore banner only.
- Seam attributes written before the Impact: `MineStr`, `LastHitPoints`, `Stage`, `DamageStage`, `StageName`, and `Spent` on a break.
- (a) Plain seam hit: one `Impact(..., false)`.
- (b) Breaking hit: `Impact(..., false)` first, then `collapse` and `popCore`, then `Impact(..., true)` for the same click.
- (c) Ore hit: one `Impact(face, "ore", hitColour, false)`, no break event.
- (d) Break that drops ore: `Impact(..., false)`, then `CorePop` banner, then `Impact(..., true)`; `CorePop` adds no bar, flash, arc or number.
- No fault found in the server order itself; the fault was how the client handled the two Impact events.

## Real faults fixed
1. **Breaking hit missed its stronger look.** The server sends the normal `false` Impact before the `true` break echo. The client drew the normal look, then dropped the `true` event as an echo. `onImpact` now reads `Spent` and `MineStr >= Hits` on the normal Impact, sets `breaking = true` before flash and all cues, and records `lastImpactBreaking = true` and `lastBreakShown = true`. The breaking click now gets the strong bar, flash, arc, crack, ring, weak spot, break dust, shade and sound.
2. **A late break echo could draw a second look.** The old echo check depended on a 0.05 s window and `lastImpactBreaking == false`. Added `breakRepeat` keyed on `lastBreakShown` for a later `breaking=true`, with no clock limit. It drops the echo and consumes the flag so the next click shows again.
3. **A break event that arrived before the normal Impact could draw twice.** Added `trailingEcho` for a normal `false` Impact after a shown break. It drops the trailing event and consumes the flag.
4. **The hit number could use wrong points.** The server writes this click's `LastHitPoints` before Impact. `onImpact` now clamps a valid `dealt` to 1-2 before `floatNumber`, falls back to `hitNumberPoints` with a break clamp when `dealt` is nil or bad, and still forces ore hits to 1. A breaking hit shows the points of that blow, not the old segment value or an ore drop.
5. **Release left the break-shown memory set.** `releaseTool` now clears `lastBreakShown = false` with the other impact dedupe fields.
6. New ready print `[Juice] feel pass 87 ready:`.

## What stays out (open owner calls)
Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement. `PickaxeCarry.luau` and `PickaxeJuice.luau` stay untouched.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass87_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.038s FAILED (failures=16, errors=4)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.040s OK`.
- Focused pickaxe: `Ran 2061 tests in 1.950s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.215s OK (skipped=1)`.
- Count mirror 9409 before merge; 9409 final on the merged tree (origin card audit pass 51 and map audit pass 50 kept both sides).

## Proof (`captures/pickaxe-feel-pass87/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 87 (owed on TahaLaptop and the owner's phone)
1. Plain seam hit: one bar, flash, arc and number with the stat points, no doubled sound or shake.
2. Breaking blow: the stronger break look shows once with the breaking blow's points; no second look arrives after it.
3. Ore hit: one ore look and number 1, never stale segment points.
4. Break with ore drop: one break hit look plus one separate rare ore banner; number is the hit points.
5. Laggy frame or phone quick hits: one look per click, never two and never none. Output shows `[Juice] feel pass 87 ready:`; R6 only, C0 only, no red errors.
