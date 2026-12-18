# Pickaxe audit pass 25 final check

- **Status:** `TEST ONLY`, 0 done. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured and no fake frame is stored.
- **Rounds:** 20 fresh rounds under `captures/pickaxe-audit-pass25/round-01..20` with real commit hashes; all 20 tests fail on old source (exit 1) and pass with the fix (exit 0).
- **Focused checks:** focused pickaxe suite ran 864 tests, OK (skipped=223); queue_check OK (4 queues); proof_ledger --check clean (0 PLAY FRAME, 4 PC ONLY, 1979 TEST ONLY); all ten changed BETA sources are byte-identical to their projects/hidden-gems map copies.
- **Full suite:** Ran 4853 tests in 87.154s, FAILED (failures=2, skipped=1901). The 2 failures are the count-mirror tests (README says 4812 tests, the suite holds 4853); maintain.py --check fails on the same two tests and the count mirror was left to the drift-fix chat because the full suite is not green.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stat-driven; pick head position visual only; R6 C0 only, no RightShoulder.Transform, no R15.
