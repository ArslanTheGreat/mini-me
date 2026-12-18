# Movement audit pass 25 round 19 (TEST ONLY)

Fix commit: f3c774bd

Round 19: Parkour.clear now rejects or clears respawn wipe of energy, dashes, grounding and dir. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Spend boost and dashes, then die or respawn: HG_ParkourMode reads ground and boost energy and both dashes are back, with no false landing roll on the first frame.
