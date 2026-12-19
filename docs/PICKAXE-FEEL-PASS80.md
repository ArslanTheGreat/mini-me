# Pickaxe Feel Pass 80 (TEST ONLY)

Pickaxe feel pass 80, repo side only, on main 4c69f9b73 (pass 79 landed). Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`,
`Tools.luau`, the 13 Boofy read-only files, movement and the mine stay untouched. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `b66be46fc`. Date: 2026-12-18 22:59 CST (Friday).

## Focus: every pickaxe tier in feel and juice

Tier ids read from `projects/hidden-gems-beta/src/shared/PickaxeLadder.luau` `rows`: wood, stone, copper, iron, gold, crystal,
obsidian, uranium, in that order (the same ids the ladder and the tools use).

## Real faults fixed

### PickaxeCarry.luau

1. **Carry reported no tier at all.** There was no exact tier mapping or tier attribute on the carry side. Added `TIER_KEYS` (all eight ids, exact order and case) and `tierKeyFor(tool)`, which checks `ToolId == "pickaxe"`, reads the `Tier` attribute, requires a string, and matches an exact key in `TIER_KEYS`; anything else returns nil. No default tier and no lowercasing.
2. **Stale tier report on unequip.** `clearAttributes` now clears `HG_PickCarryTier` beside `HG_PickCarryIdleRest`.
3. **`step` reports the tool's real tier key.** `character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))` runs after `HG_PickCarryStage`. A missing or wrong-case tier reports nil, not wood or a guessed tier.
4. New `FEEL_PASS_80 = 80` constant and `[Carry] feel pass 80 ready:` print listing the eight tier ids in exact case.

### PickaxeJuiceClient.luau

5. **Wrong-tier or mixed-case Tool Tier fell through to the saved pick.** Added `tierKeyOf(tool)` (exact match against `Juice.ORDER`, no lowercase, no default) and `tierKeyInHand()` (the exact tier key of the pickaxe in hand, or nil for a bare hand). `pickNow` keeps the `child:GetAttribute("Tier")` read and only maps an exact key (`tierKeyOf(child)`) to its ladder index.
6. **`profileNow` had no exact tier row guard.** It now looks up `Juice.PROFILES[key]` when the tool has a valid exact tier key, accepts it only when it is a table with a `Color3` glow, and falls back to `Juice.profile(pickNow()) or Juice.PROFILES.wood`. Every tier's own row runs its own glow.
7. **A bare hand or unknown tier could start a swing arc.** `swingSlash` now returns before `state.swingSlashDone` when `tierKeyInHand() == nil`, so a bare hand makes no swing-start arc and stays silent. One arc per click and the three-swing pattern 1..3 stay unchanged for every tier.
8. **Tier name reporting.** `bindTool` sets `state.tierKey = tierKeyOf(tool)` and prints `[Juice] %s tier: %s` with the exact key or `unknown`; `releaseTool` clears `state.tierKey` before `state.tool` clears. No `SetAttribute` was added on the client, so the client stays read-only on gameplay attributes.
9. New `[Juice] feel pass 80 ready:` print listing the eight tier ids in exact case and the bare hand rule.

Tier look stays as before and is now proven per tier: arc, hit bar, impact flash and break boost (break frame hold 1.15, ore bar hold 1.12, break slash blocks) run for every tier; glow values for all eight tiers stay valid and bright; dark tier hints stay on obsidian and uranium only.

## What stays out (open owner calls)

Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement.
`PickaxeJuice.luau` stays untouched (sha256 `3a55f902fdc2262a`, 39766 B). Pass 79 and earlier values stay.

## Tests (20 new rounds, fail first)

- `scripts/test/test_pickaxe_feel_pass80_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.025s FAILED (failures=16, errors=2)`. After fix: `Ran 20 tests in 0.019s OK`.
- Focused pickaxe: `Ran 1921 tests in 1.181s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.266s OK`.
- Count mirror 8989; proof ledger, queue and heading checks clean.

## Proof (`captures/pickaxe-feel-pass80/`)

24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus eight-tiers, tier-look, tier-names, bare-hand), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Play check for pass 80 (owed on TahaLaptop)

1. For each of the eight tiers: slash arc, hit bar, impact flash and break boost all show; no tier is blank or misses its hit look.
2. Obsidian and uranium keep their dark tier hint; the other six tiers do not.
3. `HG_PickCarryTier` and Output `[Juice] <name> tier: <key>` show the tool's exact lowercase tier id and clear when put away.
4. Click with a bare hand: no swing arc, no slash, no hit look, no Output about hits.
5. Click repeatedly: one hit per click and the three-swing pattern (down, left, right) for low and high tiers.
6. Carry and Output show `[Carry] feel pass 80 ready:` and `[Juice] feel pass 80 ready:` listing the eight tier ids in lowercase.
7. R6 only, C0 only, no red errors.

## Merge note

Merged origin/main `ead809ae6` keeping both sides (union markdown, their README and progress feed). Final merged tree count: 9009.
