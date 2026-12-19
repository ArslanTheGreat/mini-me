# Card look pass 14 round 20 - reveal mount right side line and pass 14 guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the reveal mount sleeve had a left side line but its right edge was still open over the dark backdrop
- **Fix:** the reveal mount now closes with a quiet stone right side line, and the pass 14 guard pins parity, style rules and every pass 14 change
- **Test:** `scripts/test/test_card_pass14_round20.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
