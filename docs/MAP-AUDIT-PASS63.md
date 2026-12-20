# Map audit pass 63 (TEST ONLY)

- **Claim:** Central-time `FROM: BUCK` claim heading posted before edits on `main` `1ed0272b6` after a fresh origin fetch (origin unchanged at `1ed0272b6`).
- **Fix/tests commit:** `903859526`.
- **Status:** repo side closed; fresh origin main `3074e9cc9` (card audit pass 71, pickaxe feel pass 105, NPC audit pass 60) merged keeping both sides in `328eca90a`; final count mirror 10655.
- **Scope:** map lanes and report only. Mine, mine mouth, seams, colours and payout untouched. Movement stayed closed (`FootIK.luau`, `Locomotion.luau`, `PlayerMoves.luau` parse errors reported only, not edited). Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Targets and result

1. **Flood wait against the cooldown:** real `TravelDoors.luau` now clamps a Flooded retry wait to the player's remaining cooldown (`remaining = Cfg.cooldown - (os.clock() - lastTry[player])`, `wait = math.min(wait, math.max(0, remaining))`) while keeping the pass 62 `math.min(Cfg.floodDelay, Cfg.cooldown)` clamp. With a press at 100.00 s and a Flooded failure at 100.01 s, old wait 8 s retried at 108.01 s (double penalty); now wait is 7.99 s and retry is due at 108.00 s. Real proof: 107.99 s blocked with no early pass, 108.00 s accepted exactly one travel and one cue, 108.01 s blocked; `ACCEPTED_TRAVELS=1`, `CUES=1`. Map and BETA copies byte-identical; no mine block difference. Logs: `captures/map-audit-pass63/flood-edge-proof.log`, `real-proof.log`.
2. **Refused pass between two doors:** already correct; no source edit. Check ran: real TravelDoors on Hollow Lanterns refused door A through five attempts to the docs cap (`STATE_REFUSED: 1`), then door B at the same clock accepted at once with one travel and one cue (`OTHER_DOOR_WORKS: 1`, `OTHER_DOOR_TRAVELS=1`, `OTHER_DOOR_CUES=1`); `finish` clears `busy`, `tries`, `pendingPass`, `lastTry` and sets `BETA_TravelState` to `refused` in both copies, and ZoneSoundscape `on_travel_state` clears `travelMuted` and refreshes on any non-travel state. Log: `captures/map-audit-pass63/two-door-refusal-proof.log`.
3. **Bed after a refused pass:** already correct; no source edit. Check ran: real ZoneSoundscape street bed stopped once at travel mute (`oldPlaying=0`, `oldStops=1`) and on `refused` returned one active bed at volume 0.200 with one play, one street sound, one folder and no duplicate underneath (`BED_RESTORED_ONCE: 1`, `activeBeds=1`, `bedPlaysDelta=1`, `volume=0.200`, `OLD_NOT_UNDERNEATH: 1`, `duplicateStreetSounds=0`). `ZoneSoundscape.luau` is map-only with no BETA copy. Log: `captures/map-audit-pass63/bed-refusal-proof.log`.
4. **Death during the muted window:** real `TravelDoors.luau` now holds the arrival door cooldown only on the first arrival into a place (`firstArrival` in `watchArrival`), not on later local respawns; before this, map arrival placement set `lastTry` on respawn and blocked the first press. `resetTravel` on death and respawn still clears `lastTry`, `busy`, `tries`, `pendingPass` and sets `BETA_TravelState` to `idle`. Real proofs: ZoneSoundscape kept the bed muted while dead in the muted window and after respawn returned the standing street bed once at volume 0.200 (`RESPAWN_BED_ONCE: 1`, `respawnBedPlays=1`, `respawnActiveBeds=1`, `respawnVolume=0.200`); TravelDoors with real floor ground hit showed first press after respawn accepted one travel and one cue (`FIRST_PRESS_TRAVELS=1`, `FIRST_PRESS_CUES=1`), stale settle silent and old pending cleared. Map and BETA copies byte-identical; no mine block difference. Logs: `captures/map-audit-pass63/death-muted-proof.log`, `real-proof.log`.

