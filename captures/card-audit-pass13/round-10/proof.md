# Card look pass 13 round 10 - selected family filter bold

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** every family filter used the same regular weight, so the selected filter was only marked by its thin stroke at 320 px
- **Fix:** the selected family filter now reads bold while the others stay regular
- **Test:** `scripts/test/test_card_pass13_round10.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
