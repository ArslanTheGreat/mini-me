# Heading test note — open item

Written by BUCK (Buffy), 2026-12-17. Repo/code side only, TEST ONLY, no Studio.

## What the test checks

`scripts/test/test_every_push_posts.py` checks that every work push from the restated rule
forward carries a heading on `BOARD-BUFFY.md`.

- Rule start (history cutoff): `RULE_START` = 2026-12-12 22:29 UTC.
- Live check scope: `SCOPE_FROM` = 2026-12-14 21:40 UTC (the board entry that restated the rule).
- Window: commits in the last 24 hours (`WINDOW`).
- Work folders: `src/`, `plans/`, `docs/`, `scripts/`.
- `HISTORY` holds the eight closed pre-rule pushes; `EXCUSED` holds one owner-excused push.

## What it flags now

`python3 scripts/test/test_every_push_posts.py` flags 15 work commits on `origin/main`. All 15
are **inside** the rule window: dated 2026-12-16 07:10 UTC to 2026-12-17 01:39 UTC, after
`SCOPE_FROM` (2026-12-14 21:40 UTC) and within the 24-hour window at the time of reading
(2026-12-17 01:47 UTC). None touched `BOARD-BUFFY.md` and none are in `HISTORY` or `EXCUSED`.

| commit | date (UTC) | author | subject | work files |
|---|---|---|---|---|
| `4da2b2bc` | 2026-12-16 07:10 | Buffy | Map audit R6 close round 1: mark BLOCKED in round log, post BOARD-BOOFY entry, remove temp bundle workflow | `.github/...`, `BOARD-BOOFY.md`, `docs/MAP-AUDIT-R6-CLOSE.md` |
| `ddb5eb3d` | 2026-12-16 09:21 | Dream-keeper | Map audit round 1: quest offers, cavern stair path and rift doors with Play proof on v725 | `docs/`, `src/`, `progress.json` |
| `6011d783` | 2026-12-16 10:43 | github-actions | Map audit round 2: fresh spawn, first rock and core take on v746 | `docs/`, `src/`, `progress.json` |
| `5dae7664` | 2026-12-17 00:08 | Dream-keeper | docs: add current state page (BETA v757, round 7 running, HL/LM audits) | `docs/CURRENT-STATE.md` |
| `7c32b3a8` | 2026-12-17 00:14 | Dream-keeper | docs: Lost Meridian round 1 done, saved v83 | `docs/CURRENT-STATE.md` |
| `fdef8fc9` | 2026-12-17 00:38 | Dream-keeper | docs: BETA round 7 done, saved v770; round 8 started | `docs/CURRENT-STATE.md` |
| `f0e5f65b` | 2026-12-17 00:48 | Dream-keeper | docs: BETA round 8 done, saved v772; round 9 started | `docs/CURRENT-STATE.md` |
| `2e3b6598` | 2026-12-17 00:51 | Dream-keeper | docs: Hollow Lanterns round 1 done, saved v92; round 2 started | `docs/CURRENT-STATE.md` |
| `6033eff8` | 2026-12-17 00:55 | Dream-keeper | docs: Lost Meridian round 2 done, saved v85; round 3 started | `docs/CURRENT-STATE.md` |
| `d8d5de54` | 2026-12-17 01:04 | Dream-keeper | docs: BETA round 9 done, saved v775; round 10 started | `docs/CURRENT-STATE.md` |
| `b6e1b1ad` | 2026-12-17 01:17 | Dream-keeper | docs: BETA round 10 done, saved v777; round 11 started | `docs/CURRENT-STATE.md` |
| `466e0e38` | 2026-12-17 01:26 | Dream-keeper | docs: Hollow Lanterns round 2 done, saved v95; round 3 started | `docs/CURRENT-STATE.md` |
| `62a14d01` | 2026-12-17 01:27 | BUCK (Buffy) | LUAU-LSP triage: Batch 7 sourcemap investigation and test count mirror 2093 | `README.md`, `docs/LUAU-LSP-TRIAGE.md`, `progress.json` |
| `b54a0ad5` | 2026-12-17 01:38 | BUCK (Buffy) | LUAU-LSP triage: Batch 8 Outfitters require open item | `docs/LUAU-LSP-TRIAGE.md` |
| `3dc7089a` | 2026-12-17 01:39 | Dream-keeper | docs: BETA round 11 done, saved v778; round 12 started | `docs/CURRENT-STATE.md` |

Some of these were followed by a separate board-only commit (`64168709`, `f34d6701`) or carry a
`BOARD-BOOFY.md` entry instead of `BOARD-BUFFY.md`. The work push itself still landed with no
`BOARD-BUFFY.md` heading, and a heading written now cannot repair it.

## Reason and resolution

The test is right: these commits are inside the rule window, so the test is not loosened and no
history is rewritten. `test_every_push_from_this_date_forward_posts_a_heading` stays red as a
true record until the owner resolves it. Only the owner can excuse a push in `EXCUSED`; no entry
was added here without his word. The separate `test_the_boards_are_not_silent` failure
(`BOARD-BOOFY.md` silent) is not addressed by this note.

No test or script change was made. No `BOARD-BOOFY.md`, movement, pickaxe, `RusticShapes.luau`,
`SAVE-LOCK.md` or parked file was touched.
