# Card look pass 13 round 17 - edge mount bottom base line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the edge mount sleeve had a top highlight but no bottom base rule, so its lower edge read as an open dark block
- **Fix:** each party edge mount now closes with a quiet dark base line matching the card detail bevel
- **Test:** `scripts/test/test_card_pass13_round17.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
