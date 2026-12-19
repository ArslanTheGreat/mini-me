# Card look pass 13 round 02 - page pill text fixed 12 px

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the ability pill name on the description page was TextScaled and could shrink below the 12 px floor at 320 px
- **Fix:** the page ability pill name now holds a fixed 12 px BuilderSansBold in its pill
- **Test:** `scripts/test/test_card_pass13_round02.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
