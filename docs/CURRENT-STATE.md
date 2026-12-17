# CURRENT STATE - 2026-12-17 01:39 UTC

This page is the quick current-state check. If an older page disagrees with this one, this one is newer.

## BETA (place 102583151469622)
- Saved version: **v778** (map audit round 11, 2026-12-17 01:39 UTC). Published stays **v681**. Not published.
- Map audit: rounds 1 to 11 DONE. **Round 12 is running now.**
- Round 11 fixed: Sunlit edge dark samples at z550 (1 warm fill, now 0/132); Waterfall cliff/ceiling dark samples at z3140 (2 warm fills, now 0/63); FieldBag shop price row now reads "250 Shards + 20 Glimmer"; Save.leave bound to Players.PlayerRemoving in live BetaServer.Save. Waterfall checked in Play: 107 beams, 480 water sheets, continuous cascade. Play: 1,009 lights (934 on), 31,794 BaseParts, 52/52 seam prompts, dark samples 0 in Sunlit, Waterfall and Plaza. No new critical, gameplay, navigation, visual, polish or performance fault found. Limit: DataStore is blocked in Studio, so a real leave-save was not tested.
- SAVE-LOCK.md: check the header for the live holder.
- Rounds 13 to 20 remain.

## Hollow Lanterns (place 107283362385679)
- Saved version: **v95**. Map audit **round 2 DONE** (2026-12-17 01:26 UTC). **Round 3 is running.**
- Round 2 fixed: warp pads now have WarpTo and destination text (To_Town Wellmouth, To_W01 Wellmouth, To_W03 Lost Meridian); Level3 landing and corridor repainted dark cave stone with 13 lights, 3 hanging amber lanterns, 7 floor boulders, 5 floating ceiling rocks removed; runtime repaint stopped in HL; CaveLight HL zones added; server scripts synced to shared source.
- Open: no walkable link from Level3 to deep areas HG_Hollow_Deep, HG_DeepHall_C, HG_BasinCrossing (landing sealed, closest deep part 199.7 studs away); direct surface-to-Level3 move can briefly race cave fade against DayCycle.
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
- `docs/MAP-AUDIT-R6-CLOSE.md` says rounds 7 to 20 NOT STARTED; rounds 7 to 11 are now done.
