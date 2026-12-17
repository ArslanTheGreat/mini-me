# Floating-cards pass 6 - billboard readability, frame depth, rank clarity, phone widths and edge cases (TEST ONLY)

Pass 6 follows pass 5 on the floating-cards lane. Every round starts from current main, writes a failing focused test first, applies a real fix, passes the focused test, records proof here and a ledger row, adds a `FROM: BUCK` heading in Central time, commits, merges `origin/main` and pushes.

Rules kept: v794 baseline, R6 only, joint `C0` only, never `Right Shoulder.Transform`, no R15, `SAVE-LOCK.md` untouched, Boofy's 13 read-only files untouched, no other lane file touched, no save and no publish. Static polish rules kept: no tween, no animated finish, no gold or purple frame, one 8 px frame shape, one `TextScaled = true` in CardArt, BuilderSans fonts only, neutral stone colours. All rounds TEST ONLY, 0 Studio Play frames.

## Round 1 - billboard back drop edge

- **Fault / gap:** the soft dark `Back drop` had no rim, so its edge was fuzzy against bright sky and pale stone.
- **Fix:** added a neutral `Back drop edge` UIStroke (RGB 110, 103, 92, 1 px, 0.7 transparency) on `backDrop` after its corner and before `Card back`.
- **Test:** `scripts/test/test_card_pass6_round01.py` failed first, then passed; test_card_pass5_round01, test_card_pass4_round07 green; BETA and map copies identical.
- **Proof:** TEST ONLY, 0 Studio Play frames.

<!-- NEXT-ROUND -->
