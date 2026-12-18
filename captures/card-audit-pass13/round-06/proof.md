# Card look pass 13 round 06 - card face title cap

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the old title start tick at x = 6 sits behind the rank band that spans x = 6..9, so the card face title bar had no visible left cap
- **Fix:** the card face title bar now gets a quiet stone cap just right of the rank band
- **Test:** `scripts/test/test_card_pass13_round06.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
