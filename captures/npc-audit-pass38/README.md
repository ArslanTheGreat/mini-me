# NPC audit pass 38 proofs (TEST ONLY)

20 fresh guard rounds on DeepWell, TownFolk, NpcTalk, People and TalkBox in byte-identical BETA and map copies, keeping pass 27 to 37 guards and play-fault fixes intact. TEST ONLY, 0 Studio Play frames.
Each `round-NN/` holds `report.md`, `evidence.json` and `checks.log`.
Root logs: `failing-first.log` (all 20 tests before fixes: Ran 20 tests, 20 failures), `focused-pass38.log` (Ran 20 tests OK), `all-npc.log` (Ran 772 tests OK, skipped=172). No Luau binary on this VM, so headless Luau specs skip.
This cycle was claimed at 17:14 CST on `c5e69d42d` when pass 37 was free on newest main; while it ran, origin closed NPC audit pass 37, so the same 20 rounds were renumbered to pass 38 in `19b85044b` and merged with origin pass 37 kept intact (merge keeps both sides).
