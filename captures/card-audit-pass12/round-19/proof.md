# Card look pass 12 round 19 - back shadow top line

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the floating card shadow had a base line but no top line, so the shadow read flat at its upper edge
- **Fix:** the card shadow now has a quiet 1 px neutral stone top line at 0.08
- **Test:** `scripts/test/test_card_pass12_round19.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
