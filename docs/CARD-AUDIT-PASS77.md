# Card Audit Pass 77 — one-command art install, runtime proof, map copy and commands

Base: `38d015933` (Card Audit Pass 76). Artifact commit `a04051403`. Lane: CardArt, GirlCardsClient, GirlCompanions, GirlCards, FindTruth, FindGround, Roster and their lane tests and docs. TEST ONLY: 0 Studio Play frames, no Studio writes, no save, no publish. No player source behaviour changed for live play. Boofy's 13 read-only HUD files, Pickaxe.luau, Tools.luau, PickaxeJuice.luau, card art, Gemkin data, movement and mine are untouched. No real art file was added under `assets/card-art` in the repo.

## Target 1 — install script with checked folder, dry run, explicit apply and all-or-none copy

Added `scripts/test/card_art_install.py`.

- It runs the same check first: `card_art_install` calls `scripts/test/card_art_check.py` on the folder and stops with `CARD ART INSTALL: FAIL - source folder did not pass the check; nothing written` when any check line fails.
- Dry run is the default. It prints `DRY RUN - no files written`, one exact `WOULD COPY <src> -> <dest>` line for each missing file, `WOULD OVERWRITE <src> -> <dest>` only with `--force`, or `SAME <dest>` for an identical file. It ends with `CARD ART INSTALL: DRY RUN OK - ...`.
- `--apply` copies all 43 files into both real folders and prints `COPY`, `OVERWRITE` or `SAME` lines.
- A different existing destination file is a `CONFLICT` unless `--force` is given. Without `--force` it prints `CARD ART INSTALL: FAIL - ... conflict(s); nothing written` and exits 1 before any copy.
- After apply it re-runs the checker on both art folders (`POST-CHECK BETA`, `POST-CHECK map`) and ends with `CARD ART INSTALL: OK - 43/43 files landed in both folders ... post-check OK` and exit 0.
- All-or-none: files are staged first, every changed target is snapshotted, and `os.replace` commits them in a try block. Rollback restores every changed file on any failure. A conflict, a copy error, or a failed post-check triggers rollback of every file changed in this run: existing files get their old bytes back and new files are removed. The summary says `nothing written (rolled back all changes)`. Staging folders `.card-art-install-*` are removed in all paths.

Exact commands, check then install then verify:

1. Check: `python3 scripts/test/card_art_check.py <folder>`
2. Dry run: `python3 scripts/test/card_art_install.py <folder>`
3. Install: `python3 scripts/test/card_art_install.py <folder> --apply` (add `--force` only to overwrite a different existing file)
4. Verify: `python3 scripts/test/card_lane_status.py` and `python3 scripts/test/card_art_check.py projects/hidden-gems-beta/assets/card-art`

Scratch proof in `/tmp` only: `captures/card-audit-pass77/dry-run.log` (86 WOULD COPY lines, no writes), `apply.log` (all 43 in both folders, post-check OK), `conflict.log` (differs refused, nothing written), `rollback.log` (failure after 5 replacements rolls back all files and leaves no staging folder).

## Target 2 — runtime proof on a scratch clone in /tmp

Added `scripts/test/card_art_runtime_proof.py`. CardArt in both byte-identical copies now has `CardArt.artFileExists = nil` and checks it inside `CardArt.hasPicture` and `CardArt.watchPicture`: when a host wires the check, a missing installed file returns false from `hasPicture` (drawn fallback) and `watchPicture` hides the picture with `LoadState=fallback` before `pending`; when present, `hasPicture` is true, `artMode` is `picture`, and `watchPicture` reaches `LoadState=ready`. Live play leaves the hook nil, so existing uploaded ids behave as before. The map and BETA copies are byte-identical.

Proof on scratch clone `/tmp/card-art-pass77-clone` (full repo clone, no repo files changed): installed all 43 real 132 x 200 JPEGs with the install script into both scratch project folders, including `mica.jpg` (132 x 200, real JPEG), then ran `card_art_runtime_proof.py --scratch /tmp/card-art-pass77-clone`.

