# Pickaxe feel pass 67 proof frames

Source-based SVG mockups drawn from the pass 67 code values. Not live Studio Play screenshots.

- `r01-chip-block-shape`: Pass 67 round 01: weakSpot chip branch sets part.Shape = Enum.PartType.Block; after the branch, part.Shape = Enum.PartType.Ball restores the ball for the hit-two weak spot.
- `r02-chip-wide`: PickaxeJuice CONFIG firstSeamChipWide 1.25; weakSpot sets chipFlake.X = chipDims.X * 1.25 (0.19 * 1.25 = 0.2375).
- `r03-chip-flat`: PickaxeJuice CONFIG firstSeamChipFlat 0.55; weakSpot sets chipFlake.Z = chipDims.Z * 0.55 (0.19 * 0.55 = 0.1045).
- `r04-chip-tilt`: PickaxeJuice CONFIG firstSeamChipTilt 20; weakSpot rotates chip CFrame by CFrame.Angles(0, 0, rad(20)) after lift placement.
- `r05-chip-warm-edge`: PickaxeJuice CONFIG firstSeamChipEdge 0.04; weakSpot chip mixes 4% toward 255,244,226 after the 30% white core and before the dark tier hint.
- `r06-chip-spin`: PickaxeJuice CONFIG firstSeamChipSpin 45; weakSpot chip tween adds CFrame = part.CFrame * CFrame.Angles(0, 0, rad(45)) so the flake twists while fading.
- `r07-crescent-turn`: PickaxeJuice CONFIG slashCrescentTurn 8; slash turns each segment around local Y by rad(8 * cos(pi * t)) after bow and belly.
- `r08-bow-soft`: PickaxeJuice CONFIG slashBowSoft 0.03; slash mixes arc colour 3% back toward safeColour by bendBand * 0.03 after bowHeat.
- `r09-lead-reach`: PickaxeJuice CONFIG slashLeadReach 0.06; slash adds radial * (lead * 0.06) so the leading segment extends outward.
- `r10-tail-draw`: PickaxeJuice CONFIG slashTailDraw 0.04; slash subtracts radial * ((1 - t) * 0.04) so the tail pulls slightly inward.
- `r11-bow-glint`: PickaxeJuice CONFIG slashBowGlint 0.02; slash lowers transparency at the centre by bendBand * 0.02 after crestGlint.
- `r12-bow-stage`: PickaxeJuice CONFIG slashBowStage 0.15; slash scales bowWhite by 1 + 0.15 on stage 2 and 3 before clamping back to 0.2; pass 67 ready print added.
