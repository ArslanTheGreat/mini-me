# Card look pass 14 round 13 - binder scroll area stone rim

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the binder scroll area was a flat dark rectangle with no rim, so the card grid did not read as a framed panel at 320 px
- **Fix:** the binder scroll area now has a quiet neutral stone rim that frames the card grid
- **Test:** `scripts/test/test_card_pass14_round13.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
