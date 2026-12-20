# Card Audit Pass 72 — Great Tree route, cross-zone respawn, full-party travel and card page

Base: `fbf8dca9f` (Card Audit Pass 71), with fresh origin `3074e9cc9` (pickaxe feel pass 105) merged at start in `986adf389`. Area: `projects/hidden-gems-beta/src/client/GirlCompanions.luau` with the map copy `projects/hidden-gems/Client/GirlCompanions.luau` byte-identical.

Rules: TEST ONLY. 0 Studio Play frames, no Studio writes, no save, no publish. Work stayed in CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround and Roster plus their tests. No movement, no mine, no card art, no Gemkin data. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. I edit nothing outside this lane; concurrent origin progress is merged keeping both sides.

## Target 1 — Great Tree route with a full party of three

Added `ROUTE_DROP_LIMIT = 4.5`, `ROUTE_PULLBACK_STEPS = 6`, `ROUTE_PULLBACK_STEP = 13 / 20` (0.65 studs), `ROUTE_SIDE_STEP = 2.4`, `ROUTE_FLOOR_PROBE = 24`, `routeFloorAt` and `routeGuardCFrame` in `GirlCompanions.luau`. Each card probes the floor under its target. A missing floor (edge) or a floor more than 4.5 studs below the player's floor (lower level) pulls the card back toward the player in 0.65-stud steps and falls back to the last safe slot position. A blocking root or wall ray steps the card 2.4 studs to the side. The guard runs after party spacing and before the stair clamp, so all three cards stay spaced on the route and do not fall off an edge, stick behind a root or shortcut through geometry to a lower level. Check: `test_card_pass72_round01..04`, full card suite.

## Target 2 — death in one zone and respawn in another

`CharacterAdded` now resets `lastRootPos`, `lastRiding`, `lastMovePos` and `stillFor`, clears the trail before the 0.6 second wait, refreshes and enforces one card per slot, then calls `snapCompanionFollow()` before applying visibility. The `HG_Zone` and travel attribute hooks also clear the trail and snap. All companions arrive at the respawn spot in the new zone once each, in the same slots, and do not walk back from the zone where the player died. Check: `test_card_pass72_round05..08`, full card suite.

## Target 3 — full party of three through a travel door

Added `BETA_TravelAt` and `BETA_TravelNote` attribute hooks beside the existing `BETA_TravelState` hook. Each clears the trail, calls `snapCompanionFollow()` (which clears smoothed positions and runs `enforceSingleCards()`) and resets the move and still state. All three cards arrive with the player once each, in the same slots, with no companion left behind at the old place. Check: `test_card_pass72_round09..12`, full card suite.

## Target 4 — companion cards while the card page is open

The card page is `GirlCards.Collection`. `overlayOpen()` now checks `shown("GirlCards", "Collection")` and `safeShown("GirlCards", "Collection")` directly, beside the EdgeMenu and reveal checks, so world cards are hidden while the page is open and do not poke through the page or z-fight with it. Added `lastOverlay` tracking in the render loop: opening or closing the overlay clears `smoothed`, so when the page closes the cards come back clean in their current slots with no stale position. Check: `test_card_pass72_round13..16`, full card suite.

## Outside-lane notes reported only

- `Save.hydrate` non-table cards: reported only, no edit outside lane.
- `HG_TalkOpen` has no writer: reported only, no source edit outside lane.
- HUD toast count is 16 against server 14, where server 14 is right: reported only, no edit outside lane.

## Proof and close-out

- 20 fail-first rounds ran on clean merged base `986adf389` and all failed before the source edit (`captures/card-audit-pass72/fail-first.log`).
- One real proof run is captured in `captures/card-audit-pass72/real-proof.log` with source guards, mirror compare, focused pass 72 tests and full card suite.
- 29 non-mine roster rows unchanged; BETA/map copies byte-identical; 20 TEST ONLY ledger rows and count mirror handled in the close-out. No Studio Play frames, no Studio writes, no save, no publish.
