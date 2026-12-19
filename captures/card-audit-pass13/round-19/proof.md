# Card look pass 13 round 19 - card back inset corner marks

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the card back inset had a foot rule and spine but the four corners of the inset frame were plain, so the back read flat at 320 px
- **Fix:** the card back inset now gets four quiet static stone corner brackets like a printed card back
- **Test:** `scripts/test/test_card_pass13_round19.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
