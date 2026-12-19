# Pickaxe feel pass 62 look check

Source-based look review against the pass 62 code, `docs/PICKAXE-SHAPE.md` and the tier look table. No Studio Play frame was taken here.

## What now looks right in the source mockup

- **Impact dust and break dust are separate.** `HG_HitDust` stays in `made.dust` and `HG_BreakDust` sits in `made.breakDust`, so a breaking blow plays plain impact puffs and break puffs together. The old flag (pass 61 item 5: break dust replaced plain impact puffs) is fixed.
- **Weak spot reads on dark / flat Slate tiers.** White core (`weakSpotWhite = 0.22`) after the 12% hit-colour tint, 8% held tier glow (`weakSpotTierTint = 0.08`), and a short hold (`weakSpotHold = 0.18` of the 0.55 s life) keep the spot bright on dark obsidian/uranium Slate. Visual only, still a `Neon` Ball part that hides on the breaking blow.
- **Break cues read on dark rock and tier tints.** Break dust picks up 18% hit colour (`breakDustTint`), 12% gold on ore (`oreBreakDustWarm`), and 6% warm white (`breakDustWhite`). The break shade lifts 12% toward warm grey (`breakShadeEdge`) and 10% toward the held tier glow (`breakShadeTier`) while keeping the 0.20 s height-then-width collapse and 0.06 sink.
- **Slash stays one arc, one second.** Rim white 4% (`slashRimWhite`) and lead white 5% (`slashLeadWhite`) lift the outer rim and leading tip against dark rock. Still `slashSeconds = 1.0`, one slash per swing, no Trail, Aura or Attachment.

## Still weird or worth a look (not changed in pass 62)

1. **All eight tiers share one CC0 silhouette.** `steel`, `titanium`, `obsidian` and `void` are still Option A copies of `starter`. Per-tier blades need Option C re-exports. This is model content, not fixable in the effect scripts.
2. **Obsidian and uranium still use `flat = true`.** That removes the cloned `SurfaceAppearance` and leaves flat `Slate` + trim. Pass 62 helps the cues read on flat Slate, but the tier texture difference from wood/crystal remains.
3. **The CC0 mesh is still thin from the edge** (0.285 studs after fit). Model content, untouched.
4. **Pass 62 tints depend on runtime data.** `weakSpot` and `breakShade` read `profileNow().glow`; on a dark tier glow the 8%/10% hint can be very subtle. `state.impactOreHit` is a short-lived flag set in `onImpact` around the break block only and cleared right after. Confirm in Play that ore break dust warms and seam break stays neutral.
5. **Break dust and weak spot are visual only.** No damage, seam health, drops or protected `Pickaxe.luau` behaviour changed.

## Not checked here

- Live BETA Studio Edit contents and real Play frames. The VM has no Studio bridge. This VM also has no Luau analyzer binary. Checks are Python source pins plus `cmp` of BETA and map copies.
- The BETA map mine, seams, mine lighting, mine mouth and seam colours were not edited, tested, inspected or walked.