- With `mica.jpg` installed: `hasPicture=true`, `artMode=picture`, image `rbxassetid://90345925998487`, asset path `assets/card-art/mica.jpg`, `watchPicture` -> `LoadState=ready`, `Visible=true`, `ImageTransparency=0`.
- Removed `mica.jpg` from the scratch clone only: `hasPicture=false`, `artMode=drawn`, `watchPicture` -> `LoadState=fallback`, `Visible=false`, `ImageTransparency=1`; the drawn portrait and full title remain.
- The same run executed the real CardArt.luau `CardArt.hasPicture` and `CardArt.watchPicture` under Luau 0.751 with a headless Roblox API shim on BETA source and printed the same picture-ready then drawn-fallback result (`captures/card-audit-pass77/runtime-proof.log`).

## Target 3 — map copy answer and proof with real paths

The map project needs its own copy of the art at `projects/hidden-gems/assets/card-art/`. It does not read the BETA folder.

Proof with real paths:
- `projects/hidden-gems-beta` and `projects/hidden-gems` are separate project roots, each with its own `default.project.json`; neither project config mounts the other project folder.
- `projects/hidden-gems-beta/src/shared/Roster.luau` and `projects/hidden-gems/Shared/Roster.luau` both set `Roster.ART_DIR = "assets/card-art"`, so the map copy resolves `projects/hidden-gems/assets/card-art/<id>.jpg` relative to its own root, while BETA resolves `projects/hidden-gems-beta/assets/card-art/<id>.jpg`.
- Before this pass, `projects/hidden-gems/assets/card-art` did not exist; the repo still holds no real art file. The installer default destinations are both `projects/hidden-gems-beta/assets/card-art/` and `projects/hidden-gems/assets/card-art/`, and it plans, commits, re-checks and rolls back both folders together (43 + 43 = 86 files). Dry-run log shows both target paths for `mica.jpg`; apply log in scratch clone lands 43 in each.

## Target 4 — exact commands in handoff and current docs, lane status art line

`docs/BUCK-HANDOFF.md` and `docs/CURRENT-STATE.md` now start with the Pass 77 block holding the exact commands in order: check, then dry run, then install with `--apply`, then verify, and both folder paths. `docs/CARD-ART-CONTRACT.md` also names both folders and the check/dry-run/install commands.

`python3 scripts/test/card_lane_status.py` now prints one line after the art contract line:

- `ART FILES: 0/43 in BETA, 0/43 in map - 43 art files NOT present yet` while the 43 files are not installed;
- `ART FILES: 43/43 in BETA, 43/43 in map - 43 art files present` when all 43 files are present in both folders.

## Checks

- 20 fail-first passes failed first (`captures/card-audit-pass77/fail-first.log`: `Ran 20 tests FAILED (failures=19, errors=1)` because the installer, hook, status line, docs and captures did not exist yet), then focused 20 OK (`captures/card-audit-pass77/focused.log`).
- Full card suite: `captures/card-audit-pass77/card-suite.log`.
- Proof ledger `--check`: clean; `queue_check.py`: `QUEUE OK`; count mirror updated for the 20 new tests.
- Captures, 20 TEST ONLY ledger rows, queue, handoff, where, current, count mirror and Central-time `FROM: BUCK` heading on `BOARD-BUFFY.md` close the pass. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Outside-lane notes (reported only, not changed)

- Save.hydrate rejects non-table cards.
- HG_TalkOpen has no writer.
- HUD toast 16 against server 14; server 14 is right.

## Owner items

- Drop the finished folder anywhere and run the three commands above; dry run is safe and writes nothing.
- TahaLaptop Studio Play checks are still owed: full card lane, Great Tree route/death/travel, card page overlay and older phone checks.
- Live Roblox still uses uploaded ids in `CardArtIds.luau`; local installed files are wired through the host file check (`CardArt.artFileExists`) for preview/proof, and the 21 girls without an uploaded id still need upload ids for live play.

Fresh origin check before push: origin `259470e5d` merged keeping both sides in `140f90a35`; merged count mirror 11118 Python tests; focused pass 77 20 OK, card suite 1687 OK (skipped=34), proof ledger clean, QUEUE OK, status CARD LANE STATUS: OK.
