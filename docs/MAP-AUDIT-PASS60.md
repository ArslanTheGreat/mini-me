# Map audit pass 60 (TEST ONLY)

- **Claim:** Central-time `FROM: BUCK` claim heading posted before edits on `main` `465331df4` after a fresh origin fetch (origin unchanged at `465331df4`).
- **Fix/tests commit:** `9e47005fd`.
- **Status:** repo side closed; fresh origin/main `d35355ce0` (card audit passes 66 and 67, Pickaxe Feel pass 102, NPC audit pass 57) merged keeping both sides in `566cadb65`; final count mirror 10394 (origin 10374 + 20); push pending final fresh origin fetch.
- **Scope:** map sound lanes only. Mine, mine mouth, seams, colours and payout untouched. Movement stayed closed (`FootIK.luau`, `Locomotion.luau`, `PlayerMoves.luau` parse errors reported only, not edited). Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Targets and result

1. **Full TravelDoors headless run (pass 59 gap):** real `TravelDoors.luau` loaded in `.tools/luau` with real `Config.Warp` values from `Shared/Config.luau` (Wellmouth, HollowLanterns, LostMeridian ids and cooldown 8). It builds the two Wellmouth doors and tests the real prompts. Walk cue plays once with walk SoundId and speed 0.85; ride cue plays once with ride SoundId and speed 1.15; a fast retry inside the cooldown does not double play (`FAST RETRY NO DOUBLE PLAY: 1`, `PassSoundPlays=1`); a disabled door stays silent (`DISABLED DOOR PASS PLAYS: 0`); rolloff is min 12, max 48 on the rift with near 1.000, edge 0.000, far 0.000. Source change: map and BETA `TravelDoors.luau` `travel` now returns when the rift `TravelPrompt` is disabled, so a disabled door stays silent even if an old Triggered callback fires. Both copies are byte-identical; no mine block difference. Log: `captures/map-audit-pass60/traveldoors-headless-proof.log`.
2. **Ten zone changes in a row:** real Wildlife module with one player moving between Sky Ray and Pine Stag for 10 changes; result one wildlife audio folder per player (`folders per player: 1`), one Sound set in it (`sound sets per player: 1`, two unique Sounds reused), `duplicateSounds=0`, `oldFolders=0`. Existing pass 59 listener folder and sound_for reuse were already correct for this target; no extra source edit was needed. Log: `captures/map-audit-pass60/wildlife-audio-proof.log`.
3. **Missing SoundAsset id cue:** map-only `projects/hidden-gems/src/server/Wildlife.luau` now checks `cue.id` is a non-empty string before creating the router, keeps `warnedCues` so one missing cue warns at most once, and wraps `build_one` in `pcall` so one bad entry does not break the rest of the world. Real proof with `ReefPulse` id nil: `warnings=1`, `missingCueSkipped=1`, `otherCuesPlay=1`, `noError=1`, all 19 creatures still build. Log: `captures/map-audit-pass60/wildlife-audio-proof.log`.
4. **Player leaves mid-cue:** map-only `Wildlife.luau` adds `router:Leave(player)` to stop and destroy that listener Sound, clear its active entry and destroy its `HiddenGemsWildlifeAudio` folder; `Wildlife.start` connects `Players.PlayerRemoving` once and `Wildlife.stop` disconnects it. Real proof: leaving player has `leftCueStopped=1`, `leftFolderCleaned=1`; other player keeps the same playing sound and folder (`otherPlayerUnchanged=1`, `otherPlaysBefore: 1`, `otherPlaysAfter: 1`). Log: `captures/map-audit-pass60/wildlife-audio-proof.log`.

## Checks

- Failing first: `captures/map-audit-pass60/fail-first.log` -> `Ran 20 tests in 0.005s FAILED (failures=5, errors=15)`; all 20 tests failed on the base tree before source edits and proof logs.
- Focused pass 60: `Ran 20 tests in 0.002s OK` (`focused.log`).
- Real TravelDoors headless proof: `PASS60 TRAVELDOORS HEADLESS PROOF OK: walk cue, ride cue, fast retry no double play, disabled door silent, rolloff edge` (`traveldoors-headless-proof.log`).
- Real Wildlife audio proof: `PASS60 WILDLIFE AUDIO PROOF OK: ten zone changes one folder, one sound set, missing cue one warning, leave cleans one player only` (`wildlife-audio-proof.log`).
- Pass 59 focused: `Ran 20 tests in 0.002s OK` (`pass59-focused.log`).
- Pass 59 Wildlife proof OK (`pass59-wildlife-proof.log`); pass 59 respawn proof OK (`pass59-respawn-proof.log`).
- Map suite: `Ran 1941 tests in 1.028s OK (skipped=825)` (`map-suite.log`), 0 failures, 0 errors.
- Luau parse check on edited files: 0 SyntaxError lines (`luau-parse.log`; unknown Roblox globals only). Existing outside-lane parse faults reported not edited.
- Count mirror: 10394 after origin d35355ce0 merged keeping both sides in 566cadb65 (origin 10374 + 20 pass 60 tests).
- 20 `map pass 60` TEST ONLY ledger rows; proof ledger clean; queue check `QUEUE OK`; captures `round-01..20` each hold `report.md`, `evidence.json` and `checks.log`.

## Remaining map-suite failures

None on this tree. Map suite is green at 1941 tests OK (skipped=825).

## Open items for owner in Studio Play

1. **TravelDoors full run:** review `traveldoors-headless-proof.log`; in Studio Play walk through a door, ride through a door, retry quickly, and stand at the edge of the pass sound range with another player far away; confirm one cue, no double play, disabled door silence and no far-player sound.
2. **Ten zone changes:** in Studio Play cross between two Wildlife zones ten times and confirm one wildlife audio folder per player, no duplicate Sounds and no old folders.
3. **Missing SoundAsset id:** when a cue asset id is missing, confirm one warning in the output, no error, and the other Wildlife cues still play.
4. **Player leaves mid-cue:** in Studio Play have one player leave during a cue and confirm their cue stops and folder is cleaned while the other player hears no change.
5. **Owed:** pass 59 and earlier Studio Play checklists plus one real TahaLaptop Studio Play proof.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. Headless Luau runs use Roblox API mocks around the real modules and real data tables. No save, no publish. TEST ONLY.
