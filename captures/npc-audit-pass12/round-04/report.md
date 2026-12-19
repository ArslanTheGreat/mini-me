# NPC audit pass 12 round 04 - People heartbeat normalizes a corrupt walker waypoint index

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The People heartbeat indexed entry.waypoints with any entry.index value, so a nil, NaN, zero, fractional or out-of-range index froze the walker.
- **Fix:** normalize a bad entry.index to 1 before the pause, rest and waypoint logic runs.
- **Proof method:** `scripts/test/test_npc_pass12_round04.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `a125e65b`
- **Test:** `scripts/test/test_npc_pass12_round04.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
