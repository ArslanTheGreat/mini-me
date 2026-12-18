# Movement audit pass 41 round 11 (TEST ONLY)

Fix commit: 298feb9e

Round 11: MovePoseRunner.easeFov HG_SprintBurst. easeFov guards HG_SprintBurst attribute type before tonumber. Fault: A table or boolean HG_SprintBurst attribute errored inside tonumber in easeFov. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint burst; camera FOV kick reads a bad HG_SprintBurst attribute as 0 and never errors. Check in clips 8865 to 8868.
