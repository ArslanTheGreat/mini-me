# NPC audit pass 13 final check - TEST ONLY

- **Claimed number:** pass 13 (next free after pass 12 close `de5a658e`).
- **Fix commits:** `727932db` (round 1), `994edb35` (rounds 2-20); close-out commit follows with proofs, ledger and doc.
- **Focused pass 13:** 20 tests OK (all 20 failed first on old source: FAILED failures=20, exit 1).
- **NPC pass 1-13:** Ran 267 tests in 0.147s OK (skipped=129).
- **Copies:** People, TownFolk, NpcTalk, DeepWell and TalkBox BETA/map byte-identical; Guidance keeps map branches with the same fixes; LF line endings.
- **Queue:** QUEUE OK. **Proof ledger:** PLAY FRAME 0 rows; PC ONLY 4 rows; TEST ONLY 2496 rows (includes 20 `npc pass 13` rows).
- **Full suite:** Ran 5601 tests in 94.711s, FAILED (failures=5, skipped=1836): 2 count mirror (not updated because suite is not green), `test_core_chance` and `test_node_reconciliation` outside lane, and outside-lane stale pin `test_world_pass6_round11` for Guidance.boardPad padZ (reported, not edited by this lane).
- **Maintain check:** exit 1 (same suite failures, no count mirror written).
- **Scope:** TEST ONLY, 0 Studio Play frames, no Studio work, no save, no publish. R6 C0 only, no Right Shoulder.Transform, no R15.
