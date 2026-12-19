# NPC audit pass 54 captures (TEST ONLY)

- Base: main `828e28e70` (pass 53 landed).
- Fix/tests: `fdab0c453`.
- Fail-first on pre-fix HEAD: `Ran 20 tests in 0.016s FAILED (failures=20)`.
- Focused pass 54: `Ran 20 tests in 0.014s OK`.
- All NPC suite: `Ran 1092 tests in 13.829s OK (skipped=172)`.
- Old pins refreshed and passing: `Ran 3 tests in 0.003s OK`.
- BETA/map byte-identical: NpcTalk, TalkBox and TownFolk; Guidance keeps its intentional map block and carries the same Sedge hint change in both copies.
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## Origin merge

- Merge `1b2c2556e` merged origin/main `212481683` (card audit pass 56 and pickaxe feel passes 94-95) keeping both sides.
- Final count mirror 9869 (origin 9849 + 20 pass 54 tests); after merge focused 20 OK, all NPC 1092 OK (skipped=172), old pins 3 OK, proof ledger clean, QUEUE OK, heading tests 11 OK.

## Second origin merge

- Merge `93896c0ae` merged origin/main `d5ae7c61b` (card audit pass 57) keeping both sides.
- Final count mirror 9889 (origin 9869 + 20 pass 54 tests); after merge focused 20 OK, all NPC 1092 OK (skipped=172), old pins 3 OK, proof ledger clean, QUEUE OK, heading tests 11 OK.

## Third origin merge

- Merge `7371d233f` merged origin/main `71900b852` (card audit pass 58) keeping both sides.
- Final count mirror 9909 (origin 9889 + 20 pass 54 tests); after merge focused 20 OK, all NPC 1092 OK (skipped=172), old pins 3 OK, proof ledger clean, QUEUE OK, heading tests 11 OK.

## Fourth origin merge

- Merge `293ab69bd` merged origin/main `1c84d455c` (pickaxe feel pass 96) keeping both sides.
- Final count mirror 9929 (origin 9909 + 20 pass 54 tests); after merge focused 20 OK, all NPC 1092 OK (skipped=172), old pins 3 OK, proof ledger clean, QUEUE OK, heading tests 11 OK.
