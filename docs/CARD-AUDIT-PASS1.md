# CARD-AUDIT-PASS1 - floating cards wider (Yu-Gi-Oh! / Pokemon layout), Pass 1

Pass 1 of the floating-cards lane, starting from the restored v794 baseline (`cdca180f`).
Master's words of 17 Dec 2026: "the floating cards need an update. Make them wider and more
like Yu-Gi-Oh or Pokemon cards, and make them look nice."

- **Proof level:** TEST ONLY. **0 Studio Play frames** in this pass. No save, no publish.
  `SAVE-LOCK.md` untouched. Boofy's 13 read-only files and the 5 protected R6 files untouched.
- **Method:** 20 fresh rounds. Each round writes a failing test first, makes a real fix,
  runs the focused test to green, records the round here, adds a `docs/PROOF-LEDGER.md` row,
  posts a `FROM: BUCK` `claim holds;` heading in Central time, and pushes to `main`.
- **Design start:** `CardArt` face 72 x 130 (0.554) becomes 96 x 140 (0.686, the Yu-Gi-Oh!
  ratio and close to Pokemon 0.716). Portrait art, the 22 uploaded picture ids and the
  fallback face stay unchanged. The long-form numbers are in `docs/CARD-UI-SPEC.md` section 13.

## Round 1 - fresh research with sources and rarity shine

- **Fault / gap:** the old research page was written for the thin 72 x 130 card and did not
  record rarity shine or the 96 x 140 target.
- **Fix:** rewrote `docs/CARD-LOOK-RESEARCH.md` from current guides read on 2026-12-17
  (Zukan, TCG Protectors 7 Oct 2026, MyDex 9 Oct 2026, GetCardex, UltraBall, TurnZero,
  Yugipedia Rarity/Ultimate Rare/Secret Rare, CollectorDream 29 Oct 2026, rip.fan 11 Oct 2026,
  Misprint.com, RbxUiStudio, Playqub). Records frame, art window, title bar, text box, stats
  and rarity shine for both games, the no-gold/no-rainbow/no-halo card rules, and the
  96 x 140 mapping.
- **Test:** `scripts/test/test_card_pass1_round01.py` (3 tests) failed first on the old page,
  then passed.
- **Proof:** TEST ONLY, 0 Studio Play frames.

<!-- NEXT-ROUND -->
