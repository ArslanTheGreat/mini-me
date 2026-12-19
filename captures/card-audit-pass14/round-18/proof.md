# Card look pass 14 round 18 - card back drop corner marks

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the card back drop had top and base rules but plain corners, so the outer shadow frame read flat at 320 px
- **Fix:** the card back drop now gets four quiet static stone corner marks to bolden the back frame
- **Test:** `scripts/test/test_card_pass14_round18.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
