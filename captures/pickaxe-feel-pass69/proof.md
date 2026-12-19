# Pickaxe feel pass 69 proof

TEST ONLY. Source-based SVG mockups and notes, not live Studio Play screenshots.

## Changes

1. `slashFollowMax = 0.04`: caps the lead follow so the forward join cannot crowd the arc.
2. `slashTailFollowMax = 0.03`: caps the tail follow so the back join cannot shorten the arc.
3. `firstSeamChipGrowCap = 1.7`: caps chip grow so the flake stays small and clears before hit two.
4. `slashBreakWhiteMax = 0.035`: caps the breaking warm white lift so it never reads as a flash.
5. `slashBreakRimMax = 0.18`: caps the breaking rim glow so the edge stays clean.
6. `slashBreakSpanMax = 0.10`: caps the breaking span boost so the arc never over-widens into a clump.
7. `slashBreakThick = 0.10`: breaking blow thickens the whole arc 10%.
8. `slashBreakCenterWidth = 0.08`: breaking blow fills the middle of the arc wider.
9. `slashBreakLeadFlare = 0.08`: breaking blow stretches the lead tip longer.
10. `slashBreakTailThin = 0.06`: breaking blow tapers the tail thinner.
11. `slashBreakCrest = 0.04`: breaking blow lifts the crest by bendBand.
12. `slashBreakStagger = 0.004`: breaking blow trails segments 0.004 s longer; pass 69 ready print added.

New print: `[Juice] feel pass 69 ready: follow joins and breaking boosts are capped, breaking blow arc body is thicker, fuller, longer at the tip, thinner at the tail and lifted at the crest`.

## Frames

Each folder `frames/<slug>/` holds `frame.svg` and `note.md` (what to look for and whether it looks right or is off):

- r01-lead-follow-cap
- r02-tail-follow-cap
- r03-chip-grow-cap
- r04-break-white-cap
- r05-break-rim-cap
- r06-break-span-cap
- r07-break-thick
- r08-break-center-width
- r09-break-lead-flare
- r10-break-tail-thin
- r11-break-crest
- r12-break-stagger

Look check: `look-check.svg` + `LOOK-CHECK.md`. Logs: `base.log`, `fail-first.log`, `focused-pass69.log`, `focused-pickaxe.log`, `movement.log`.

## Results

- Base: `test_pickaxe_feel_pass69_base.py` 3 tests OK first; focused movement 65 OK.
- Fail-first: 12 round tests, 12 failures before patch.
- After fix: 12 round tests OK; base + 12 = 15 OK; focused pickaxe suite 1731 OK (skipped 211).
- BETA and map copies byte-identical (`cmp`); `PickaxeJuice.luau` 37990 B, `PickaxeJuiceClient.luau` 158953 B, `PickaxeCarry.luau` unchanged 131702 B.
