# Pickaxe Feel Pass 86: screen layers, respawn lifetime, hidden GUI and pool cleanup (TEST ONLY)

Pass 86 changes only `PickaxeJuiceClient.luau` (BETA and map copies), tests, proof and docs. `PickaxeJuice.luau`, `PickaxeCarry.luau`, protected `Pickaxe.luau`, `Tools.luau`, Boofy read-only files, `MineLifeClient.luau`, movement and mine stay untouched. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `c6f5bb8f6`. Date: 2026-12-19 00:20 CST (Saturday).

## Real faults fixed
1. **Juice drew over Boofy menus.** `HG_Juice` had `DisplayOrder = 8`, above GearPanel and PlayerMoves 6 and PickaxeClient 7, and had no explicit z-order rule. It is now `DisplayOrder = 4` with `ZIndexBehavior = Enum.ZIndexBehavior.Sibling`, so hit bar, flash and numbers stay under the Boofy HUD 5, menus 6 and 7, TalkBox 41, doors 55 and cards 60. No Boofy layer is changed.
2. **A destroyed or missing own GUI could break hits with a red error.** Added `buildJuiceGui()` and `guiReady()`: both use `pcall`; a missing `playerGui` returns false quietly; a destroyed own `HG_Juice` is rebuilt once with its hit bar and flash, with the same attributes and parenting. Only `HG_Juice` is destroyed or rebuilt, never a Boofy layer.
3. **A disabled own GUI still ran flash, bar, slash and number writes.** `slash`, `impactFrameFlash` and `floatNumber` now return early when `guiReady()` is false. A disabled layer fails quietly with no token bump and no writes; the next hit after re-enable shows again.
4. **Respawn lifetime is pinned.** The ScreenGui keeps `ResetOnSpawn = false`, `IgnoreGuiInset = true`, `DisplayOrder = 4` and sibling z-order, in both the first build and the rebuild. The respawn path does not recreate the ScreenGui or destroy the pool; one ScreenGui with two GUI children stays in PlayerGui over many respawns.
5. **Pool reuse is pinned.** Number hosts stay two, slash slots stay `slashSlots` (default four), `floatNumber` and `slash` create no parts per hit, and a pool rebuild destroys the old flash, chips, numbers, slash, sparks, stars, rings, weak spots, break shades and sparks before making a new fixed set. No pile after a long session, respawn or rejoin.
6. New ready print `[Juice] feel pass 86 ready:`.

## What stays out (open owner calls)
Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement. `PickaxeCarry.luau` and `PickaxeJuice.luau` stay untouched. No fault found outside the lane for this pass.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass86_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.031s FAILED (failures=11, errors=9)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.026s OK`.
- Focused pickaxe: `Ran 2041 tests in 1.569s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.274s OK (skipped=1)`.
- Count mirror 9349 before merge; 9349 final on the merged tree (origin NPC pass 49, card pass 50 and map pass 49 kept both sides).

## Proof (`captures/pickaxe-feel-pass86/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 86 (owed on TahaLaptop and the owner's phone)
1. Hit a seam: hit bar and flash stay under Boofy HUD, talk box, card panel and open menus. Open a menu in the same frame as a hit: menu on top, number clears.
2. Respawn once and several times with the pickaxe in hand: bar, flash and numbers still work; PlayerGui has one HG_Juice ScreenGui with its two children.
3. Disable or hide the juice layer and hit a seam: no red errors, no stuck bar. Re-enable and hit again: effects return.
4. Long session with many swings, respawns and rejoins: no pile of labels, arcs or hosts in HG_Juice or PlayerGui.
5. Output shows `[Juice] feel pass 86 ready:`; R6 only, C0 only, no red errors.
