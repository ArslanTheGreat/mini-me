# Card audit pass 52 - 20 fresh fail-first zone hint, locked detail and first-run round (TEST ONLY)

Pass 52 follows card audit pass 51 (`943c86477`, fix/tests `c83031174`) and keeps earlier passes intact. Main was checked at `943c86477`; no pass 52 artifacts existed. Twenty fresh fail-first rounds check the not-met zone hint and how a player finds each girl: all 43 roster zone keys and names against the map `Roster.zones`, face and locked detail hint equality, 320 px veil fit and contrast, locked detail leak rules, first-run starter `mica` state with count and tier/family tabs, and the pass 51 `Complete` marker rules. Fix/tests commit `bd2739f9b`; close-out commit follows. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Faults found and fixed

1. **Locked detail told every player the wrong place and added extra text.** `CardArt.page` set the not-met sentence to `CardArt.LOCKED_PAGE .. " " .. lockedZone`, so every hidden girl said `Meet her in the mine to unlock this card.` even when her real hint was `Wellmouth street`, `Wellmouth plaza`, `Cutting House bench` or `Great Tree route`. The detail hint also did not match the face hint. Fix: retire `CardArt.LOCKED_PAGE` and set `sentence.Text = lockedZone`, using the same control-character cleaning and `?` fallback as the face card, so the face card and locked detail show the same zone hint text and nothing more.
2. **`Complete` could show before all 43 were met.** `countLabel:SetAttribute("Complete", visibleTotal > 0 and visibleMet == visibleTotal)` only checked the visible filter. A filtered subset such as one met girl with a one-girl tier/family filter showed Complete at `1 / 43 met`. Fix: require the full roster too: `total > 0 and metCount == total and visibleTotal > 0 and visibleMet == visibleTotal`. It stays false on a filtered empty tab and before all 43 are met, and shows on a fully-met filter only after all 43 are met.
3. **Zone hint map audit.** All 43 BETA roster rows use one of the six built zone keys (`street`, `plaza`, `cutting`, `cave`, `deep`, `tree`) and each name matches `projects/hidden-gems/Shared/Roster.luau` exactly: `Wellmouth street`, `Wellmouth plaza`, `Cutting House bench`, `mine mouth`, `bottom of the mine`, `Great Tree route`. No typo, missing zone or wrong-place roster hint was found, so no roster data changed; the wrong-place text was the old locked-page placeholder fixed above. The face/veil still shows the map zone name; longest hint `Cutting House bench` is about 119 px in the 132 px veil at 14 px, with PAPER on the 0.35 veil at 4.5:1 or better over white, paper, stone and ink art.
4. **Locked detail leak check.** The not-met branch uses only `g.zoneName`; heading `NOT MET`, pill `LOCKED`, sentence = zone hint, facts `HIDDEN`, bond line `LV ? - BOND ?%`, zero bond fill, then returns before heritage. Detail title is `CARD - NOT MET`. No hidden name, ability, role, family, rarity, bond or heritage appears.
5. **First-run state.** Server `blank()` and `saved()` keep starter `mica` met by design: a brand-new live profile starts at `1 / 43 met`, Mica unlocked, the other 42 veiled and redacted. Tier tabs keep full-roster totals `2/4/7/12/18`; family tabs keep `Ember 8, Tide 8, Verdant 8, Gale 7, Umbra 5, Radiant 7`; the visible count and tier owned/total follow the active filter.
6. **Stale pass 51 pins refreshed.** Pass 51 pinned the old locked-page prefix on eight tests (`round01`, `round06`, `round10`, `round13`, `round14`, `round15`, `round19`, `round20`). They now expect `sentence.Text = lockedZone`, the new `Complete` expression, and no `CardArt.LOCKED_PAGE`; no assertion was weakened.

## Checks

- Clean base `943c86477`: `Ran 20 tests in 0.013s` `FAILED (failures=20)` (`captures/card-audit-pass52/fail-first.log`).
- Focused pass 52 after fix: `Ran 20 tests in 0.009s` `OK` (`captures/card-audit-pass52/focused.log`).
- Card suite after fix: `Ran 1178 tests in 0.380s` `OK (skipped=34)` (`captures/card-audit-pass52/card-suite.log`).
- Count mirror: `9389` Python tests after check (9369 before pass 52 + 20 new); `9469` Python tests final on the merged tree after origin map pass 50, NPC pass 50, pickaxe feel pass 87 and pickaxe feel pass 88 tests (origin/main `3d8dc0a80` merged in `fda924b6b`, then origin/main `6911263e9` merged in `80ebc17e3`). Focused 20 OK and card suite 1178 OK (skipped=34) reconfirmed on the final merged tree.
- BETA and map copies byte-identical: `CardArt.luau`, `GirlCardsClient.luau`. `GirlCompanions.luau`, `GirlCards.luau`, card art and server files untouched.
- No tween, gold, new purple, rainbow, glow or halo; BuilderSans only; one `TextScaled = true` in CardArt; stone 186,176,158 and ink 23,19,16 kept; no banned `Color3.fromRGB(186, 146, 84)`; no `UITextSizeConstraint`.
- `python3 scripts/proof_ledger.py --check`: clean after rows added.
- `python3 scripts/queue_check.py`: `QUEUE OK`.
- Heading via `scripts/post_heading.py`, UTC timestamp changed to Central-time `FROM: BUCK` on `BOARD-BUFFY.md`; heading and count tests pass.
- Origin/main `3d8dc0a80` merged keeping both sides in `fda924b6b`, then origin/main `6911263e9` merged keeping both sides in `80ebc17e3`; final count mirror 9469 on merged tree; focused 20 OK and card suite 1178 OK (skipped=34) on final merged tree.
- 0 Studio Play frames, no Studio writes, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, movement and the mine untouched.

## Owner Studio Play checks on TahaLaptop

1. On a fresh live profile: confirm the collection reads `1 / 43 met`, Mica is unlocked, and every other card shows NOT MET with the map zone name on the veil. Tap a not-met card on each route: the locked detail should show `CARD - NOT MET`, `NOT MET`, `LOCKED`, the same zone name as the face, `HIDDEN`, and `LV ? - BOND ?%`, with no hidden name, ability, stats or heritage.
2. On a saved profile with only some girls met: open tier and family filters. Confirm tab totals stay `2/4/7/12/18` and `8/8/8/7/5/7`, the count follows the filter, and a completely empty filter (for example Prism + Ember) never shows the Complete attribute.
3. With a filter containing one met girl while the other 42 are still locked (for example Prism + Umbra with only Sable met): confirm Complete stays off. Only after all 43 are met should Complete show, including on a fully-met non-empty filter.
4. Check the not-met veil hint is readable at 320 px width on the four longest names (`Wellmouth street`, `Wellmouth plaza`, `Cutting House bench`, `bottom of the mine`, `Great Tree route`).
