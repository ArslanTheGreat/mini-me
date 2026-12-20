# Card Audit Pass 78 captures

TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. Scratch work only under `/tmp`.

- `fail-first.log`: 20 fail-first rounds before the pass 78 changes.
- `upload.log`: upload sheet summary, 43 rows, 21 missing first.
- `apply-dry.log`: dry run on a scratch filled sheet and scratch CardArtIds copies, 21 WOULD SET, 22 SAME, no write.
- `apply.log`: apply on scratch CardArtIds copies, both written, coverage re-run `43/43`.
- `coverage.log`: coverage checker on current repo, `22/43 ids present, 21 draw the fallback`.
- `fallback-proof.log`: scratch copy `/tmp/card-art-pass78-scratch`, coverage output and real CardArt.luau under Luau 0.751 for no-id `sable` showing `hasPicture=false`, `artMode=drawn`, no error.
- `status.log`: lane status line `ART FILES 0/43, IDS 22/43`.
- `focused.log`, `card-suite.log`, `proof-ledger.log`, `queue.log`, `mirror-heading.log`, `merge-heading.log`: close-out checks.
- Fresh origin `792050200` merged keeping both sides in `9718963c4`; merged count mirror 11178.
- Second fresh origin `5ce298add` merged keeping both sides in `edeaa8a27`; final count mirror 11198.
