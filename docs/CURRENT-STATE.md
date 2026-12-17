# CURRENT STATE - 2026-12-17 00:55 UTC

This page is the quick current-state check. If an older page disagrees with this one, this one is newer.

## BETA (place 102583151469622)
- Saved version: **v772** (map audit round 8, 2026-12-17 00:48 UTC). Published stays **v681**. Not published.
- Map audit: rounds 1 to 8 DONE. **Round 9 is running now** (visual quality and performance pass).
- Round 8 fixed: 16 deep Lamplit glass windows lit; Lampwright sign and Lamp foot lights; VaultDress west stones skipped; HG_Clutter climb clusters seated; Gloaming camp gaps and DeepFlame; market cluster gaps; RusticFinish stall goods; Sleeper leftover removed; ShaftLight and Chest_Cyclotron Handle light; 2 static reward lights anchored. Audit: boot ends party ready, 52/52 seam prompts ready, 939 lights (864 on, 0 enabled dead), 28 deep fixtures all within 30 studs.
- SAVE-LOCK.md: check the header for the live holder.
- Rounds 10 to 20 remain.

## Hollow Lanterns (place 107283362385679)
- Saved version: **v92**. Map audit **round 1 DONE** (2026-12-17 00:51 UTC). **Round 2 is running.**
- Round 1 fixed: synced 42 shared client scripts into live BetaClient (50 scripts now); matched starter to stock R6 body and LoadCharacterAppearance = false; patched ServerGuard for HL SpawnLocation; fixed WorldMotionClient spawn lock (underHumanoidRig guard, anchored check for cast heads); fixed PickaxeClient legacy BETA_Pick and false no-pickaxe toast. Real Play walk: spawn to gate, corridor, Level2, Level3, landing, Running, hp 100, speed 18.
- Open: deep areas HG_Hollow_Deep, HG_DeepHall_C, HG_BasinCrossing not reached by foot; three warp pads near spawn have no WarpTo; Level3 landing and corridor look unfinished (lavender floor, red-brick walls, no cave lighting); old HL server still mixes older server scripts with the new client.
- Own save key HiddenGemsHL / hl_profile_. Exclusive girls: Tam Wick, Nessa Gill, Oriel Tallow.

## Lost Meridian (place 86033568702773)
- Saved version: **v85**. Map audit **round 2 DONE** (2026-12-17 00:54 UTC). **Round 3 is running.**
- Round 2 fixed: Q_Target and Guidance now use LM coords; BuildState says the map is built; BETA boot modules skip in LM (0 parts near x 4000); Deep Well portal builds on the Tide Vault floor at (-22, -30.1, -171); two Vault.WallN slabs notched so the CavernA shaft is open; terrace parapets raised and RimParapetN/E added; Lantern_T4 moved clear of the sign post; SpawnLocation moved to (0, 1.6, 2); terrace uses the Lost Meridian look. Walked in Play: terrace and rim, Vault to L3_S deck, terrace to Meridian Descent floor. All 11 ore seams raycast OK.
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
- `docs/MAP-AUDIT-R6-CLOSE.md` says rounds 7 to 20 NOT STARTED; rounds 7 and 8 are now done.
