# Card audit pass 49 - 20 fresh fail-first phone-readability rounds (TEST ONLY)

Pass 49 follows card audit pass 48 (`cd4138b71`, fix/tests `e4b8642a4`) and keeps earlier passes intact. Main was checked at `cd4138b71`; no pass 49 artifacts existed. Twenty fresh fail-first rounds measure the card face and detail page from the source sizes at 320-430 px width, check contrast pairs, growing numbers, rank badge legibility and long single words. Fix/tests commit follows; close-out commit follows.

## Faults found and fixed

1. **Face and detail labels were below a phone-readable size.** `CardArt.LINE_SIZE` was 12 design px. On the 320 px phone grid the 142 px cell scales the 132 px card by 1.0758, so 12 px text rendered at 12.91 px; the old double-letter rank fallback rendered at 10.76 px. Every detail page label was a fixed 12 px. Fix: `LINE_SIZE = 14`; face labels render at 15.06 px at 320 and 20.89 px at 430; detail labels render at 14 px on fixed-size text boxes. The 13 px minimum face name renders at 13.98 px at 320 and 19.40 px at 430.
2. **Face rows were too short for 14 px text.** Rarity, ability and stats rows were 13 px tall inside the 128 x 84 DATA window, and rarity was only 62 px wide (LUSTROUS is 65.3 px at 14 px). Fix: rebalance inside DATA within the pass 43 row limits: rarity `x=10, y=35, w=84, h=15`; ability `x=10, y=52, w=108, h=15`; stats `x=10, y=67, w=108, h=15`; rule stays `y=51, h=1`; name stays `y=3, h=32`; stats end at y=82 with the required 2 px bottom slack. Face fit fallback sizes `{ LINE_SIZE, 11, 10 }` were removed so labels never shrink below 14 px.
3. **The detail facts label was TextScaled and silently shrank.** The page `text()` helper sets `TextScaled = true`; `facts` never turned it off. The longest roster facts line (51 chars, `Radiant gem   -   light-bearer trade   -   Lustrous`) at 14 px is 282.9 px wide in a 219.76 px box at 320, so it shrank to about 10.9 px. Fix: `facts.TextScaled = false`, `facts.TextSize = CardArt.LINE_SIZE`, and compact the facts line to `Family  -  Role  -  Rarity` (longest is 205.2 px at 14 px, inside 219.76 px at 320).
4. **Bottom detail boxes were shorter than 14 px at 320.** At page height 280, the bond line box was 12.6 px tall and the heritage line box 12.3 px tall. Fix: bond line box `y=0.883, h=0.051` (14.28 px at 280), bond plate `y=0.882, h=0.052`; heritage plate `y=0.935, h=0.052`; heritage line `y=0.935, h=0.052` (14.56 px at 280). `descriptionMetrics` no longer drops to 13/10 px: the sentence size is always `LINE_SIZE`; the longest real ability takes 3 lines at 14 px (52.5 px) inside the 95.2 px box at 320.
5. **Weak contrast pairs.** The not-met `coverWhere` colour `140,130,120` on the 0.45 veil was 1.96:1 over the stone plate and 1.17:1 over white art; `coverTag` `196,186,172` was 3.85:1 over stone and 2.29:1 over white. The heritage line at tint `0.55` with text transparency 0.25 was 4.30:1 for the darkest trims (Elska, Lyn, Odile, Sable, Tamsin). Fix: active veil `BackgroundTransparency = 0.35`, `coverTag` and `coverWhere` use PAPER (`252,248,238`), and the old hidden `Where` label also uses PAPER; PAPER is 5.90:1 or better on the veil over white, stone, paper-skinned art and ink. Heritage tint rises to `0.72`, worst trim becomes 5.70:1. Rank letters on `TITLE_BAR_INK` are 5.42:1 (Radiant minimum) to 15.31:1 (Prism); on `RARITY_BAR_INK` 6.37:1 to 18.01:1. Facts rank colours on the facts plate are 5.23:1 (Radiant minimum) to 17+: sentence 13.83:1; bond PAPER 16+: no other weak pair.
6. **Rank badge 10 px fallback removed.** Both the active `heroRank` and the old hidden `rankBadge` had `if #rank.rank > 1 then ... TextSize = 10`. The new S/A/B/C/D letters all fit the 20 x 20 active badge at 14 px (letter width 8.7 px; badge 20 px); no label drops to 10 px.
7. **Long single words hard-cut at a character count without a width fit or marker.** Pass 48 `cutFaceChars` cut safely by UTF-8 character, but `faceNameText` cut a single long word at 20 chars regardless of the 84 px row, `faceAbilityLabel` at 18 chars for 108 px, `faceRarityLabel` at 12 chars for 84 px and `pageNameText` at 26 chars for 219 px. For example, a 20-char name at 13 px bold is about 153 px wide in an 84 px row, so the row clipped it again. Fix: new `CardArt.fitFaceText(value, limit, width, size, font)` uses `cutFaceChars`, measures with `TextService:GetTextSize`, and returns the UTF-8-safe head plus `...` only when cut, fitting 84 px (name at 13 px), 108 px (ability at 14 px), 84 px (rarity at 14 px) and 219 px (page name at 16 px; 320 px page box is 219.76 px). Real roster names/abilities/rarities all fit unchanged.

## Findings across all 43 roster rows

