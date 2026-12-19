# Pickaxe feel pass 68 look check

Source-based look review against the pass 68 code, `docs/PICKAXE-SHAPE.md`, the pass 67 watch items and the breaking blow arc. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Chip twist reads struck, not square.** Pass 68 adds `firstSeamChipPitch = 12`: after the 20 degree tilt, the chip pitches 12 degrees off plane (`CFrame.Angles(rad(chipPitch), 0, 0)`), so its thin face and thickness show while the 45 degree twist runs. The block shape, 1.25 wide / 0.55 flat size, warm 4% edge and hit-two Ball restore are unchanged.
- **Crescent arc stays joined.** Pass 68 adds `slashLeadFollow = 0.03` so the segment after the lead follows the 0.06 outward reach, and `slashTailFollow = 0.02` so the segment before the tail follows the 0.04 inward draw. The arc curve now stays smooth from side and front without a notch at either end.
- **Warm centre and dark hint stay subtle.** `slashBowGlintCap = 0.03` caps the 0.02 centre glint, and `slashBowWhiteMax = 0.045` caps stage 2/3 bow white (0.03 * 1.15 = 0.0345 default). `firstSeamChipDarkCap = 0.06` caps the 5% obsidian/uranium tier hint on the chip only.
- **Breaking blow swing reads stronger than a normal hit.** Only when `state.impactBreaking == true`, the slash arc gets `slashBreakSpan = 0.08` wider span, `slashBreakBow = 0.03` deeper bow, `slashBreakLead = 0.03` further lead reach, `slashBreakTail = 0.02` deeper tail draw, `slashBreakWhite = 0.03` warm white lift at the bowed centre and `slashBreakRim = 0.03` rim glint. Each is clamped and runs before the existing colour and transparency lines. Normal hits are identical to pass 67.
- **Pass 67 watch items are answered in code:** chip reads as a pitched flake and hit-two weak spot is still Ball; twist is off-plane; crescent joins are smooth; glint and stage boost are capped; dark hint is capped. Confirm in Play.

## Still weird or worth a look (not changed in pass 68)

1. **All eight tiers still share one CC0 silhouette.** Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`** and remove cloned `SurfaceAppearance`. Effect scripts only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content.
4. **New watch items.** Check in Play: the pitched chip still reads as a small flake and disappears before hit two; the crescent lead/tail follow does not make the arc look short or clumped; the 0.03 glint cap and 0.045 bow white cap keep stage 2/3 gentle; the 0.06 dark chip hint stays a hint on obsidian/uranium; the breaking blow arc reads a little wider, fuller and brighter than a normal hit without a flash.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
