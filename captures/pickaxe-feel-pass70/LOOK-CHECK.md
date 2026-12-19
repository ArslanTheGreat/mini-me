# Pickaxe feel pass 70 look check

Source-based look review against the pass 70 code, `docs/PICKAXE-SHAPE.md`, the pass 69 watch items and the breaking blow spark shower. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Breaking joins follow the break arc.** `slashBreakFollow = 0.015` adds a little to `leadFollow` when breaking and `leadFollow > 0`; `slashBreakTailFollow = 0.01` adds a little to `tailFollow` when breaking and `tailFollow > 0`. The pass 69 caps 0.04 and 0.03 still cap the result, so the longer lead tip and drawn tail stay joined.
- **Stage 3 arc cannot read too short.** `slashSpanFloor = 0.94` keeps `span` at least `rad(slashSpanDeg) * 0.94` after all span modifiers, so a fast stage 3 swing never clips to a short arc.
- **Breaking arc body cannot bloat or drag.** `slashBreakThickMax = 0.14` caps the 0.10 thick boost, `slashBreakCenterMax = 0.10` caps the 0.08 centre fill, and `slashBreakStaggerMax = 0.005` caps the 0.004 extra trail. Defaults stay as pass 69 and sit under each cap. Warm lift and rim glow caps from pass 69 are unchanged.
- **Breaking blow spark shower.** Only when `state.impactBreaking == true`: `breakSparkUp = 0.12` lifts sparks higher (clamped 1.7); `breakSparkReach = 0.30` spreads reach 1.30x (clamped 6); `breakSparkSize = 0.12` makes sparks 1.12x bigger; `breakSparkHot = 0.10` warms colour 10% toward hot; `breakSparkWhite = 0.08` adds a small warm white core; `breakSparkLife = 0.12` makes sparks live 1.12x longer (0.38 s to 0.426 s). Same pooled sparks, no new part; normal hits identical to pass 69.
- **Pass 69 watch items are answered in code:** capped joins stay smooth and stage 3 arc not too short (span floor); breaking arc body not bloated or smeared (thick and centre caps); longer tip and thinner tail stay joined (break follow); extra trail not slow (stagger cap); break warm lift and rim glow stay clean (unchanged caps). Confirm in Play.

## Still weird or worth a look (not changed in pass 70)

1. **All eight tiers still share one CC0 silhouette.** Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`** and remove cloned `SurfaceAppearance`. Effect scripts only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content.
4. **New watch items.** Check in Play: the breaking spark shower reads stronger than a normal hit but not messy or orange; sparks still fade before the next fast swing; the span floor does not make low-stage arcs look too wide; the extra trail cap keeps the final arc snappy; break thick/centre caps keep the arc clean at stage 3.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
