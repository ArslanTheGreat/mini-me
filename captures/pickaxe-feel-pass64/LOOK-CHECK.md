# Pickaxe feel pass 64 look check

Source-based look review against the pass 64 code, `docs/PICKAXE-SHAPE.md` and the tier look table. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Tier mixes calmed on obsidian/uranium.** Pass 63's ~14% tier mixes could lean too purple on obsidian or too grey on uranium. Pass 64 adds calm mixes after them: weak spot 6% toward warm off-white `255,244,226` (`weakSpotTierCalm`), break shade 8% toward dark neutral `54,46,38` (`breakShadeTierCalm`) before the ore gold warm, and break dust 4% back toward base dust `150,138,122` (`breakDustTierCalm`). A small tier hint stays.
- **Seam hit after ore stays neutral.** `clearOreCue()` sets `state.impactOreHit = false` at the top of `onImpact`, before CONFIG/argument validation and duplicate checks, and the end-of-hit clear after `floatNumber` still runs. `bindTool` and `releaseTool` clear the flag too, so a tool swap cannot carry a stale ore cue. `clearLook` still clears on death/respawn. Seam-only break dust returns 4% toward base dust (`seamBreakDustCalm`).
- **Ore cues stay warm but dusty.** Ore break dust returns 3% toward warm dust `188,166,130` (`oreBreakDustCalm`); plain impact dust returns 3% toward base dust (`impactDustCalm`).
- **Holds and weak spot life fit fast swings.** Break shade hold share is capped to 2% (`breakShadeHoldMax`, about 0.004 s, total with pad about 0.254 s); break dust hold share capped to 5% (`breakDustHoldMax`, about 0.021 s, total with pad about 0.491 s); weak spot hold share capped to 15% (`weakSpotHoldMax`, about 0.083 s) and its total life capped to 0.62 s (`weakSpotMaxLife`, total with 0.05 pad 0.67 s). All clear inside the fastest 0.703 s swing gap.

## Still weird or worth a look (not changed in pass 64)

1. **All eight tiers share one CC0 silhouette.** `steel`, `titanium`, `obsidian` and `void` are still Option A copies of `starter`. Per-tier blades need Option C re-exports. Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`.** That removes the cloned `SurfaceAppearance` and leaves flat `Slate` + trim. Pass 64 only calms the effect tints that sit on that surface.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content, untouched.
4. **New watch items.** Check in Play that the calmed tier mixes still show a hint on obsidian and uranium and do not become plain white/grey; check a seam hit straight after an ore hit and after a tool swap stays neutral; check the shorter holds (shade about 0.004 s, dust about 0.021 s, weak spot hold cap) still read as beats and do not freeze; check the capped weak spot life (0.67 s with pad) clears before a fast uranium swing lands.
5. **Weak spot, break cues and ore flavours are visual only.** No damage, seam health, drops or protected `Pickaxe.luau` behaviour changed.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
