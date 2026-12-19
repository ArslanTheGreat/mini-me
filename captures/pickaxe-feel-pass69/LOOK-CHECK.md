# Pickaxe feel pass 69 look check

Source-based look review against the pass 69 code, `docs/PICKAXE-SHAPE.md`, the pass 68 watch items and the breaking blow arc. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Follow joins cannot crowd or shorten the arc.** `slashFollowMax = 0.04` caps the lead follow (default 0.03) and `slashTailFollowMax = 0.03` caps the tail follow (default 0.02). Default values stay as pass 68, but a high config can no longer step the join out of line or pull the back arc short.
- **Chip stays a small flake.** `firstSeamChipGrowCap = 1.7` caps `chipGrow` (default 1.55, old clamp 2.2) before the chip tween. The 0.55 s cap with 0.05 pad, pitch 12, tilt 20, twist 45, warm edge 4%, dark hint cap 0.06 and hit-two Ball restore are unchanged.
- **Breaking row boosts stay subtle.** `slashBreakWhiteMax = 0.035` caps the breaking warm white lift (default 0.03), `slashBreakRimMax = 0.18` caps the breaking rim glow (default 0.17), and `slashBreakSpanMax = 0.10` caps the breaking span boost (default 0.08). Normal hits and other thresholds are unchanged.
- **Breaking blow arc reads fuller, not just wider.** Only when `state.impactBreaking == true`: `slashBreakThick = 0.10` thickens the whole arc; `slashBreakCenterWidth = 0.08` fills the middle more (second centre Size line, base line kept); `slashBreakLeadFlare = 0.08` stretches only the lead tip; `slashBreakTailThin = 0.06` sharpens the tail; `slashBreakCrest = 0.04` lifts the crest by `bendBand`; `slashBreakStagger = 0.004` trails the segments 0.004 s longer. All are clamped; normal hits stay identical to pass 68.
- **Pass 68 watch items are answered in code:** pitched chip stays small and clears before hit two; joins cannot clump or shorten the arc; caps keep stage 2/3 and dark hint subtle; breaking blow reads wider, fuller and brighter without a flash. Confirm in Play.

## Still weird or worth a look (not changed in pass 69)

1. **All eight tiers still share one CC0 silhouette.** Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`** and remove cloned `SurfaceAppearance`. Effect scripts only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content.
4. **New watch items.** Check in Play: the capped joins still look smooth and the arc is not too short on stage 3; the breaking arc body does not look bloated or smeared at stage 3; the longer lead tip and thinner tail do not detach from the arc; the extra 0.004 s stagger does not feel slow or laggy; the break warm lift and rim glow stay clean and not flashy.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
