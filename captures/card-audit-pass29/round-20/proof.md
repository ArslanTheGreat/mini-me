# Card look pass 29 round 20 - Print blank fallback guard

**Status: TEST ONLY. 0 Studio Play frames.** No save, no publish. `SAVE-LOCK.md` read only.

- **Fault / gap:** When a card id was whitespace-only or control-only, the announce log printed a blank id between [Cards] and ready.
- **Fix:** Guard printId after control cleanup: when the cleaned id has no visible character, set it to ?, so the Output line stays readable; the chip fallback is unchanged. Fix commit `b4a5de6dd`.
- **Before vs after:** synthetic SVG mockups, NOT Studio Play frames. [before-card.svg](before-card.svg) -> [after-card.svg](after-card.svg) drawn at 320 x 568.
- **Test:** `scripts/test/test_card_pass29_round20.py` failed first on the old source, then passed after the fix. BETA and map copies byte-identical (`cmp` clean).
- **Scope:** card look files only; Boofy's 13 read-only files, map, movement, pickaxe, HUD, lighting and NPC files untouched; mine off limits untouched; art left alone; no tween; BuilderSans only; neutral stone colours; subtle rank cues only; one 8 px frame shape; one `TextScaled = true` in CardArt; companion shown by default with B.
