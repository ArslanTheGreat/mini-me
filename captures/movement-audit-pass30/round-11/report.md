# Movement audit pass 30 round 11 (TEST ONLY)

Fix commit: c25cd89b

Round 11: MovePoseRunner.attach refuses a non-number, NaN, infinite or non-positive Humanoid Health. Fault: a string or infinite Health passed the dead guard and attached a corrupt body. Fix: attach requires a finite positive number Health before building the runner. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Spawn, take damage and respawn; a corrupt Health body is refused. Check stride and reversal in clips 8865 to 8868.
