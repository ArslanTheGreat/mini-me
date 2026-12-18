# Card look pass 13 round 18 - reveal mount top highlight line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the reveal mount sleeve was a flat dark box with no top bevel line to match the edge mount
- **Fix:** the reveal mount now gets the same quiet stone top highlight line as the edge mount
- **Test:** `scripts/test/test_card_pass13_round18.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
