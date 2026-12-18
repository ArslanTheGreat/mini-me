# Pickaxe feel pass 65 look check

Source-based look review against the pass 65 code, `docs/PICKAXE-SHAPE.md`, the tier look table and the pass 64 watch items. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Dark tier hints read on obsidian and uranium.** Pass 64 calmed the ~14% tier mixes and could leave obsidian or uranium cues close to plain white or grey. Pass 65 adds a dark-tier gate `isDarkTier()` that is true only for profile keys `obsidian` and `uranium`, and adds back a small tier glow mix after the calm: weak spot 6% (`weakSpotDarkHint`), break shade 5% (`breakShadeDarkHint`), break dust 3% (`breakDustDarkHint`). The other six tiers keep the pass 64 look.
- **Short holds read as beats and still clear fast swings.** Pass 64 capped break shade hold to 0.004 s and break dust hold to 0.021 s. Pass 65 adds short beat floors after the caps: break shade at least 0.02 s (`breakShadeBeat`, total with 0.05 pad 0.27 s) and break dust at least 0.03 s (`breakDustBeat`, total 0.50 s). Both stay well under the fastest 0.703 s swing gap.
- **Weak spot clears before a fast uranium swing lands.** `weakSpotGapMargin = 0.03` trims the capped life by 0.03 s, giving hold 0.04 s, total 0.64 s with pad and 0.063 s clearance before the fastest 0.703 s gap. `weakSpotBeatMin = 0.03` keeps a minimum hold inside that same cap room so the spot never loses its beat.
- **Hit cues carry a small tier hint together.** Star 4% (`impactStarTierTint`), ring 4% (`impactRingTierTint`), crack 3% (`impactCrackTierTint`, after ore warm) and plain impact dust 3% (`impactDustTierTint`, after dust calm) pick up a small held-tier glow mix. Ore gold and seam neutral cues still apply first.

## Still weird or worth a look (not changed in pass 65)

1. **All eight tiers still share one CC0 silhouette.** `steel`, `titanium`, `obsidian` and `void` are still Option A copies of `starter`. Per-tier blades need Option C re-exports. Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`.** That removes the cloned `SurfaceAppearance` and leaves flat `Slate` + trim. Pass 65 tunes effect tints only.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content, untouched.
4. **New watch items.** Check in Play that the dark-tier hint restore on weak spot, break shade and break dust reads as a hint and not as a return of the pass 64 purple/grey cast; check the 0.02 s shade beat, 0.03 s dust beat and 0.04 s weak spot hold read as beats and do not feel frozen; check a fast uranium swing always clears the prior weak spot; check star, ring, crack and impact dust tier tints stay subtle and ore gold stays dominant.
5. **Weak spot, break cues and ore flavours are visual only.** No damage, seam health, drops or protected `Pickaxe.luau` behaviour changed.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
