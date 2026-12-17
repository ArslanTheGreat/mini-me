# CURRENT STATE - 2026-12-17 00:37 UTC

This page is the quick current-state check. If an older page disagrees with this one, this one is newer.

## BETA (place 102583151469622)
- Saved version: **v770** (map audit round 7, 2026-12-17 00:37 UTC). Published stays **v681**. Not published.
- Map audit: rounds 1 to 7 DONE. **Round 8 is running now.**
- Round 7 fixed: cave/deep-vault boot and walk blocker (VillageCavern.start yields, BibleSweep/ToyPalette yield); Boot old-seam cleanup no longer destroys the 52 new cavern seams; VaultDress floorY -118 and Ore sacks on the main floor; deep floor and DARK_SPOT lights; arena floor light; RusticShapes repo copy verified 16151 bytes. Real Play walks: town spawn to mine mouth, and entry stair down to the vault floor. Not proven: one continuous spawn-to-vault walk, and the deep SunlitQuarter floor walk.
- Open after round 7: 16 deep Lamplit glass windows unlit; 3 Lamp foot and Lampwright sign far from light; hidden west-wall VaultDress stones with no floor; earlier round 6 items (HG_Clutter climb clusters, Gloaming camp gaps and DeepFlame, Ore sack gaps, market cluster, RusticFinish overhang, Sleeper leftover, Sunlit lights, ShaftLight, 9 unanchored lights).
- SAVE-LOCK.md: HOLDER none, released 2026-12-17 00:37 UTC.
- Rounds 9 to 20 remain.

## Hollow Lanterns (place 107283362385679)
- Last seen version: **v85**.
- Map audit round 1 is restarting. Known fault from real Play: the player spawns but cannot walk. Likely causes: mixed old movement scripts (MoveFeel missing, PlayerMoves is an old short copy), R6 body vs R15 scripts, and ServerGuard turning off the SpawnLocation. No round 1 edits saved yet.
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
- `docs/MAP-AUDIT-R6-CLOSE.md` says rounds 7 to 20 NOT STARTED; round 7 is now done.
