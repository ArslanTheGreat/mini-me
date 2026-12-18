# Card look pass 14 round 02 - card face ability line dark stroke

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the ability name on the card face was plain paper text on the dark text box and could thin out at 320 px
- **Fix:** the card face ability line now carries a dark title ink stroke to stay crisp at 320 px
- **Test:** `scripts/test/test_card_pass14_round02.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
