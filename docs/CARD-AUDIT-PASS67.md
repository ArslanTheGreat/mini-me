# Card Audit Pass 67 - margin walk, named tap, full party phone swap and disconnect save

TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. Card audit pass 67 stays in CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround and Roster plus their tests. Boofy HUD files, Pickaxe.luau, Tools.luau, PickaxeJuice.luau, card art, Gemkin data, movement and mine are untouched. BETA and map copies are byte-identical. Outside-lane Save.hydrate non-table cards, HG_TalkOpen no writer and HUD toast 16 against server 14 (server 14 is right) remain reported only.

Base: `a287ce4c9` (card pass 66). Numbers use the 29 non-mine finds only; the mine stays out of scope.

## Target 1 - the 1.5 stud switch margin

Target 1 already correct. Check run: walk slowly across the midpoint between `anwe` `(4064.0, 0.0, 798.0)` and `coby` `(4069.0, 0.0, 798.0)` at 5.00 studs, in 101 steps of 0.05 studs. The 1.5 stud sticky margin in `watchFinds` (`bestDist + PROMPT_SWITCH_MARGIN >= currentDist`) flips once and stays on the other girl, with no flip back and forth at the boundary and no flip on a tiny step. A 0.01 stud step at the switch boundary keeps the same girl; 200 slow 0.003 steps across the middle gave exactly 1 flip.

## Target 2 - tap takes the girl the prompt names, both sides of the midpoint

Changed `GirlCards.luau` `Cards.takeFind`: it no longer rejects the tap on a stale prompt id. The watcher can flip `HG_FindPrompt` between the client reading its label and the server call. The tap still must name an un-met girl within 14 studs, so the named girl is the one met every time. The tap must take the girl the prompt names. Check both sides of the midpoint: on the anwe side read the prompt (`anwe`), tap once and only `anwe` is met; on the coby side read the prompt (`coby`), tap once and only `coby` is met. Repeat on both sides of the midpoint, and read the prompt, tap once, confirm the named girl is the one met; a stale prompt race still takes the named girl. Client sends the displayed `findPromptId` and refreshes on the response.

## Target 3 - full party and a swap on a phone

Target 3 already correct. Check run: a full party of 3 with a swap on a phone builds the new lead plus the first two party members with no duplicate. The server accepts only met roster ids, removes duplicates and ghost slots, caps at 3, pushes and persists. The prompt attribute is independent of the party swap and stays valid, so the prompt, the edge cards and the party all stay consistent; edge cards are destroyed and redrawn from the clean party, so no duplicate card and no ghost slot. Tested the full party swap list, dirty duplicate/ghost list cleaning, server `setParty` source and client `drawEdge` teardown.

## Target 4 - disconnect right after a take

Changed `GirlCards.luau` `Players.PlayerRemoving`: it now calls `pcall(persist, player)` persist before clearing `state[player]` and `findPrompts[player]`, so a disconnect right after a take keeps the met girl, the party and the save on rejoin. `Cards.meet` pays once then pushes and persists; on rejoin `saved()` restores met and party, repeat `Cards.meet` returns early before pay and `takeFind` returns false for an already-met girl. Check: take `anwe`, disconnect, rejoin: met and party keep `anwe`, wallet stays 25 Shards and 3 EXP with no double payment and no lost girl.

## Outside-lane notes (reported only)

- `Save.hydrate` still rejects non-table cards; left untouched.
- `HG_TalkOpen` has no writer; left untouched.
- HUD find toast 16 against server 14; server 14 is right, recommendation remains keep server 14 and align HUD to 14. Left untouched.

## Checks and captures

- 20 fail-first rounds in `captures/card-audit-pass67/fail-first.log`.
- One real proof in `captures/card-audit-pass67/real-proof.log`.
- Focused pass 67 rounds: `Ran 20 tests OK`; full card suite: `Ran 1483 tests OK (skipped=34)`; count mirror 10354 (origin 10334 + 20 pass 67 tests).
- Base `a287ce4c9`; fix/tests `a0d4717ad`; fresh origin/main `a287ce4c9` fetched before start and before push with no newer origin commit at fetch. 0 Studio Play frames, no Studio writes, no save, no publish.
