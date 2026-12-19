# NPC audit pass 40 proofs (TEST ONLY)

20 fresh guard rounds on TalkBox, NpcTalk, People, TownFolk and DeepWell in byte-identical BETA and map copies. TEST ONLY, 0 Studio Play frames.
Pass 39 is closed on main (`e95035b16`); origin/main `42d37a232` (pickaxe feel pass 72 and Lost Meridian round 18) was merged keeping both sides in `cd8d46946`. Fix/tests commit `0c5bb4f5f`; origin/main `42d37a232` merged keeping both sides in `cd8d46946`. Origin/main moved again to `582196af9` (SAVE-LOCK take by Buffy round 19) during close-out and was merged keeping both sides in `524e5e95b`; origin round 19 lock entries stay intact. Origin/main moved again to `e60d7cbd1` (card redesign pass 41 close-out) during close-out and was merged keeping both sides in `5b5219003`; origin card pass 41 entries stay intact.
Each `round-NN/` holds `report.md`, `evidence.json` and `checks.log`.
Root logs: `failing-first.log` (all 20 tests before fixes: Ran 20 tests in 0.354s FAILED (failures=20)), `focused-pass40.log` (Ran 20 tests in 0.351s OK), `all-npc.log` (Ran 812 tests in 10.402s OK (skipped=12)). Proof is Python source checks, not Studio Play.
