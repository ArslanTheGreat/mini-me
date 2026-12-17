# CURRENT STATE - 2026-12-17 01:04 UTC

This page is the quick current-state check. If an older page disagrees with this one, this one is newer.

## BETA (place 102583151469622)
- Saved version: **v775** (map audit round 9, 2026-12-17 01:04 UTC). Published stays **v681**. Not published.
- Map audit: rounds 1 to 9 DONE. **Round 10 is running now.**
- Round 9 fixed: CastShadow off on 1,766 transparent parts; Shadows off on all 61 PointLights (only 2 SpotLights keep shadows); 52 AlwaysOnTop seam Highlights off; 38 warm fill lights added (SunlitQuarter 17, Waterfall cave 9, Plaza 8, Mine mouth 3, Deep vault entry 1); 20 CaveLamp Range raised 36 to 44; StarterCabin Glass light fixed; 3 Gloaming Bedrolls lowered to gap 0.00. Signs: 0 empty, 0 disabled, 0 mojibake. No real floating props left. Play: 972 lights (897 on), 31,754 BaseParts, 52/52 seam prompts ready. Dark samples: Sunlit 39/132, Waterfall 14/63, Plaza 17/55, Mine mouth 0/35, Deep vault 0/37.
- Open after round 9: 51 transparent CastShadow parts remain (invisible rig or legacy); 182 waterfall beams may cost phone performance; 3 extra seam lights stay off by design; Sunlit, Plaza and Waterfall still have some edge or roof dark samples.
- SAVE-LOCK.md: check the header for the live holder.
- Rounds 11 to 20 remain.

## Hollow Lanterns (place 107283362385679)
- Saved version: **v92**. Map audit **round 1 DONE** (2026-12-17 00:51 UTC). **Round 2 is running.**
- Round 1 fixed: synced 42 shared client scripts into live BetaClient; matched starter to stock R6 body; patched ServerGuard for HL SpawnLocation; fixed WorldMotionClient spawn lock; fixed PickaxeClient legacy BETA_Pick and false toast. Real Play walk: spawn to Level3 landing, Running, hp 100, speed 18.
- Open: deep areas HG_Hollow_Deep, HG_DeepHall_C, HG_BasinCrossing not reached by foot; three warp pads near spawn have no WarpTo; Level3 landing and corridor look unfinished; old HL server still mixes older server scripts with the new client.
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
- `docs/MAP-AUDIT-R6-CLOSE.md` says rounds 7 to 20 NOT STARTED; rounds 7, 8 and 9 are now done.
