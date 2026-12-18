# Movement audit pass 29 round 19 (TEST ONLY)

Fix commit: 9b80911e

Round 19: step normalizes the stored Weight with tonumber and finite checks, writes 0 back to the state, and then uses that safe value. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk on stairs and flat ground: planted feet keep their target and weight; a corrupt stored weight recovers to 0. Check planted feet in clips 8865 to 8868.