- Rendered size at 320 px: face labels 14 x 1.0758 = 15.06 px, face name minimum 13 x 1.0758 = 13.98 px, detail fixed labels 14 px; at 430 px face labels 20.89 px, name 19.40 px, detail fixed 14 px. No face or detail label is below 13.9 px at 320.
- Growing numbers: level is clamped 1..999 and bond 0..100. Face `LV 9 - BOND 100%` is 103.0 px at 14 px and fits 108 px; `LV 100 - BOND 100%` and `LV 999 - BOND 100%` switch to compact `L999 100%`, 57.9 px at 14 px, no clip. Four-digit inputs clamp to level 999 rather than rendering a fourth digit. Detail `LV 999 - BOND 100%` is 116.9 px at 14 px inside the 219.76 px detail line at 320. No shard count is drawn on the card face or detail page; the card input is `opts.count`/`g.level` and is clamped to 999.
- Rank: all five S/A/B/C/D letters render at 15.06 px at 320 in the 20 x 20 dark badge; each is single-character and fits 20 px at 14 px. Contrast passes 4.5:1 on both `TITLE_BAR_INK` and `RARITY_BAR_INK`.
- Long words: a single 30-char name is cut on a UTF-8 boundary with `...` to fit 84 px at 13 px; an accented 40-char single word stays valid UTF-8 and fits; a 30-char ability fits 108 px at 14 px with `...`; a 33-char detail name fits 219 px at 16 px with `...`. Detail ability sentences stay 14 px, wrap in the 95.2 px box at 320, and end with `TextTruncate.AtEnd` if an extreme string exceeds the box height.
- Both edited BETA/map `CardArt.luau` copies are byte-identical. Card art table `CardArt.ART` and card style are untouched: no tween/gold/new purple/rainbow/glow/halo, BuilderSans only, stone `186,176,158`, ink `23,19,16`, one `TextScaled = true` (the page helper), companion hides with B. Existing Radiant rank colour is unchanged.
- Stale pins refreshed for the intentional layout/size/format changes (pass 1, 2, 4, 5, 7, 8, 9, 12, 13, 17, 29, 41, 42, 43, 45-48 pins and `test_card_plate.py`); no unrelated test was weakened.

## Checks

- Failing first on clean HEAD `cd4138b71`: `Ran 20 tests in 0.008s` `FAILED (failures=20)` (`captures/card-audit-pass49/fail-first.log`).
- Focused pass 49: `Ran 20 tests in 0.008s` `OK` (`focused.log`).
- Full card suite: `Ran 1118 tests` `OK (skipped=34)` (`card-suite.log`).
- Both edited BETA/map pairs byte-identical with `cmp`: `CardArt.luau` (only card lane file changed).
- TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. Boofy's 13 read-only files, `SAVE-LOCK.md`, protected `Pickaxe.luau`, `Tools.luau`, movement and mine untouched.

## Owner Studio Play checks on TahaLaptop

1. Open the collection on a narrow phone (320-430 px) and look at a card in the grid: rarity word, ability name, level/bond line and rank letter should be clearly larger than pass 48 and should not touch or clip their rows.
2. Check the rank badge on one girl of each tier: S (Prism), A (Radiant), B (Lustrous), C (Polished), D (Rough) should be large and readable on the dark badge, with no small double-letter fallback.
3. Tap one girl: her detail page labels (name, pill, rank, ability sentence, facts line, bond line, heritage line) should all read at the same larger size. The facts line should show `Family  -  Role  -  Rarity` in one line without shrinking at 320 px.
4. Check a girl with high level/bond if one is available in a test state: level/bond text should not clip or overlap; on the detail page it should stay on one line.
5. Look at a not-met card in the collection: the `NOT MET` tag and zone name should be clearly readable on the darker veil over any card art.
6. Check a long single-word name/ability only if test data is used; it should end in `...` cleanly inside its row rather than spill out.

## Rounds
- R01: Pass 49 round 01: the card line size is raised to a phone-readable 14 px floor.
- R02: Pass 49 round 02: every face and detail label renders readable on a 320-430 px phone.
- R03: Pass 49 round 03: face rarity, ability and stat rows are rebalanced inside DATA for 14 px text.
- R04: Pass 49 round 04: the rarity row fits the widest tier word at 14 px and never shrinks below it.
- R05: Pass 49 round 05: the face stat line uses 14 px and the compact form for 3-digit level and 100% bond.
- R06: Pass 49 round 06: the rank letter keeps full size inside its 20 x 20 badge, with no 10 px fallback.
- R07: Pass 49 round 07: every rank letter contrasts on the dark badge and stays readable at 320 px.
- R08: Pass 49 round 08: the not-met location and tag use PAPER on a darker veil for strong contrast.
- R09: Pass 49 round 09: detail page text pairs keep 4.5:1 contrast and facts stops shrinking.
- R10: Pass 49 round 10: the detail facts line fits at 14 px on 320-430 px phones.
- R11: Pass 49 round 11: the bottom bond and heritage boxes are tall enough for 14 px text at 320.
- R12: Pass 49 round 12: the ability sentence stays at 14 px and wraps in its box at 320 px.
- R13: Pass 49 round 13: every detail label uses the 14 px line size and fixed, non-scaled text.
- R14: Pass 49 round 14: a single long name word is cut by UTF-8 character and width with '...' on the face.
- R15: Pass 49 round 15: a single long ability word fits the 108 px face row at 14 px with '...'.
- R16: Pass 49 round 16: a single long detail name fits the 320 px heading width with '...'.
- R17: Pass 49 round 17: an accented single long word is cut on a UTF-8 boundary and still fits.
- R18: Pass 49 round 18: 3-digit level and 4-digit count inputs never clip the face stat row.
- R19: Pass 49 round 19: 3-digit level and 100% bond fit the detail bond line at 320 px.
- R20: Pass 49 round 20: card style guard, mirror copies and one TextScaled stay intact.
