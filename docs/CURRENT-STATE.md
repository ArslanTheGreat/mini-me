# CURRENT STATE - 2026-12-17 01:26 UTC

This page is the quick current-state check. If an older page disagrees with this one, this one is newer.

## BETA (place 102583151469622)
- Saved version: **v777** (map audit round 10, 2026-12-17 01:17 UTC). Published stays **v681**. Not published.
- Map audit: rounds 1 to 10 DONE. **Round 11 is running now.**
- Round 10 fixed: waterfall beams 182 to 107; 28 warm fill lights added; transparent CastShadow parts 51 to 0. Play: Sunlit dark 2/132, Plaza 0/55, Waterfall 3/63; 1,000 lights (925 on); 31,780 BaseParts; 52/52 seam prompts ready.
- Open: Sunlit 2/132 edge samples at z550; Waterfall 3/63 cliff/ceiling samples at z3140; waterfall look not checked in a screenshot; pBuf asks: FieldBag.luau price row must read "250 Shards + 20 Glimmer", and Save.leave bound to Players.PlayerRemoving.
- SAVE-LOCK.md: check the header for the live holder.
- Rounds 12 to 20 remain.

## Hollow Lanterns (place 107283362385679)
- Saved version: **v95**. Map audit **round 2 DONE** (2026-12-17 01:26 UTC). **Round 3 is running.**
- Round 2 fixed: warp pads now have WarpTo and destination text (To_Town Wellmouth, To_W01 Wellmouth, To_W03 Lost Meridian); Level3 landing and corridor repainted in dark cave stone (261 Rock, 248 Slate, 29 teal Neon veins, 16 amber Glass panes), 13 lights warmed, 3 hanging amber lanterns, 7 floor boulders, 5 floating ceiling rocks removed; WorldPaint/ToyPalette/BibleSweep repaint stopped in HL (HG_PaintOff, HollowRings guards); CaveLight HL zones added (Level2 Mine, Level3 Vault, deep hall nil); server scripts synced to shared source (Save, Wallet, WalletLogic, MiningService, PhysicalMining, MineLife, ZoneLight, DayCycle, UltimateBoot, GirlUltimate, ServerGuard merged). Verified boot, warp prompts, runtime materials stayed, cave look in screenshots.
- Open: no walkable link from Level3 to deep areas HG_Hollow_Deep, HG_DeepHall_C, HG_BasinCrossing (landing sealed, closest deep part 199.7 studs away, no script or portal connects); direct surface-to-Level3 move can briefly race cave fade against DayCycle.
- Own save key HiddenGemsHL / hl_profile_. Exclusive girls: Tam Wick, Nessa Gill, Oriel Tallow.

## Lost Meridian (place 86033568702773)
- Saved version: **v85**. Map audit **round 2 DONE** (2026-12-17 00:54 UTC). **Round 3 is running.**
- Round 2 fixed: Q_Target and Guidance now use LM coords; BuildState says the map is built; BETA boot modules skip in LM; Deep Well portal builds on the Tide Vault floor; two Vault.WallN slabs notched so the CavernA shaft is open; terrace parapets raised; Lantern_T4 moved; SpawnLocation moved to (0, 1.6, 2); terrace uses the Lost Meridian look. Walked terrace and rim, Vault to L3_S deck, terrace to Meridian Descent floor. All 11 ore seams raycast OK.
- Open: GalleryColumn at (0, -102.5, -355) on the deck centre line; Landing2 to Flight3 joint not walked; lower CavernA decks, Sunken Shrine, CavernB, CavernC and DeepHall_BelowB not walked; Deep Well UI and Guidance steps 2 to 5 not exercised; HG_Lost_Atmosphere haze 2.60 makes the terrace very pale; BetaServer.GateLinks waits forever for HG_Town_G0 in LM.
- Own save key HiddenGemsLM / lm_profile_. Exclusive girls: Astra Pell, Vesper Loam, Cygnet Rill.

## Other work
- HL and LM code parity with BETA is running file-only.
- BUCK is a Buffy (repo-side).
- Gemkin and mechanics docs updated: docs/GEMKINS.md, docs/GEMKIN-ORIGINS.md, docs/GIRLS-LIVE-AUDIT.md, docs/ultimate.md.

## Outdated pages to update
- `docs/WHERE-WE-ARE.md` still says BETA saved v683 (2026-12-15).
- `docs/BUCK-HANDOFF.md` still says round 7 lock taken 21:37 UTC and lock text in SAVE-LOCK.md.
- `docs/OPEN-LOOSE-ENDS.md` counts are from 2026-12-16 02:15 UTC.
- `docs/MAP-AUDIT-R6-CLOSE.md` says rounds 7 to 20 NOT STARTED; rounds 7 to 10 are now done.
