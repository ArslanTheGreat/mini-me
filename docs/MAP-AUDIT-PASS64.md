# Map audit pass 64 (TEST ONLY)

- **Claim:** Central-time `FROM: BUCK` claim heading posted before edits on `main` `1d6ef91de` after a fresh origin fetch (origin unchanged at `1d6ef91de`).
- **Fix/tests commit:** `1c2737ef1`.
- **Status:** repo side closed; push pending final fresh origin fetch and merge.
- **Scope:** map lanes and report only. Mine, mine mouth, seams, colours and payout untouched. Movement stayed closed (`FootIK.luau`, `Locomotion.luau`, `PlayerMoves.luau` parse errors reported only, not edited). Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Targets and result

1. **Door prompt text:** already correct; no source edit. Check ran: real `TravelDoors.luau` built all six doors in the three place layouts and every enabled `TravelPrompt` named its real destination: Wellmouth -> HOLLOW LANTERNS, LOST MERIDIAN; Hollow Lanterns -> WELLMOUTH, LOST MERIDIAN; Lost Meridian -> WELLMOUTH, HOLLOW LANTERNS. Every prompt had `ActionText = "Travel"`, no empty ObjectText, and no stale enabled prompt. The client draws `Travel - <destination>`. Logs: `captures/map-audit-pass64/real-proof.log`.
2. **Destination that will not load:** changed both `TravelDoors.luau` copies. A server `TeleportInitFailed` with no retry options now calls `finish` at once instead of leaving the player in `trying` with `busy` and `lastTry` set. `finish` clears `busy`, `tries`, `pendingPass`, `lastTry`, `arrivalHold`, sets `BETA_TravelState = "refused"` and shows the plain line `This route is not open yet.`. Real proof: failure with options nil ended refused, note plain, next door at the same clock accepted one travel and one cue; no stuck travel, no cooldown and no input freeze. Map and BETA copies are byte-identical; no mine block difference.
3. **8 second cooldown as the player sees it:** **UX gap for Arslan.** There is no wait signal and no countdown. The client shows `This route is not open yet.` only when the state becomes `refused` or on `TeleportInitFailed`; a press inside the 8 second cooldown returns on the server with no attribute change, so the player sees nothing and the prompt stays usable. **Cheapest small fix:** in the server cooldown branch of `travel`, call the existing `say(player, string.format("Wait %d more seconds before using this door.", math.ceil(Cfg.cooldown - (now - lastTry[player]))))` and in `TravelDoorsClient.luau` listen to `BETA_TravelNote` (already set by `say`) to show the existing `HG_TravelLine` once. This reuses the current toast line and needs no new GUI, timer or asset. Report only; no source edit for this target.
4. **Arrival:** changed both `TravelDoors.luau` copies. The first arrival now plays one `TravelArrivalCue` sound on the character root (`electronicpingshort.wav`, volume 0.35, not looped), sets `BETA_ArrivalCuePlays` and `BETA_ArrivalCueAt`, and starts a short 1.5 second arrival hold (`Cfg.arrivalHold`) instead of the full 8 second cooldown. A press inside the hold is blocked; at the hold end the hold and `lastTry` clear so the door works without an 8 second wait. Respawn does not replay the cue and clears the hold. Real proof: cue plays = 1, hold blocked at 0.5 s, accepted at 1.5 s, respawn cue still 1. Map and BETA copies are byte-identical; no mine block difference.

## Checks

- Failing first: `captures/map-audit-pass64/fail-first.log`.
- Real headless proofs: `captures/map-audit-pass64/real-proof.log`, `failed-destination-proof.log`, `arrival-proof.log`.
- Proof markers: `PASS64 REAL PROOF OK`, `PROMPT_NAMES_WELLMOUTH=OK`, `PROMPT_NAMES_HOLLOW=OK`, `PROMPT_NAMES_LOST=OK`, `PASS64 FAILED DESTINATION PROOF OK`, `PASS64 ARRIVAL PROOF OK`, `COOLDOWN UX GAP REPORTED=1`, `UX_GAP_REPORTED=1`.
- Failing first: `captures/map-audit-pass64/fail-first.log` -> `Ran 20 tests in 0.006s FAILED (failures=4, errors=15)`; all 20 tests failed before proof logs and source edits.
- Focused pass 64: `focused.log` -> `Ran 20 tests in 0.002s OK`.
- Pass 63 focused 20 OK; pass 62 focused 20 OK; pass 61 focused 20 OK; pass 60 focused 20 OK; pass 59 focused 20 OK; pass 58 focused 20 OK; pass 57 focused 20 OK.
- Map suite: `map-suite.log` -> `Ran 2021 tests in 1.089s OK (skipped=825)`, 0 failures, 0 errors.
- Luau parse check on edited TravelDoors and client files: `luau-parse.log` has 0 SyntaxError lines (unknown Roblox globals only). Existing outside-lane parse faults reported not edited.
- Count mirror: 10675 (origin 10655 + 20) before any late origin merge.
- 20 `map pass 64` TEST ONLY ledger rows; proof ledger clean; queue check `QUEUE OK`; captures `round-01..20` each hold `report.md`, `evidence.json` and `checks.log`.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. Headless Luau runs use Roblox API mocks around the real modules and real data tables. No save, no publish. TEST ONLY.
