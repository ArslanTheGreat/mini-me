# Card look pass 13 round 13 - reveal card mount sleeve

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the big reveal card grew bare over the dark backdrop with no mount sleeve
- **Fix:** the reveal card now sits in a quiet dark stone mount sleeve that grows with it and clamps with the card
- **Test:** `scripts/test/test_card_pass13_round13.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
