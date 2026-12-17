# Round 15 report - BETA place 102583151469622

Saved through `save_place` as version **822** (ACK: location TeamCreate, status Saved, version 822, message "Saved to Roblox.", notes "Round 15 map audit" saved). One earlier save call timed out on the client; the next call returned `NotNeeded: The place has no unsaved changes.` Team Create may add intermediate versions. Published stays version **681**. Nothing published. Hollow Lanterns and Lost Meridian were not edited or saved. `SAVE-LOCK.md` was not edited; the lock belongs to Lost Meridian round 11 only.

## Scope note
The clean lighting shots in `shots/` are from Studio Play of the final Edit content that was then saved as v822. They were taken at in-game 08:59, DayCycle brightness 1.07 (surface interpolation between 06:00 and 09:00). The round 14 reference readings (Archive 221.0, CuttingHouse 213.5, Exchange 149.5, CaptainHall 171.2, GuildHall 184.6, Inn 149.9, Restaurant 140.2, Trail gap 127.7, Shaft lower 186.3) were read at noon. A later Play check on the same content at noon showed server `bright=1.12 clock=12.00`, `area=nil` at the Bank, and all Bank/Tavern/deep lights enabled. The saved v822 was not reloaded for new shots. The 11 shots are kept in the local worktree at `captures/map-audit-r6-close/round-15/shots/`; `captures/` is gitignored, so the repo commit holds the text proof only (report and logs).

## Lighting fixed
- **pBuf light pass applied** (place and repo): `DayCycle` KEYS noon `b=1.12`, `amb=64,60,58`, `out=118,108,98`, `top=214,184,152`, `bot=94,92,96`, `exp=0.00`, `atmo=132,122,110`, `decay=86,78,72`, `den=0.35`, `haze=3.0`, `fog=104,96,88` (other hours scaled to match); `RusticLook.AIR` colour `150,142,130`, decay `96,84,78`, density `0.26`, haze `2.6`; `GemGradePost` bloom `0.16/1.75`; `OreBreak` CREAM already `150,142,132`. Gems, cards and girls stay bright (no changes to their lights or colors).
- **CaveLight Mine/Bank bounds bug** (`shared/CaveLight.luau`): `boundsOf` now computes the true world AABB from part corners with `PointToWorldSpace` instead of `Model:GetBoundingBox()`. Before, the rotated `WorldPivot` of `CavernShaft` inflated the Mine box to `maxY=68.1`, which covered the Bank (y 17.5); the client `UndergroundLight` then applied the `LightZone_Mine` cave preset inside the Bank and on the trail. `mine.maxY` is now clamped to 0. Play: Mine `maxY=0`, Bank `area=nil`, trail surface preset.
- **Bank:** `Interior lantern.InteriorGlow` at `(4358,22,934)` B1.05, R40, `255,228,196`; `Bank_WallFront` concrete parts `214,201,176` -> `190,178,158`. Clean shots: `bank_b` 165.9 mean (13.7% bright), `bank_d` 181.1 mean (7.7% bright), `bank_a` back-wall view 84.0 mean.
- **Tavern:** `Interior lantern.InteriorGlow` at `(3392,22,837)` B1.20, R40, `255,210,150`; no `HG_TavernFill` remains. Clean shots: `tavern_d` 141.0 mean, `tavern_e` 150.0 mean, `tavern_b` porch/hatch view 85.9 mean.
- **trail_mid:** after the CaveLight fix the trail reads 122.1 mean (`trail_c`; `trail_a` 78.2 was taken right after the Bank/porch view); no DayCycle change was needed for the trail.
- **Deep cavern:** added `HG_DeepCavernFill` under `HG_DeepCavern.Lights` at `(6680,15,3250)`, Size `(2,2,2)`, Anchored, CanCollide=false, Transparency=1, PointLight `Fill` B1.5, R120, `150,175,205`, Shadows=false. Clean shots: `deep_f` 84.0, `deep_c` 99.3, `deep_a` 104.9 mean, all 0% dark pixels. Before the fill the same views read 33.6-37.8 mean with 50-65% dark pixels.
- **CastShadow / frame time / avatar shadow:** avatar 8 body parts, 7 `CastShadow` on, 1 off; `GlobalShadows=true`; 32 fps, average frame 31.2 ms, worst 81.4 ms in Play (Bank area).