## Checks

- Failing first: `captures/map-audit-pass63/fail-first.log` -> `Ran 20 tests in 0.005s FAILED (errors=20)`; all 20 tests failed before the proof logs.
- Focused pass 63: `Ran 20 tests in 0.002s OK` (`focused.log`).
- Real Flooded edge proof: `PASS63 FLOOD COOLDOWN EDGE PROOF OK` (`flood-edge-proof.log`).
- Real two-door refusal proof: `PASS63 TWO DOOR REFUSAL PROOF OK` (`two-door-refusal-proof.log`).
- Real bed refusal proof: `PASS63 BED REFUSAL PROOF OK` (`bed-refusal-proof.log`).
- Real death-muted proof: `PASS63 DEATH MUTED PROOF OK` (`death-muted-proof.log`).
- Pass 62 focused 20 OK; pass 61 focused 20 OK; pass 60 focused 20 OK; pass 59 focused 20 OK; pass 58 focused 20 OK; pass 57 focused 20 OK.
- Map suite: `Ran 2001 tests in 0.858s OK (skipped=825)` (`map-suite.log`); after origin merge `328eca90a` map suite still `Ran 2001 tests in 1.024s OK (skipped=825)`, 0 failures, 0 errors. Merged card 71, pickaxe 105 and NPC 60 focused 20 OK each. Proof ledger after merge `TEST ONLY: 7082 rows`; queue `QUEUE OK`.
- Luau parse check on edited TravelDoors and ZoneSoundscape files: 0 SyntaxError lines (`luau-parse.log`; unknown Roblox globals only). Existing outside-lane parse faults reported not edited.
- Count mirror: 10595 (origin 10575 + 20) before the required origin merge; after merging fresh origin main `3074e9cc9` (count 10635) keeping both sides, final count mirror is 10655 (`328eca90a`).
- 20 `map pass 63` TEST ONLY ledger rows; proof ledger clean; queue check `QUEUE OK`; captures `round-01..20` each hold `report.md`, `evidence.json` and `checks.log`.

## Remaining map-suite failures

None on this tree. Map suite is green at 2001 tests OK (skipped=825).

## Open items for owner in Studio Play

1. **Flood cooldown edge:** trigger a Flooded refusal just after a press; confirm no travel and no cue before 8.00 s, one travel and one cue at 8.00 s, and no double wait past 8.00 s.
2. **Two-door refusal:** stand between two doors, refuse one; confirm the other door works at once and the old bed is back once.
3. **Bed after refusal:** confirm one bed returns at the right volume with no old bed playing underneath.
4. **Death during muted window:** die while the bed is muted; after respawn confirm the standing bed comes back once and the door works on the first press with one cue.
5. **Owed:** pass 62 and earlier Studio Play checklists plus one real TahaLaptop Studio Play proof.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. Headless Luau runs use Roblox API mocks around the real modules and real data tables. No save, no publish. TEST ONLY.

## Fresh origin merge before push

Fresh origin main `3074e9cc9` landed card audit pass 71, pickaxe feel pass 105 and NPC audit pass 60 while pass 63 was closing. Merged keeping both sides in `328eca90a` with fix/tests `903859526` and close-out `e0b0c370c`. `BOARD-BUFFY.md` and `plans/QUEUE-REPO.md` keep both sides' entries; `README.md` count line is single 10655; `projects/hidden-gems/progress.json` keeps origin entries plus pass 63 at the front. Merged checks: pass 63 focused 20 OK, pass 57-62 focused 20 OK each, card pass 71 focused 20 OK, pickaxe pass 105 focused 20 OK, NPC pass 60 focused 20 OK, map suite 2001 tests OK (skipped=825), proof ledger `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 7082 rows`, queue `QUEUE OK`. TravelDoors map/BETA copies stay byte-identical; no mine block difference. TEST ONLY, 0 Studio Play frames.
