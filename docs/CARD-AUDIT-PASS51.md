# Card audit pass 51 - 20 fresh fail-first met and not-met collection state rounds (TEST ONLY)

Pass 51 follows card audit pass 50 (`63e930868`, fix/tests `c83031174`) and keeps earlier passes intact. Main was checked at `63e930868`; no pass 51 artifacts existed. Twenty fresh fail-first rounds check met and not-met card states in the collection: fresh 0 met data path, partial 1 met and few met, one whole tier met, all 43 met, live meet while on screen and while detail is open, selected card highlight on both states, not-met tap to a locked detail, 320 px count and filter-label fit, 43-card two-column grid scroll, and the roster tier/family totals 2/4/7/12/18 and Ember 8, Tide 8, Verdant 8, Gale 7, Umbra 5, Radiant 7. Fix/tests commit `c83031174`; close-out commit follows. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Faults found and fixed

1. **Not-met cards leaked hidden identity through the card face.** `CardArt.draw` set `Rank`, `Token` and `Word` attributes and the `Hero picture` `AssetPath` attribute even when `met = false`, and left her real name, rarity word and rank, ability and stats in both the old hidden face and the new hero data layer under the 0.35 veil. Fix: new `CardArt.LOCKED_*` placeholders; not-met cards clear `Rank`, `Token`, `Word` and `AssetPath`, and redact `nameLabel`, `wordLabel`, `attackLabel`, `statLabel`, `heroName`, `heroRarity`, `heroRank`, `heroAbility` and `heroStats` to `? ? ?`, `?`, `LOCKED`. Met cards are unchanged; the `NOT MET` tag and zone hint stay visible.
2. **The not-met detail page showed the hidden girl's name, ability, stats, facts and heritage.** `CardArt.page` ignored `opts.met`. Fix: `page` reads `local met = opts.met ~= false`; when not met it sets the heading to `NOT MET`, ability pill to `LOCKED`, sentence to the locked hint plus her zoneName hint, facts to `HIDDEN`, bond line to `LV ? - BOND ?%`, zeroes the bond fill and returns before the heritage block.
3. **The detail header printed the hidden name.** `openDetail` set `CARD - <name>` for every girl. Fix: when `not girl.met`, the title becomes `CardArt.LOCKED_TITLE` (`CARD - NOT MET`).
4. **Not-met cards could not be tapped.** The collection grid only created a tap button for met girls, so selected highlight and detail could not be reached on not-met cards. Fix: a separate `lockedButton` branch creates the same 1x1 transparent tap layer at ZIndex 40 for valid not-met ids; it opens the locked detail without calling `PartyFn` or changing the party. The met card path is unchanged. Selected highlight (`CardSelected`, `Selected cap`, `Selected foot`) now applies to both states.
5. **Tier and family filter tabs carried no roster counts.** Fix: `makeTier` appends the full-roster tier total (Prism 2, Radiant 4, Lustrous 7, Polished 12, Rough 18) and uses 11 px so all six labels fit at 320 px; `makeFilter` appends the full-roster family total (Ember 8, Tide 8, Verdant 8, Gale 7, Umbra 5, Radiant 7). Counts come from `Roster.all`, so they stay right when some girls are not met. Tier headers still show `owned / ofTier` from met state, and the top count still follows the active tier and family filter.
6. **All-43 view had no completion marker.** Fix: `countLabel:SetAttribute("Complete", visibleTotal > 0 and visibleMet == visibleTotal)` is set from the visible met/total count; `43 / 43 met` measures about 61 px in the 100 px count label at 320 px, so it does not overflow.
7. **Fresh-player note.** The server `blank()` and `saved()` still mark the starter `mica` as met by design, so a brand-new live profile normally starts at `1 / 43 met`. Pass 51 did not change server starter state; the 0-met data path, count, veils, redaction and locked detail are covered with an all-false state fixture. The 43-card grid uses the existing `CardArt.gridMetrics` two-column layout at 320 px (22 rows, last row single card) with no cap.

## Checks

