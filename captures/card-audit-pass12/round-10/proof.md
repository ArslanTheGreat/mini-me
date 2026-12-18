# Card look pass 12 round 10 - detail title wraps two lines

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the detail header title was a single 16 px line with TextTruncate AtEnd, so a long CARD - name was cut
- **Fix:** the detail header title now takes two wrapped lines in a 27 px box above the header rule
- **Test:** `scripts/test/test_card_pass12_round10.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
