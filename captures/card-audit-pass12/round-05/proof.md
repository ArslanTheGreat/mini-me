# Card look pass 12 round 05 - page title fixed 16 px

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the girl name on the description page was TextScaled, so a long name shrank below the body size floor
- **Fix:** the description page heading now holds a fixed 16 px BuilderSansExtraBold and keeps its safe name fallbacks
- **Test:** `scripts/test/test_card_pass12_round05.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
