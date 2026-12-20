# Card Audit Pass 77 captures

TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Scratch work only under `/tmp`.

- `fail-first.log`: 20 fail-first rounds before the pass 77 changes.
- `dry-run.log`: default dry run on a perfect 43-file folder, 86 WOULD COPY lines (BETA and map), nothing written.
- `apply.log`: `--apply` on a `/tmp` destination pair, all 43 files in both folders, post-check OK.
- `conflict.log`: different existing destination file refused without `--force`, nothing written.
- `rollback.log`: simulated failure after 5 replacements rolls back all files and removes staging folders.
- `runtime-proof.log`: `/tmp/card-art-pass77-clone` install then real `CardArt.hasPicture`/`watchPicture` picture ready, remove `mica.jpg`, drawn fallback returns, plus actual Luau 0.751 run of the BETA CardArt source.
- `status.log`: `card_lane_status.py` output with the `ART FILES:` line.
- `focused.log`: focused pass 77 20 OK.
- `card-suite.log`: card suite run.
- `proof-ledger.log`, `queue.log`, `mirror-heading.log`: close-out checks.
- `merge-heading.log`: Central-time FROM: BUCK close-out heading.
- Fresh origin `259470e5d` merged keeping both sides in `140f90a35`; merged count mirror 11118.
