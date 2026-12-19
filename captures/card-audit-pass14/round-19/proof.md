# Card look pass 14 round 19 - card back outer frame corner marks

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the card back outer edge had a rim stroke but no corner caps, so the outer frame read thinner than the inset frame at 320 px
- **Fix:** the card back outer frame now gets four quiet static stone corner caps to match the card face frame
- **Test:** `scripts/test/test_card_pass14_round19.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
