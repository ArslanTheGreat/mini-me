# Card look pass 13 round 07 - page title bar start cap

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the description page title bar spans 0.06 to 0.94 but had no end caps, unlike the card face title bar
- **Fix:** the page title bar now gets a quiet stone start cap
- **Test:** `scripts/test/test_card_pass13_round07.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
