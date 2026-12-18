# REPO CLEANUP (repo side, BUCK, TEST ONLY)

Date: 2026-12-18 (Central). Base: origin/main `d12bc8dac`.

## Measured first (tracked files on main)

- `captures/`: 5952 tracked files, 231,791,068 bytes (about 221 MB) across 165 folders.
- `projects/`: 2125 tracked files, 477,436,052 bytes (about 455 MB).
  - `projects/hidden-gems/assets`: 840 files, 247,645,969 B.
  - `projects/hidden-gems-beta/captures`: 576 files, 172,240,695 B.
  - `projects/hidden-gems/captures`: 111 files, 35,274,547 B.
  - `projects/hidden-gems-beta/extracted`: 46 files, 6,767,532 B.
  - Largest files: pickaxe bakes and `.glb`/`.blend` assets (up to 6.8 MB each),
    `projects/hidden-gems/captures/playtest/reveal.mp4` (6,745,258 B),
    `projects/hidden-gems-beta/extracted/village/village-datamodel.json` (5,028,358 B),
    `projects/hidden-gems/build/Hidden Gems.rbxlx` (1,608,051 B),
    `projects/hidden-gems/progress.json` (2,055,697 B).

## Removed

Batch 1, commit titled "Cleanup batch 1" (99 files, 44,553,037 bytes, about 42.5 MB):

- `captures/check-2026-12-13` (1 file, 252,981 B)
- `captures/idle-2026-12-14` (4 files, 1,942,071 B)
- `captures/levers-2026-12-13` (6 files, 2,392,814 B)
- `captures/p123` (5 files, 1,704,602 B)
- `captures/p176` (1 file, 597,328 B)
- `captures/run-2026-12-13` (42 files, 19,424,820 B)
- `captures/walk-2026-12-13` (40 files, 18,238,421 B)

Batch 2, commit titled "Cleanup batch 2" (43 files, 17,012,306 bytes, about 16.2 MB):

- `projects/hidden-gems-beta/captures/pass41` (9 files, 4,477,349 B)
- `projects/hidden-gems-beta/captures/pass42` (8 files, 2,921,042 B)
- `projects/hidden-gems-beta/captures/pass44` (16 files, 6,959,051 B)
- `projects/hidden-gems-beta/captures/pass45` (10 files, 2,654,864 B)

Total removed: **142 files, 61,565,343 bytes (about 58.7 MB)**.

Why safe: no folder name, file path or file base name appears in docs, plans, scripts,
tests, proof ledger rows or boards (checked with `grep` across the repo before each batch;
removed with `git rm`).

## Kept, and why

- `captures/` folders named in docs, tests or plans: `p135` (`tools/blender/silhouette_sheet.py`),
  `p138` (`plans/QUEUE-STUDIO.md`), `p174`, `p175`, `p177` (`scripts/test/test_capture_pictures.py`
  `IGNORE` set), `p131`/`p132`/`p133`/`p136` (named by sibling pass docs `captures/p132/FALL-TEST.md`,
  `p133/SLAB.md`, `p137/MAP-LIGHT.md`), plus every other folder matched by a reference.
- Recent active audit proof folders kept as another lane's proof: `captures/movement-audit-pass45`,
  `captures/npc-audit-pass19`, `captures/pickaxe-audit-pass45`, `captures/world-audit-pass16`
  (1-3 KB each, current or recent lane work).
- `projects/hidden-gems-beta/captures/{pass47,pass48,pass49,pass51,pass52,pass53,cast,p58,p59,p74,pass43}`
  and `p33`: named in `projects/hidden-gems-beta/RESUME.md` or beta tools (`livecast.py`,
  `castshots.py`, `worldshots.py`) or `docs/SAVE-ACKS.md` / map-audit docs.
- `projects/hidden-gems/captures/crown-isle`: named in `projects/hidden-gems/progress.json`.
- `projects/hidden-gems/captures/pass3-README.md`: pass 3 pass doc (2 KB).
- `projects/hidden-gems-beta/captures/pass54-shards-hud.png.jpg` and `pass33/survey-edge.md`:
  lone root / tiny pass notes, left in place (when in doubt, keep it).
- `projects/hidden-gems-beta/extracted/`: generated datamodel JSON and village scripts are named
  by `docs/ore-grades.md`, `scripts/test/test_node_reconciliation.py` and `RESUME.md`.
- `projects/hidden-gems/build/Hidden Gems.rbxlx`, `projects/hidden-gems/progress.json` and the
  pickaxe assets: named by docs/tests/build.
- No source file, doc, test, pin file, Boofy read-only file, protected `Pickaxe.luau`, `.env`,
  `SAVE-LOCK.md` or board entry was touched.

## Checks (real)

- `python3 scripts/proof_ledger.py --check` -> `PLAY FRAME: 0 rows; PC ONLY: 4 rows; TEST ONLY: 3116 rows`,
  exit 0 (after batch 1 and after batch 2).
- `python3 scripts/queue_check.py` -> `queues: 4, all with DONE, NOW and NEXT, none idle` / `QUEUE OK`,
  exit 0 (after batch 1 and after batch 2).
- `python3 -m unittest discover -s scripts/test -t . -p 'test_*capture*.py'` ->
  `Ran 31 tests ... OK (skipped=5)` (after batch 2).
- `python3 -m unittest discover -s scripts/test -t . -p 'test_*proof*.py'` ->
  `Ran 5 tests ... OK` (after batch 2).
- `test_card_look_redesign.py` -> `Ran 13 tests ... OK (skipped=8)` (after batch 2).
- After batch 1: capture tests `Ran 5 tests ... OK`, proof tests `Ran 5 tests ... OK`.

No Studio, no Play, no save, no publish. TEST ONLY.
