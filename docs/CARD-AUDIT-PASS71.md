# Card Audit Pass 71 — full party spacing, stop and start, find plinth, B hide

Base: `d6f338283` (Card Audit Pass 70). Area: `projects/hidden-gems-beta/src/client/GirlCompanions.luau` with the map copy `projects/hidden-gems/Client/GirlCompanions.luau` byte-identical.

Rules: TEST ONLY. 0 Studio Play frames, no Studio writes, no save, no publish. Work stayed in CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround and Roster plus their tests. No movement, no mine, no card art, no Gemkin data. Boofy's 13 read-only HUD files, `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau` untouched. I edit nothing outside this lane; concurrent origin progress is merged keeping both sides.

## Target 1 — full party of three in a narrow lane and on a stair

Added `PARTY_SPACING = 4.2`, `PARTY_SPACING_PASSES = 2` and `partySpacingCFrame` in `GirlCompanions.luau`. Each card after the first checks earlier placed cards; if horizontal distance is under 4.2 studs it steps back along the player's lane direction (`-LookVector`), then the wall clear runs again, so three cards do not stack into one spot and do not clip a narrow wall. Added `STAIR_PROBE_STEP = 1.5`, `STAIR_FLOAT_MARGIN = 2.4` and `stairClearCFrame` with floor rays at the card and +/-1.5 studs along the lane. Card height is clamped to the stair floor (`minY`) plus a small margin (`maxY`), so it does not clip the stair or float above it. Check: `test_card_pass71_round01..04`, full card suite.

## Target 2 — stop and start

Added `IDLE_SETTLE_SECONDS = 1.2`, `STILL_EPSILON = 0.08`, `lastMovePos` and `stillFor` in `GirlCompanions.luau`. Standing still past 1.2 seconds sets `settled`: card bob is zero, and smoothed position snaps to the held target, so there is no idle jitter. When walking starts, `settled` clears, `lastMovePos` resets, and the existing `dt * 9` lerp starts from the settled spot with no snap back to an old spot. Respawn and character removal reset the still tracker. Check: `test_card_pass71_round05..08`, full card suite.

## Target 3 — find plinth

Extended cached `collectNpcPrompts` to include `Find <id>` plinth parts and `Crest <id>` label anchors, while skipping `Find ground`, `Find step` and `Find lip` parts. `avoidNpcCFrame` uses the same `NPC_CLEARANCE = 4.5` and side-step rule for a plinth as for an NPC prompt, so the card does not stand on the plinth, cover the find prompt or world label, and is never pushed into the plinth. Check: `test_card_pass71_round09..12`, full card suite.

## Target 4 — B hide in a party of three

Target 4 already correct. Check run: source check of the B handler and `applyCardVisibility` confirms B only toggles `cardsOn` and `gui.Enabled` and does not call `rebuildCards`, destroy cards or clear the card list; `enforceSingleCards` keeps one card per id and slot; model roundtrip confirms three cards hide, show again in slots 1, 2 and 3 with no duplicate and no missing companion. One line result: B hide in a party of three already correct with source and model check. Check: `test_card_pass71_round13..15`, full card suite.

## Outside-lane notes reported only

- `Save.hydrate` non-table cards: reported only, no edit outside lane.
- `HG_TalkOpen` has no writer: reported only, no source edit outside lane.
- HUD toast count is 16 against server 14, where server 14 is right: reported only, no edit outside lane.

## Proof and close-out

- 20 fail-first rounds ran on clean base `d6f338283` and all failed before the source edit (`captures/card-audit-pass71/fail-first.log`).
- One real proof run is captured in `captures/card-audit-pass71/real-proof.log` with source guards, mirror compare, focused pass 71 tests and full card suite.
- 29 non-mine roster rows unchanged; BETA/map copies byte-identical; 20 TEST ONLY ledger rows and count mirror handled in the close-out. No Studio Play frames, no Studio writes, no save, no publish.
