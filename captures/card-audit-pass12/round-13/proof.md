# Card look pass 12 round 13 - detail panel bevel

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the detail panel was a flat stone fill while the card and page frames had a quiet stone bevel
- **Fix:** the detail panel now gets a Detail bevel gradient matching the card frame bevel
- **Test:** `scripts/test/test_card_pass12_round13.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
