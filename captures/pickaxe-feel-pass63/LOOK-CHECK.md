# Pickaxe feel pass 63 look check

Source-based look review against the pass 63 code, `docs/PICKAXE-SHAPE.md` and the tier look table. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Tier hints read on dark flat Slate tiers.** Pass 62's 8%/10% tier mixes were small on dark obsidian/uranium Slate. Pass 63 adds a second mix: weak spot +6% (`weakSpotTierBoost = 0.06`, about 14% total) then a 4% warm white edge (`weakSpotEdgeWhite = 0.04`) so the spot keeps a near-white read; break shade +4% (`breakShadeTierBoost = 0.04`, about 14% total); break dust gets 5% tier glow (`breakDustTierTint = 0.05`).
- **`impactOreHit` covers the whole flash.** `state.impactOreHit = oreHit` now sits right after `local oreHit = _tier == "ore"`, before the impact star and dust. It is cleared only at the end of `onImpact` after `floatNumber`, and still in `clearLook`. Every cue helper in the sequence, including the impact frame, impact dust, break shade, slash, sound and shake, sees the correct ore state.
- **Ore cues read warm from the first puff to the break.** Impact dust warms 8% toward gold (`oreImpactDustWarm = 0.08`), impact frame warms 6% (`oreImpactFrameWarm = 0.06`), break shade warms 10% (`oreBreakShadeWarm = 0.10`). Seam hits stay neutral.
- **Plain impact dust reads on dark rock.** `impactDustWhite = 0.05` lifts plain puffs toward warm white, matching the pass 62 break dust lift. The two dust pools stay separate.
- **Slash tail reads on dark rock.** `slashTailWhite = 0.04` lifts the trailing tail after tail heat. Rim, lead, core and tail lifts stay small; the arc is still one per swing for 1.0 s with no Trail, Aura or Attachment.
- **Break cues hold one beat.** Break shade holds 15% of its 0.20 s (about 0.03 s) before its height-then-width collapse via TweenInfo delay time; break dust holds 8% of its 0.42 s (about 0.034 s) before drifting. Cleanup and reset delays include the hold.

## Still weird or worth a look (not changed in pass 63)

1. **All eight tiers share one CC0 silhouette.** `steel`, `titanium`, `obsidian` and `void` are still Option A copies of `starter`. Per-tier blades need Option C re-exports. Model content, not effect scripts.
2. **Obsidian and uranium still use `flat = true`.** That removes the cloned `SurfaceAppearance` and leaves flat `Slate` + trim. Pass 63 tunes the effects to read on that surface but does not change it.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content, untouched.
4. **New watch items.** The stronger tier mixes (about 14% on weak spot and break shade) may look too purple on obsidian or too grey on uranium; check in Play. The ore flag now spans the whole `onImpact` call and is cleared at the end and in `clearLook`; confirm a seam hit straight after an ore hit does not look warm. Break holds add about 0.03 s to shade and 0.034 s to dust; confirm this does not smear into a fast next swing.
5. **Weak spot, break cues and ore flavours are visual only.** No damage, seam health, drops or protected `Pickaxe.luau` behaviour changed.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
