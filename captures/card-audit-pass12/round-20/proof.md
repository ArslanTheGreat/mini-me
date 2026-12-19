# Card look pass 12 round 20 - page title dark stroke and pass 12 guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault:** the binder page title had no dark stroke while the card detail title did, so the top title read thinner on phones
- **Fix:** pageTitle now has a dark text stroke matching detailTitle, and pass 12 round 20 guards parity, static polish rules, neutral stone and all 20 tests
- **Test:** `scripts/test/test_card_pass12_round20.py` failed first on the old source, then passed after the fix. BETA and map copies are byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; art left alone; no tween; BuilderSans only; neutral stone colours; one 8 px frame shape; one `TextScaled = true` in CardArt.