- Clean base `63e930868`: `Ran 20 tests in 0.011s` `FAILED (failures=20)` (`captures/card-audit-pass51/fail-first.log`).
- Focused pass 51 after fix: `Ran 20 tests in 0.010s` `OK` (`captures/card-audit-pass51/focused.log`).
- Card suite after fix: `Ran 1158 tests in 0.443s` `OK (skipped=34)` (`captures/card-audit-pass51/card-suite.log`).
- Count mirror: `9329` Python tests before origin merge (9309 before pass 51 + 20 new); `9369` Python tests final on merged tree after origin map pass 49 and pickaxe pass 86 tests.
- BETA and map copies byte-identical: `CardArt.luau`, `GirlCardsClient.luau`. `GirlCompanions.luau`, `GirlCards.luau`, card art and server files untouched.
- No tween, gold, new purple, rainbow, glow or halo; BuilderSans only; one `TextScaled = true` in CardArt; stone 186,176,158 and ink 23,19,16 kept; no banned `Color3.fromRGB(186, 146, 84)`; no `UITextSizeConstraint`.
- `python3 scripts/proof_ledger.py --check`: clean after rows added.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading via `scripts/post_heading.py`, UTC timestamp changed to Central-time `FROM: BUCK` on `BOARD-BUFFY.md`; heading and count tests pass.
- Origin/main merged keeping both sides; final count mirror on merged tree recorded in the close-out docs.
- 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine untouched.

## Owner Studio Play checks on TahaLaptop

1. On a fresh profile or a test state with every girl not met: check the collection count, every card veil with NOT MET and the zone hint, and tap a not-met card: it should open a locked detail with no hidden name, ability or stats; check the card tooltip/attributes show no hidden rank, token, word or asset path.
2. Partially meet 1 girl, then a few girls, then all girls in one tier: only met girls should drop the veil; count and tier header owned/total should follow; tier and family filter tab totals should stay 2/4/7/12/18 and 8/8/8/7/5/7.
3. Tap both met and not-met cards: selected highlight should show on both; not-met detail should stay locked and not change the party; met detail should show full name, ability, stats and heritage.
4. Meet a girl while the collection is on screen and while her detail is open on her: the veil should clear live, the count should update, and an open not-met detail should update to her full detail.
5. With all 43 met: count should read `43 / 43 met` at 320 px with no cut; scroll through the two-column grid to the last card with no clipping; no errors in Output.
6. Check the tier and family tab labels at 320, 360 and 430 px: all counts should read clearly, no tab label should be cut, and no card should cover a tab.

## Rounds
- R01: Pass 51 round 01: fresh 0 met collection reads 0 / 43 met and marks completion state.
- R02: Pass 51 round 02: fresh not-met card face hides name ability and stats labels.
- R03: Pass 51 round 03: not-met cards clear hidden attributes and the asset path.
- R04: Pass 51 round 04: both old and new face layers redact hidden labels under the veil.
- R05: Pass 51 round 05: every not-met card keeps its NOT MET tag and zone hint under the veil.
- R06: Pass 51 round 06: not-met detail page redacts name ability stats and heritage.
- R07: Pass 51 round 07: a not-met detail title does not print her hidden name.
- R08: Pass 51 round 08: a not-met card can be tapped to open her locked detail without changing the party.
- R09: Pass 51 round 09: with 1 met girl only her veil drops and she keeps a normal detail.
- R10: Pass 51 round 10: a few met girls keep the visible count and owned / total tier headers exact.
- R11: Pass 51 round 11: when a whole tier is met its veil stays off and its details stay visible.
- R12: Pass 51 round 12: selected highlight and detail behave on both met and not-met cards.
- R13: Pass 51 round 13: all 43 met reads 43 / 43 met with no overflow and a completion marker.
- R14: Pass 51 round 14: all 43 cards in the two-column 320 px grid scroll without clipping the last card.
- R15: Pass 51 round 15: meeting a girl while the collection is on screen clears her veil and updates the count.
- R16: Pass 51 round 16: meeting a girl while her detail is open refreshes the title and unlocks the page.
- R17: Pass 51 round 17: tier filter buttons show the 2, 4, 7, 12 and 18 roster totals.
- R18: Pass 51 round 18: family filter buttons show their roster counts and fit at 320 px.
- R19: Pass 51 round 19: tier and family filter counts stay full-roster totals when some girls are not met.
- R20: Pass 51 round 20: style guard, byte-identical copies and new locked constants stay intact.
