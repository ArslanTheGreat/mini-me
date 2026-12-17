# CURRENT STATE - 2026-12-17 00:51 UTC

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
- Saved version: **v83**. Map audit **round 1 DONE** (2026-12-17 00:13 UTC). **Round 2 is running.**
- Fixed in round 1: WorldMotionClient underHumanoid guard; ServerGuard rescue moved to LM spawn (0, 3.5, 10) and dead line -360; FallSave spots set to LM spots; LM SpawnLocation stays enabled. Walk checked in Play from spawn to terrace.
- Open: quest target Q_Target 4000, 0, 816 is BETA coords; BuildState says "Map not built"; BETA boot modules build far parts near x 4000 in LM; deep caverns / Descent / HG_Ores not walked; spawn terrace overlap and darkness; sign posts on the east rim landing.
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
