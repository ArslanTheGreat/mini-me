# CURRENT STATE - 2026-12-17 02:13 UTC

This page is the quick current-state check. If an older page disagrees with this one, this one is newer.

## BETA (place 102583151469622)
- Saved version: **v778** (map audit round 11, 2026-12-17 01:39 UTC). Published stays **v681**. Not published.
- Map audit: rounds 1 to 11 DONE. **Round 12 is running now** (end-to-end gameplay pass in Play).
- Round 11 fixed: Sunlit and Waterfall dark samples now 0; FieldBag shop price row reads "250 Shards + 20 Glimmer"; Save.leave bound to Players.PlayerRemoving in live BetaServer.Save. Play: 1,009 lights (934 on), 52/52 seam prompts, no new fault found.
- SAVE-LOCK.md: check the header for the live holder.
- Rounds 13 to 20 remain.

## Hollow Lanterns (place 107283362385679)
- Saved version: **v99**. Map audit **round 3 DONE** (2026-12-17 02:13 UTC). **Round 4 is running.**
- Round 3 fixed: 4 working Deep Road gates (Level3 landing to Shaft Landing, Shaft Landing to Deep Hall) so all 3 deep areas are reachable; cave fade race fixed (ZoneLight.refresh and HG_CaveSync RemoteEvent, UndergroundLight holds cave clock during fade); 149 deep lights enabled (HG_Hollow_Deep 137/137, HG_DeepHall_C 10/10, HG_BasinCrossing 2/2, 0 dead); LightZone_DeepHall added with stone gate frames, aprons and 6 amber lanterns; FallSave deep spots added and gate travel forgets old ground. Verified in Play: all 4 gates both ways, walk from Shaft Landing to HG_BasinCrossing path, cave fade test, exit to surface light restored.
- Open: deep access is by warp gates, not one continuous walkable stair or tunnel; deep halls still dark away from lamps; 161 deep and gate lights on, performance not measured; Level3 gate sign partly crossed by hanging lantern; reload of saved v99 not checked.
- Own save key HiddenGemsHL / hl_profile_. Exclusive girls: Tam Wick, Nessa Gill, Oriel Tallow.

## Lost Meridian (place 86033568702773)
- Saved version: **v85**. Map audit **round 2 DONE** (2026-12-17 00:54 UTC). **Round 3 is running.**
- Round 2 fixed: Q_Target and Guidance now use LM coords; BuildState says the map is built; BETA boot modules skip in LM; Deep Well portal builds on the Tide Vault floor; two Vault.WallN slabs notched so the CavernA shaft is open; terrace parapets raised; Lantern_T4 moved; SpawnLocation moved to (0, 1.6, 2); terrace uses the Lost Meridian look. Walked terrace and rim, Vault to L3_S deck, terrace to Meridian Descent floor. All 11 ore seams raycast OK.
- Open: GalleryColumn at (0, -102.5, -355) on the deck centre line; Landing2 to Flight3 joint not walked; lower CavernA decks, Sunken Shrine, CavernB, CavernC and DeepHall_BelowB not walked; Deep Well UI and Guidance steps 2 to 5 not exercised; HG_Lost_Atmosphere haze 2.60 makes the terrace very pale; BetaServer.GateLinks waits forever for HG_Town_G0 in LM.
- Own save key HiddenGemsLM / lm_profile_. Exclusive girls: Astra Pell, Vesper Loam, Cygnet Rill.

## Other work
- HL and LM code parity with BETA is running file-only in a new chat.
- BUCK is a Buffy (repo-side). docs/WHERE-WE-ARE.md and docs/BUCK-HANDOFF.md were updated by BUCK on 2026-12-17.

## Outdated pages to update
- `docs/OPEN-LOOSE-ENDS.md` counts are from 2026-12-16 02:15 UTC.
- `docs/MAP-AUDIT-R6-CLOSE.md` says rounds 7 to 20 NOT STARTED; rounds 7 to 11 are now done.
