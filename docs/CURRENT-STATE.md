# CURRENT STATE - 2026-12-17 00:13 UTC

This page is the quick current-state check. If an older page disagrees with this one, this one is newer.

## BETA (place 102583151469622)
- Saved version: **v757** (round 6 close, 2026-12-16 21:36 UTC). Published stays **v681**. Not published.
- Map audit: rounds 1 to 6 DONE. **Round 7 is running now** (restarted 2026-12-17 00:02 UTC after the laptop reconnected). Round 7 covers the mine, caves and deep vault, the cave/deep-vault walk blocker, RusticShapes repo sync and the missing round 6 proof files.
- SAVE-LOCK.md: check the header for the live holder. It was HOLDER: none at 2026-12-16 22:14 UTC.
- Rounds 8 to 20 remain after round 7.

## Hollow Lanterns (place 107283362385679)
- Last seen version: **v85**.
- Map audit round 1 is restarting. Known fault from real Play: the player spawns but cannot walk. Likely causes: mixed old movement scripts (MoveFeel missing, PlayerMoves is an old short copy), R6 body vs R15 scripts, and ServerGuard turning off the SpawnLocation. No round 1 edits saved yet.
- Own save key HiddenGemsHL / hl_profile_. Exclusive girls: Tam Wick, Nessa Gill, Oriel Tallow.

## Lost Meridian (place 86033568702773)
- Saved version: **v83**. Map audit **round 1 DONE** (2026-12-17 00:13 UTC).
- Fixed in round 1: WorldMotionClient underHumanoid guard (the BETA_Pick Head part pinned the player at spawn); ServerGuard rescue moved from BETA coords to LM spawn (0, 3.5, 10) and dead line -360; FallSave spots set to LM spots; LM SpawnLocation stays enabled. Walk checked in Play from spawn to terrace.
- Open: quest target Q_Target 4000, 0, 816 is BETA coords; BuildState says "Map not built"; BETA boot modules build far parts near x 4000 in LM; deep caverns / Descent / HG_Ores not walked; spawn terrace overlap and darkness; sign posts on the east rim landing.
- Own save key HiddenGemsLM / lm_profile_. Exclusive girls: Astra Pell, Vesper Loam, Cygnet Rill.

## Other work
- HL and LM code parity with BETA is running file-only.
- BUCK is a Buffy (repo-side).

## Outdated pages to update
- `docs/WHERE-WE-ARE.md` still says BETA saved v683 (2026-12-15).
- `docs/BUCK-HANDOFF.md` still says round 7 lock taken 21:37 UTC and lock text in SAVE-LOCK.md.
- `docs/OPEN-LOOSE-ENDS.md` counts are from 2026-12-16 02:15 UTC.
- `docs/MAP-AUDIT-R6-CLOSE.md` says rounds 7 to 20 NOT STARTED; round 7 is now running.
