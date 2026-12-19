# Map audit pass 53 (TEST ONLY)

Pass 53 is a 20-round non-mine map remote, probe, argument and rate-limit safety audit on main `60c9852de` (pass 52 landed). It was claimed with a `FROM: BUCK` heading on `BOARD-BUFFY.md` before source edits.

Scope is keeping non-mine map remotes and control probes safe from normal players: CuttingControl and ClaimControl owner/devAllow gates, argument types and caps, rate limits on probes and prompts, save/teleport helpers, and remote spam. Fixes keep the look and normal play unchanged. No mine work was done. The mine, mine mouth, mine seams, seam colours and seam payout were not edited, tested, walked, lit or recoloured.

All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play proof on TahaLaptop stays owed. No Studio writes, no save, no publish. `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement, HUD, lighting and other lanes' active files were not touched.

## Round table

| Round | Fault | Fix and check |
| --- | --- | --- |
| 1 | `CuttingHouse.luau` CuttingControl allowlist: CuttingControl accepted any player, so a normal first player could run owner-only probes. | Add probeAllowed(who) using Config.devAllow and refuse a non-allowed player quietly with "not allowed". | `test_map_pass53_round01` failed first then OK; `captures/map-audit-pass53/round-01/`. Studio Play owed. |
| 2 | `CuttingHouse.luau` CuttingControl rate limit: CuttingControl probes had no rate limit, so repeated calls could spam saves and currency grants. | Add a 0.25 s PROBE_COOLDOWN per player and answer "too fast" while it is active. | `test_map_pass53_round02` failed first then OK; `captures/map-audit-pass53/round-02/`. Studio Play owed. |
| 3 | `CuttingHouse.luau` CuttingControl action type: CuttingControl OnInvoke did not check the action type before comparing actions. | Reject a non-string action quietly with "bad action". | `test_map_pass53_round03` failed first then OK; `captures/map-audit-pass53/round-03/`. Studio Play owed. |
| 4 | `CuttingHouse.luau` GiveShards argument: CuttingControl GiveShards passed tonumber(arg) straight to Wallet.add, so negative, NaN, huge or fractional values could grant bad currency. | Accept only a finite integer 1..10000; nil still defaults to 100; reject any other value with "bad amount". | `test_map_pass53_round04` failed first then OK; `captures/map-audit-pass53/round-04/`. Studio Play owed. |
| 5 | `CuttingHouse.luau` GiveCore bag cap: CuttingControl GiveCore had no profile type guard and no bag cap, so spam could grow the core list without limit. | Guard a non-table profile and cores, cap the probe at 100 cores and return "bag full" beyond it. | `test_map_pass53_round05` failed first then OK; `captures/map-audit-pass53/round-05/`. Studio Play owed. |
| 6 | `CuttingHouse.luau` Bond argument: CuttingControl Bond used tostring(arg) with no type or pattern check, so bad ids reached Cards.addBond. | Accept nil (tove) or a 1-32 character word string only; reject other values with "bad id". | `test_map_pass53_round06` failed first then OK; `captures/map-audit-pass53/round-06/`. Studio Play owed. |
| 7 | `CuttingHouse.luau` cut prompt cooldown: The Cutting House cut prompt called CuttingHouse.cut with no per-player click cooldown or player type guard. | Validate the Player and pace prompt presses at the existing cutHold interval per player. | `test_map_pass53_round07` failed first then OK; `captures/map-audit-pass53/round-07/`. Studio Play owed. |
| 8 | `Claim.luau` ClaimControl allowlist: ClaimControl hooks always acted for Players:GetPlayers()[1], so a normal first player could be claimed or simulated for. | Add controlPlayer() that returns only a Config.devAllow player; all four action hooks use it; hook rate limits stay for round 9. | `test_map_pass53_round08` failed first then OK; `captures/map-audit-pass53/round-08/`. Studio Play owed. |
| 9 | `Claim.luau` ClaimControl rate limit: ClaimControl hooks had no rate limit, so repeated invocation could spam Pay, Simulate and Claim. | Add a shared 0.25 s controlReady() guard to Claim, Refresh, Pay, Simulate and Collect with "too fast". | `test_map_pass53_round09` failed first then OK; `captures/map-audit-pass53/round-09/`. Studio Play owed. |
| 10 | `Claim.luau` Claim prompt cooldown: The Claim prompt called Claim.claim with no player type guard and no per-player click cooldown. | Validate a real Player and add a 0.3 s per-player cooldown before Claim.claim. | `test_map_pass53_round10` failed first then OK; `captures/map-audit-pass53/round-10/`. Studio Play owed. |
| 11 | `Claim.luau` Collect prompt cooldown: The Collect prompt called Claim.collect with no player type guard and no per-player click cooldown. | Validate a real Player and add a 0.3 s per-player cooldown before Claim.collect. | `test_map_pass53_round11` failed first then OK; `captures/map-audit-pass53/round-11/`. Studio Play owed. |
| 12 | `TravelDoors.luau` travel player type: TravelDoors travel() accepted any Instance player, not only a real Player. | Require player:IsA("Player") after the pinned type guard, before any cooldown or save. | `test_map_pass53_round12` failed first then OK; `captures/map-audit-pass53/round-12/`. Studio Play owed. |
| 13 | `TravelDoors.luau` travel door data: TravelDoors travel() did not validate door.key and door.name before saving and trying a teleport. | Require string door.key, numeric Places[door.key] and string door.name before the save step. | `test_map_pass53_round13` failed first then OK; `captures/map-audit-pass53/round-13/`. Studio Play owed. |
| 14 | `TravelDoors.luau` travel prompt guard: The travel door prompt handler passed any value to travel() with no player type guard. | Check the Player type in the travel prompt Triggered handler before calling travel(). | `test_map_pass53_round14` failed first then OK; `captures/map-audit-pass53/round-14/`. Studio Play owed. |
| 15 | `Clutter.luau` sign read cooldown: The carved sign read prompt had no per-player cooldown, so repeated presses spammed toast and sign state. | Add a 0.5 s per-player signReadAt cooldown in the SignPrompt handler. | `test_map_pass53_round15` failed first then OK; `captures/map-audit-pass53/round-15/`. Studio Play owed. |
| 16 | `CuttingHouse.luau` LooseCore argument: CuttingControl LooseCore used tostring(arg) with no type or pattern check before calling looseCore. | Accept nil ("timber") or a 1-32 character word string only; reject others with "bad kind". | `test_map_pass53_round16` failed first then OK; `captures/map-audit-pass53/round-16/`. Studio Play owed. |
| 17 | `TravelDoors.luau` travel parent check: TravelDoors travel() did not check that the player is still in Players before starting a save and teleport. | Return before the save when player.Parent ~= Players. | `test_map_pass53_round17` failed first then OK; `captures/map-audit-pass53/round-17/`. Studio Play owed. |
| 18 | `Save.luau` ClientReady once: The Save ClientReady remote printed on every client fire, so a client could spam Output and logs. | Guard a real Player and keep a weak readySeen table so the handshake logs once per player. | `test_map_pass53_round18` failed first then OK; `captures/map-audit-pass53/round-18/`. Studio Play owed. |
| 19 | `Hoverboard.luau` Hoverboard remote gate: The Hoverboard remote did not validate the player or action and did not gate the owner before Toggle and State. | Validate a Player and string action, and return quietly for a non-owner. | `test_map_pass53_round19` failed first then OK; `captures/map-audit-pass53/round-19/`. Studio Play owed. |
| 20 | `Hoverboard.luau` Hoverboard remote cooldown: The Hoverboard remote had no rate limit, so repeated Toggle calls could spam board creation and destruction. | Add a 0.25 s per-player boardAt cooldown after the owner gate. | `test_map_pass53_round20` failed first then OK; `captures/map-audit-pass53/round-20/`. Studio Play owed. |

## Remotes and attributes checked

- **CuttingControl (BindableFunction, ServerStorage):** gated to `Config.devAllow`, paced 0.25 s, action/amount/id/kind checked, GiveCore capped at 100.
- **ClaimControl (BindableFunction, ServerStorage):** hooks use only a `Config.devAllow` player and share a 0.25 s pace. Claim and Collect prompts validate a real Player and pace at 0.3 s.
- **TravelDoors prompt:** travel validates the Player type, door key/name and player.Parent, keeps its existing cooldown and save-first check.
- **Clutter SignPrompt:** validates a Player and paces at 0.5 s.
- **Save ClientReady RemoteEvent:** validates a Player and logs once per player with a weak table.
- **Hoverboard RemoteEvent:** validates Player and action type, refuses non-owners quietly, paces at 0.25 s per player and keeps the real owner id gate.
- **Read but not edited:** `Guide.luau` has no BETA copy and its remote buy path already validates floor/price/balance through `pageFloor` and `Guide.buy`; flagged as map-only for its lane. `GateLinks.luau` is map-only and already has a 3 s prompt cooldown; it saves before teleport but does not check the save result; flagged for its lane. NpcTalk, GirlCards, GirlGear, Inventory, ToolOwn, DeepWell, Ride, GirlUltimate and mining remotes are other lanes or mine scope and were left alone; their clients do not get validators changed here. No server-trusted arbitrary client attribute read was found in the edited non-mine modules.
- **No asset or look changes** were made in this pass.

## Checks

- Failing first: `Ran 20 tests in 0.011s FAILED (failures=20)` (`captures/map-audit-pass53/fail-first.log`).
- Focused pass 53: `Ran 20 tests in 0.004s OK` (`focused.log`); all 6 BETA/map pairs byte-identical (`cmp` OK).
- Own-lane pins: `test_map_pass41*` to `test_map_pass49*` -> `Ran 180 tests in 0.033s OK` (`own-lane.log`).
- Map suite: `python3 -m unittest discover -s scripts/test -p 'test_map_*.py'` -> `Ran 1801 tests in 1.010s FAILED (failures=68, errors=1, skipped=825)`; 66 failures are prior outside-lane pins, 2 are the pass 49 pins `test_map_pass19_round12` and `test_map_pass19_round13` broken by origin card pass 50 `GirlCompanions`, and the 1 error `test_map_pass35_round9.test_guard` is pre-existing. No pass 42-53 or edited-module test failed (`map-suite.log`).
- Related checks: `test_travel_doors`, `test_deep_gates`, `test_blocky_look`, `test_blocky_body` -> `Ran 42 tests OK (skipped=15)`.
- Fix/tests commit `09f343d7e`; proof `captures/map-audit-pass53/round-01..20/` (`report.md`, `evidence.json`, `checks.log`) and `README.md`; 20 `map pass 53` TEST ONLY ledger rows.

## Open items for Master in Studio Play

1. **Normal play:** fresh Play on TahaLaptop; confirm claiming a plot, collecting offline Shards, pressing the Cutting House bench, reading the carved sign, using a travel door and riding the owner's hoverboard work as before with no new red Output.
2. **Probe gate:** with a normal test player first in the server, invoke CuttingControl Claim/Report or a probe on the first non-owner player; confirm it answers "not allowed" and changes nothing. With the devAllow owner id, confirm a probe works; giving Shards with nil still gives 100 and with a bad value answers "bad amount".
3. **Probe pace:** call a CuttingControl/ClaimControl hook twice within 0.25 s; confirm the second answers "too fast" and nothing is saved or granted twice.
4. **Prompt pace and remote spam:** press the Claim, Collect, carved sign, cut bench and travel door prompts quickly; confirm one normal result per press and no spam saves, cuts or teleports. Fire Hoverboard Toggle as a non-owner and as the owner quickly; confirm the non-owner is refused quietly and the owner toggles once per 0.25 s.
5. **Mine untouched:** confirm the mine, mouth, seams, colours and payout were not changed, and check no red Output during normal play.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. No save, no publish. TEST ONLY.

## Final origin merge

Origin/main `eb0034655` (NPC audit pass 51 and pickaxe feel pass 91) was merged keeping both sides in `5a7991ca1`; pass 53 fixes, tests, proofs, ledger rows and headings stay. Final count mirror 9629; after merge focused pass 53 `Ran 20 tests in 0.004s OK`, own-lane pins `Ran 180 tests in 0.027s OK`, map suite `Ran 1801 tests in 0.890s FAILED (failures=68, errors=1, skipped=825)`: 66 prior outside-lane failures plus the 2 pass 49 pins broken by origin card pass 50, and 1 pre-existing error; no pass 53 or edited-module failure. Proof ledger clean, `QUEUE OK`.
