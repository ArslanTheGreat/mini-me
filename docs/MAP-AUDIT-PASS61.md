# Map audit pass 61 (TEST ONLY)

- **Claim:** Central-time `FROM: BUCK` claim heading posted before edits on `main` `ca2f76cb4` after a fresh origin fetch (origin unchanged at `ca2f76cb4`).
- **Fix/tests commit:** `aa4a89df2`; close commit `48d505db3`; closed heading `20ac819c8`; fresh origin `b2ab1200c` merged keeping both sides in `6c1609645`.
- **Status:** closed on branch; fresh origin `main` `b2ab1200c` (card audit passes 68 and 69, pickaxe feel pass 103, NPC audit pass 58) merged keeping both sides in `6c1609645`; merged focused 20 OK, map suite 1961 OK (skipped=825); final count mirror 10495 (origin 10475 + 20). Push `HEAD:main` after final fresh origin fetch.
- **Scope:** map lanes and report only. Mine, mine mouth, seams, colours and payout untouched. Movement stayed closed (`FootIK.luau`, `Locomotion.luau`, `PlayerMoves.luau` parse errors reported only, not edited). Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Targets and result

1. **Hollow Lanterns and Lost Meridian doors:** real `TravelDoors.luau` loaded in `.tools/luau` with real `Config.Warp` values and 8 second cooldown for each place id (HollowLanterns 107283362385679, LostMeridian 86033568702773). Each builds its two doors. Walk and ride cues play once; retry at once and at 7.9 s is blocked on the per-player cooldown, so there is no double travel and no extra sound. Source change in map and BETA `TravelDoors.luau`: travel now queues the pass cue per player and `attempt` plays it only when `TeleportAsync` accepts the pass; a refused first attempt plays no sound, and an accepted retry plays one. Rolloff is min 12 max 48 with near 1.000, edge 0.000, far 0.000. Both copies are byte-identical; no mine block difference. Log: `captures/map-audit-pass61/traveldoors-other-doors-proof.log`.
2. **Two players through the same door at the same second:** already correct; no source edit. Check ran: real TravelDoors proof with two players triggering one door in the same second gives `travels=2`, `sound per real pass: 2`, one travel each; player C travels inside player A cooldown while A retry stays blocked (`own cooldown: 1`, `no shared block: 1`). Source check: `lastTry`, `busy`, `tokens` and `pendingPass` are keyed by player. Log: `captures/map-audit-pass61/two-players-proof.log`.
3. **Player travels while holding a tool:** already correct; no source edit. Check ran: real TravelDoors pass with a held pickaxe Tool and a Backpack lantern keeps Tool parent Character 1, Tool destroyed 0, Backpack tool survives 1 and carry attributes unchanged 1. Source checks confirm `PickaxeCarry` keeps the stowed pose and tier key on teleport, resets on `CharacterRemoving` and `CharacterAdded` and re-attaches, and `ToolOwn` never deletes a tool, keeps `DEFAULT_TOOLS` and restores them on the new server; TravelDoors saves before `TeleportAsync` when Save exists. `PickaxeCarry.luau` and `ToolOwn.luau` map/BETA copies are byte-identical and were not edited. Log: `captures/map-audit-pass61/tool-carry-travel-proof.log`.
4. **Wildlife data report:** report only; no data edit. Real `SoundAssets.luau` and real Wildlife data loaded in `.tools/luau`: 19 creatures across 6 species, every creature has a real non-empty `rbxasset://sounds/...` SoundAsset id, `allCueIdsReal=1`, `warnCues=0`, `CUES THAT WOULD WARN TODAY: none`. Log: `captures/map-audit-pass61/wildlife-data-report.log`.

## Checks

- Failing first: `captures/map-audit-pass61/fail-first.log` -> `Ran 20 tests in 0.007s FAILED (failures=1, errors=19)`; all 20 tests failed before the proof logs.
- Focused pass 61: `Ran 20 tests in 0.002s OK` (`focused.log`).
- Real TravelDoors other-doors proof: `PASS61 TRAVELDOORS OTHER DOORS PROOF OK` (`traveldoors-other-doors-proof.log`).
- Real two-players proof: `PASS61 TWO PLAYERS SAME DOOR PROOF OK` (`two-players-proof.log`).
- Real tool-carry proof: `PASS61 TOOL CARRY TRAVEL PROOF OK` (`tool-carry-travel-proof.log`).
- Real Wildlife data report: `PASS61 WILDLIFE DATA REPORT OK` (`wildlife-data-report.log`).
- Pass 60 focused 20 OK; pass 57 focused 20 OK; pass 59 focused 20 OK; pass 60 Wildlife proof still OK.
- Map suite: `Ran 1961 tests in 0.910s OK (skipped=825)` (`map-suite.log`), 0 failures, 0 errors. After merge of origin `b2ab1200c` in `6c1609645`, merged focused 20 OK and merged map suite 1961 tests OK (skipped=825); pickaxe 103, NPC 58, card 68 and card 69 focused 20 OK each. TravelDoors map/BETA copies stay byte-identical; PickaxeCarry and ToolOwn unchanged from origin.
- Luau parse check on edited TravelDoors files: 0 SyntaxError lines (`luau-parse.log`; unknown Roblox globals only). Existing outside-lane parse faults reported not edited.
- Count mirror: 10414 (origin 10394 + 20 pass 61 tests) before any late origin merge.
- 20 `map pass 61` TEST ONLY ledger rows; proof ledger clean; queue check `QUEUE OK`; captures `round-01..20` each hold `report.md`, `evidence.json` and `checks.log`.

## Origin merge

Fresh origin `main` advanced to `b2ab1200c` (card audit passes 68 and 69, pickaxe feel pass 103, NPC audit pass 58) before push. Merged keeping both sides in `6c1609645`: BOARD-BUFFY.md and plans/QUEUE-REPO.md keep both headings/updates, README.md has single count line 10495, progress.json keeps origin entries plus pass 61 entries. Merged pass 61 focused 20 OK, merged map suite 1961 tests OK (skipped=825), pickaxe 103 20 OK, NPC 58 20 OK, card 68 20 OK, card 69 20 OK. Final count mirror 10495 (origin 10475 + 20); origin base count was 10475. No TravelDoors conflict; origin changed no TravelDoors content, PickaxeCarry and ToolOwn match origin and were not edited by pass 61.

## Remaining map-suite failures

None on this tree. Map suite is green at 1961 tests OK (skipped=825).

## Open items for owner in Studio Play

1. **Hollow Lanterns and Lost Meridian doors:** walk and ride through a door in each place; retry quickly inside the 8 second cooldown and confirm no double travel, no extra sound and a sound only when a travel is accepted.
2. **Two players same door:** have two players use the same door at the same second; confirm one travel and one pass sound each, and one player's cooldown does not block the other.
3. **Tool travel:** travel while holding a tool and confirm the tool and pickaxe carry survive with no lost tool and no stale carry.
4. **Owed:** pass 60 and earlier Studio Play checklists plus one real TahaLaptop Studio Play proof.

## Not proven

Real Studio Play proof is owed on TahaLaptop Studio: this cloud chat has 0 Play frames. Headless Luau runs use Roblox API mocks around the real modules and real data tables. No save, no publish. TEST ONLY.
