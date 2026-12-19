# Card audit pass 47 - 20 fresh fail-first live-session state rounds (TEST ONLY)

Pass 47 follows card audit pass 46 (`4ac420981`, fix/tests `4aef4c547`) and keeps earlier passes intact. Main was pulled first to `4ac420981`; no pass 47 artifacts existed. Fix/tests commit `7ebb2786f`; close-out commit follows.

Twenty fresh fail-first rounds focus on cards following the real game state during a session: meeting a girl mid-session updates the face card, party edge, collection count and open detail at once; party changes from gameplay (edge lead swap, member leaving, met count unlocking slots 2 and 3) re-place cards at 320, 1280 and 1920 with no overlap or gap; bond reveal or bond level change updates face and detail on the next draw with no red Output when a card is hidden with B; rejoin and respawn restore saved met list and party in the same slots with the pass 45 B visibility applied again; live updates while detail is open refresh stats and bond without closing or losing scroll position.

All 20 rounds failed first on clean HEAD `4ac420981`: `Ran 20 tests in 0.010s FAILED (failures=18, errors=2)` (`captures/card-audit-pass47/fail-first.log`). After fixes: `Ran 20 tests in 0.003s OK` (`focused.log`). Full card suite: `Ran 1078 tests OK (skipped=34)` (`card-suite.log`). Each round has proof under `captures/card-audit-pass47/round-01..20/`. Stale pins in earlier card tests were refreshed for the changed draw, persist helper window, state fetch and viewport slot helper where needed.

Both edited BETA/map card pairs and server copy are byte-identical with `cmp` (CardArt, GirlCardsClient, GirlCompanions, GirlCards server). Card style rules kept: no tween/gold/purple/rainbow/glow/halo, BuilderSans, stone 186,176,158, ink 23,19,16, one TextScaled=true, companion hides with B, card art untouched. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish; Boofy's 13 read-only files, SAVE-LOCK, Pickaxe.luau, Tools.luau, movement and mine untouched.

## Owner Studio Play checks on TahaLaptop

1. Meet a new girl in the world while the collection is closed: face card, party edge and collection count update at once with no reopen. Open her detail: her data shows right away.
2. Tap the left party edge card to swap lead, let a party member leave, and meet girls until slot 2 and slot 3 unlock: cards re-place cleanly at 320, 1280 and 1920 with no overlap or gap.
3. Raise a girl's bond to reveal while cards show: face and open detail show the new bond. Hide cards with B first and trigger a reveal: no red Output.
4. Rejoin and respawn: met list and party return in the same slots, and the B hide/show state applies again as pass 45 set it.
5. Open a detail, scroll down, then trigger a stat or bond change: the detail refreshes without closing and keeps its scroll position.

## Rounds
- R01: Pass 47 round 01: Refresh after a state push still redraws cards when StateFn fails.
- R02: Pass 47 round 02: Companion face cards listen to the Reveal event and redraw.
- R03: Pass 47 round 03: Meeting a girl updates the collection count and edge stack from fresh state.
- R04: Pass 47 round 04: Detail uses a live row merged from fresh state before drawing.
- R05: Pass 47 round 05: Open detail keeps its open state and scroll position across a refresh.
- R06: Pass 47 round 06: Detail draw and page receive fresh level, met and bond values.
- R07: Pass 47 round 07: A rejected party reply does not replace the previous party state.
- R08: Pass 47 round 08: Floating cards keep their own slot offsets and never fall back to slot 1 over slot 2 or 3.
- R09: Pass 47 round 09: Viewport slot limit is one consistent helper for redraw and every frame at 320, 1280 and 1920.
- R10: Pass 47 round 10: Floating card draw uses live girl data, fresh level and reveal state in the signature.
- R11: Pass 47 round 11: CardArt.liveRow merges fresh state over the roster row and guards bad input.
- R12: Pass 47 round 12: Reveal for a card hidden with B does not error and does not turn floating cards back on.
- R13: Pass 47 round 13: Refreshing state after rejoin or respawn uses a pcall and keeps the last good state.
- R14: Pass 47 round 14: Server snapshot restores the saved met list and party order after rejoin.
- R15: Pass 47 round 15: Respawn clears the old trail positions before redrawing the same party and reapplying B.
- R16: Pass 47 round 16: Saving a party or bond change catches save failures with no red Output.
- R17: Pass 47 round 17: A live refresh keeps the detail panel visible for the same girl.
- R18: Pass 47 round 18: Open detail restores its clamped scroll position after a live redraw.
- R19: Pass 47 round 19: Open detail refresh reads fresh bond and level from live state.
- R20: Pass 47 round 20: A malformed live state payload cannot break the card redraw with red Output.
