# Card look pass 13 round 08 - page title bar end cap

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the page title bar right edge had no cap, so the bar looked open at 320 px
- **Fix:** the page title bar now closes with a quiet dark end cap matching the bar base ink
- **Test:** `scripts/test/test_card_pass13_round08.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