## pBuf items done
- **Duplicate shard readouts:** `WalletHud` no longer draws a ScreenGui (no top-right rows, no big `N SHARDS` pill); `DeepWellClient` does not parent its dust chip; `HG_Hud.Bar` is the single balance readout (`Shards`, `Glimmer`, `Lumen`). Play: `WalletHud=nil`, `dustChip=none`.
- **320 px phones:** `scripts/measure_hud.luau` at 320x568 gives 0 overlaps (GuidePanel `12,214 218x114`; GUIDE button `12,336 150x32`; cards x=236 `72x130`); 390x844 and 768x1024 also 0 overlaps. The real 320 px Play check stays open.
- **FieldBag.luau:171:** shop price row now fits on one line (`250 Shards + 20 Glimmer`, `fits=true singleLine=true inside=true`, 320 px Play log in `play-ui-and-vault.log`).
- **HudButtons.luau:694:** text now reads `Pickaxe tier: %d of 8` (Play `hasOf8=true`).
- **Config.picks:** Wood, Stone, Copper, Iron, Gold, Crystal, Obsidian, Uranium Pickaxe; matches `PickaxeLadder.rows` names (Play check).
- **Stale `BETA_Toast` after a shop buy:** Outfitters updates the toast after the buy (Play: `Took Tier 1 core (I)...` -> `Bought Stone Pickaxe`, `toastChanged=true`).
- **Mica Vale reveal card:** `VillageReveal`/`GirlCardsClient`/`GirlCompanions` now hold the core card while the reveal cinema is open (`HG_RevealCardOpen`) and show the pending card after dismiss; the reveal card no longer overlaps the Tier 1 core card (Play log: tier 1 core -> Mica cinema -> tier 2 deferred -> after dismiss `Tier 2 core`).
- **Vault landing snag:** `VaultFix` adds `HG_VaultPocketPlug` at `(4376.9,-112,1140)` (Play `(4376.9,-113,1140)`), Size `(2.4,12,80)`, `CanCollide=true`, `CanQuery=false`, closing the dead-end strip between the east pack stones and `Tier_vault.Wall` where players snagged at `(4376.2,-114.95,1135.4)`. Play walk logs: old spot clear, 15.5 studs in 6.2 s to the arena (`play-vault-walk.log`), second walk 9.9 studs in 5.1 s.
- **PARTY button:** left as is (disabled, label SOON).

## Open items
1. pBuf must sign up for Roblox Creator Dashboard (not done here).
2. Pyro 71 must rename Place1 and Place2 to Hollow Lanterns and Lost Meridian in Creator Dashboard (not done here).
3. Real 320 px Play check stays open for round 16.
4. Bank back-wall view (84.0) and Tavern porch view (85.9) are still darker than the main views; main views pass near the references.
5. `SAVE-LOCK.md` on `origin/main` is held by PARTNER (Buffy) since 2026-12-17 17:37 UTC for Lost Meridian round 11 only; this round did not edit it.

## Files
- `shots/` (local only, not in the repo commit): `tavern_b.jpg`, `tavern_d.jpg`, `tavern_e.jpg`, `bank_a.jpg`, `bank_b.jpg`, `bank_d.jpg`, `trail_a.jpg`, `trail_c.jpg`, `deep_a.jpg`, `deep_c.jpg`, `deep_f.jpg`.
- `lighting-shots.log`, `edit-apply.log`, `cavelight-fix.log`, `play-ui-and-vault.log`, `play-vault-walk.log`, `play-final-checks.txt`.
- Round 15 DONE; round 16 not started.
