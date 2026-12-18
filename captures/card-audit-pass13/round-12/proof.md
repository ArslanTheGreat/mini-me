# Card look pass 13 round 12 - party edge card mount sleeve

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** party edge cards floated bare on the page, unlike the binder cards that sit in a mount sleeve
- **Fix:** each party edge card now sits in the same quiet dark stone mount sleeve as binder cards
- **Test:** `scripts/test/test_card_pass13_round12.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
