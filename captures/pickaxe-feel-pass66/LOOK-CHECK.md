# Pickaxe feel pass 66 look check

Source-based look review against the pass 66 code, `docs/PICKAXE-SHAPE.md` and the pass 64-65 watch items. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **First hit on a seam reads stronger.** Before pass 66, the `weakSpot` branch `if count < needHits then` hid the pooled part on hit one, so hit one had no seam cue beyond the normal hit set. Pass 66 shows a small warm chip on that first seam hit: size 0.19 (`firstSeamChipSize`), fade 0.18 s (`firstSeamChipSeconds`), 12% hit colour (`firstSeamChipTint`), 30% white core (`firstSeamChipWhite`), 5% dark tier hint on obsidian/uranium (`firstSeamChipDarkHint`), 1.55x pop (`firstSeamChipGrow`), lift 0.06 (`firstSeamChipLift`), near-opaque start 0.06 (`firstSeamChipAlpha`), cleanup pad 0.05 (`firstSeamChipPad`) and life cap 0.55 s (`firstSeamChipMaxLife`). Default total is 0.23 s, worst case 0.55 s, leaving 0.153 s before the fastest 0.703 s swing gap. The weak spot itself still starts on hit two (`weakSpotHits = 2`), so the two cues read as a build: small chip then bigger tiered weak spot.
- **Swing arc reads as a curved crescent.** Pass 66 bows the middle of the slash toward the camera by 0.05 studs (`slashCrescentBow`), deepens the middle Z depth by 6% (`slashCrescentBelly`), and lets the bowed centre catch 3% warm white (`slashBowWhite`) and 4% hot hit colour (`slashBowHeat`). The end segments stay on the original CFrame; no new part, Trail, Aura or Attachment.
- **Pass 64-65 watch items still hold.** Dark tier hints stay subtle because the chip adds only 5% glow on obsidian/uranium. The short hold beats stay at 0.02 s shade and 0.03 s dust. The weak spot still clears 0.063 s before the fastest uranium swing. The chip clears before hit two even when a long chip seconds value is set.

## Still weird or worth a look (not changed in pass 66)

1. **All eight tiers still share one CC0 silhouette.** `steel`, `titanium`, `obsidian` and `void` are still Option A copies of `starter`. Per-tier blades need Option C re-exports. Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`.** That removes the cloned `SurfaceAppearance` and leaves flat `Slate` + trim. Pass 66 tunes effect scripts only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content, untouched.
4. **New watch items.** Check in Play that the first-hit chip reads as a stronger hit one and does not look like a second weak spot or a stray dot; check the chip clears before a fast second hit; check the bowed crescent reads curved and not warped from the side; check the warm centre light stays subtle on all stages and tiers; check the chip dark hint stays a hint on obsidian and uranium.
5. **Weak spot, chip, break cues and ore flavours are visual only.** No damage, seam health, drops or protected `Pickaxe.luau` behaviour changed.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
