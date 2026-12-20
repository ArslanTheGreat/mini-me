# Card Audit Pass 70 — the companion in the world

Base: `b2ab1200c` (Card Audit Pass 69). Area: `projects/hidden-gems-beta/src/client/GirlCompanions.luau` with the map copy `projects/hidden-gems/Client/GirlCompanions.luau` byte-identical.

Rules: TEST ONLY. 0 Studio Play frames, no Studio writes, no save, no publish. Work stayed in CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround and Roster plus their tests. No movement, no mine, no card art, no Gemkin data. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` were not touched. I edit nothing outside this lane; the other progress appearing on `main` while Pass 70 ran is merged without edits.

## Target 1 — travel door or zone change

Added `ZONE_SNAP_DISTANCE = 48` and `snapCompanionFollow()` in `GirlCompanions.luau`. A root jump larger than 48 studs clears the trail and runs `enforceSingleCards()`, so one card snaps to the player with no left-behind copy and no duplicate. `workspace HG_Zone` and `player BETA_TravelState` attribute changes also clear the trail and snap. Respawn and character removal reset `lastRootPos`. Check: `test_card_pass70_round01..04`, full card suite, fail-first log.

## Target 2 — riding

Added `isRiding(rootPart)` reading `HG_Ride` and `HG_Riding` on the player and character, `RIDE_FOLLOW_RATE = 18` against `FOLLOW_RATE = 9`, and `rideAsideCFrame` with `RIDE_CLEARANCE = 4.2` plus slot spacing. On a ride state change the trail clears, so mount and dismount snap clean. Every frame still applies `uprightCFrame(now)`, and the old `dt * 9` path stays as the normal-rate branch, so there is no stuck ride offset or floating pose after unmount. Check: `test_card_pass70_round05..08`, full card suite.

## Target 3 — next to an NPC prompt

Added cached `collectNpcPrompts(now)` scanning `HG_TalkPrompt` and `TalkPrompt` `ProximityPrompt` parents, and `avoidNpcCFrame` with `NPC_CLEARANCE = 4.5` and `NPC_NEAR = 14`. A card near a prompt is pushed away from the NPC and, when it sits between the player and the NPC, moved to the side; it is never pushed into the NPC. Existing `overlayOpen()` still hides cards during talk (`HG_TalkOpen`, `HG_TalkScreen`, `HG_TalkBox`). Report only: `HG_TalkOpen` has no writer in the server; the client read is kept as an overlay guard. Check: `test_card_pass70_round09..12`, full card suite.

## Target 4 — death and respawn

`CharacterRemoving` now clears the trail, hides all cards with `hideAllCards()` and calls `enforceSingleCards()` to destroy orphans, so no ghost copy stays at the death spot. `CharacterAdded` clears the trail, waits the existing 0.6 s token-guarded delay, refreshes, calls `enforceSingleCards()`, then reapplies visibility. `cardsOn` is not reset, so B hide still works after respawn. Check: `test_card_pass70_round13..16`, full card suite.

## Outside-lane notes reported only

- `Save.hydrate` non-table cards: reported only, no edit outside lane.
- `HG_TalkOpen` has no writer: reported only, no source edit outside lane.
- HUD toast count is 16 against server 14, where server 14 is right: reported only, no edit outside lane.

## Proof and close-out

- 20 fail-first rounds ran on clean base `b2ab1200c` and all failed before the source edit (`captures/card-audit-pass70/fail-first.log`).
- One real proof run is captured in `captures/card-audit-pass70/real-proof.log` with the static/model checks and suite result.
- 29 non-mine roster rows unchanged; BETA/map copies byte-identical; 20 TEST ONLY ledger rows and count mirror handled in the close-out. No Studio Play frames, no Studio writes, no save, no publish.
