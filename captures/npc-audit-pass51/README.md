# NPC audit pass 51 captures (TEST ONLY)

- Final merged tree (`848c80090`, origin `8d3214049`): focused 20 OK, all NPC 1032 OK (skipped=172), old pins 30 OK (skipped=28), final count mirror 9569.
- Second merged tree (`50815f6dd`, origin `60c9852de`): focused 20 OK, all NPC 1032 OK (skipped=172), old pins 30 OK (skipped=28), final count mirror 9589.
- 20 fail-first rounds in `round-01..20/`: each has `report.md`, `evidence.json` and `checks.log`.
- `fail-first.log`: Ran 20 tests FAILED (failures=20) against pre-fix HEAD `3d8dc0a80`.
- `focused-pass51.log`: Ran 20 tests OK.
- `all-npc.log`: Ran 1032 tests OK (skipped=172).
- `count-mirror.log`, `proof-ledger-check.log`, `queue-check.log`, `heading-check.log`, `maintain-write.log`: close checks.
- 0 Studio Play frames, no save, no publish.
