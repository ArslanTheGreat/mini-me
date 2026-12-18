# Card look pass 13 round 15 - binder count and hint dark text strokes

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the binder count and hint sat as plain stone text over the page band with no dark edge, so they thinned out at 320 px
- **Fix:** binder count and hint now carry the same dark detail-title stroke at 0.5 transparency
- **Test:** `scripts/test/test_card_pass13_round15.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
