# Pickaxe feel pass 71 look check

Source-based look review against the pass 71 code, `docs/PICKAXE-SHAPE.md`, the pass 70 watch items and the stage 2/3 swing-start slash shift. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Spark shower stays tidy and not orange.** `breakSparkReachMax = 0.35` caps the 0.30 reach boost, `breakSparkWhiteMax = 0.12` caps the 0.08 white core, `breakSparkHotMax = 0.12` caps the 0.10 hot lift, and `breakSparkLifeMax = 0.45` caps total spark life (0.426 s default) so sparks fade before the fastest next swing.
- **Arc caps keep the final hit snappy and clean.** `slashBreakStaggerCeil = 0.016` caps total stagger (0.012 + 0.004), `slashBreakCenterStage = 0.09` holds the stage 3 break centre fill under 0.09, and `slashBreakThickStage = 0.12` holds the stage 3 break thick boost under 0.12. `slashSpanFloorStage = 2` applies the 0.94 span floor only from stage 2, so stage 1 keeps its own width.
- **Visible win, stage 2/3 swing-start slash shift.** In `pickaxeHeadPoint`: `swingSlashSideStage = 0.04` starts stage 2/3 slashes further to the swing side; `swingSlashSideCap = 0.38` caps the total side offset (default becomes 0.32, stage 1 stays 0.28). `swingSlashLiftStage = 0.03` lifts stage 2/3 starts to 0.13, and `swingSlashForwardStage = 0.04` starts them 0.22 forward. Stage 1 and normal hits are identical to pass 70. No new part, tween, Trail, Aura or Attachment.
- **Pass 70 watch items are answered in code:** spark shower stays tidy, not orange, and clears before a fast swing; span floor does not widen stage 1; stagger ceil keeps the final arc snappy; stage 3 thick/centre caps keep the arc clean. Confirm in Play.

## Still weird or worth a look (not changed in pass 71)

1. **All eight tiers still share one CC0 silhouette.** Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`** and remove cloned `SurfaceAppearance`. Effect scripts only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content.
4. **New watch items.** Check in Play: stage 2/3 swing-start slashes sit clearly to the swing side, a little higher and forward without looking detached from the body; the 0.38 side cap keeps them in the swing lane; stage 3 break arc stays clean; spark caps keep the break shower warm and tidy, and sparks fade before the next fast swing.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
