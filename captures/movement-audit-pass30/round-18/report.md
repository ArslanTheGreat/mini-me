# Movement audit pass 30 round 18 (TEST ONLY)

Fix commit: 3aee71c4

Round 18: SprintWind.evaluate sanitizes a non-finite or negative HG_GaleUntil, HG_GaleVisualUntil or HG_SprintBurst attribute to 0. Fault: an infinite or NaN Gale or burst attribute started the wind or scheduled an infinite delay. Fix: evaluate clears a non-finite or negative galeUntil and burst to 0 before the window checks. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint burst and Gale; a corrupt wind attribute does not start the wind. Check sprint wind and stride in clips 8865 to 8868.
