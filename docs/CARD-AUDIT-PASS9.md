# Floating-cards pass 9 - sky and stone depth, plate finish, phone edges and odd-data safety (TEST ONLY)

Pass 9 follows pass 8 on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test, records proof here and one ledger row, adds a `FROM: BUCK` heading in Central time, commits, merges `origin/main` and pushes.

Rules kept: v794 baseline, R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish. Static polish rules kept: no tween, no animated finish, no gold or purple frame, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours. All rounds TEST ONLY, 0 Studio Play frames.

## Round 1 - billboard back shadow stone edge

- **Fault / gap:** the billboard outer Back shadow had only a flat translucent fill, so against bright sky or pale stone its outer silhouette dissolved and the card lost the fixed soft edge of the layered back.
- **Fix:** add a static neutral stone UIStroke Back shadow edge 1 px on Back shadow at 0.85 transparency after the corner and before Back drop; Back shadow size, corner, Back drop, Back edge, Back rim line and Back inset stay the same.
- **Test:** `scripts/test/test_card_pass9_round01.py` failed first, then passed; focused card suite OK (skipped=31); BETA and map copies identical.
- **Proof:** Clean 7-line Back shadow edge stroke present after corner and before Back drop. TEST ONLY, 0 Studio Play frames.
