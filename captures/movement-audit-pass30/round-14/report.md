# Movement audit pass 30 round 14 (TEST ONLY)

Fix commit: 3aee71c4

Round 14: Parkour.clear returns false for a non-table state instead of indexing a number. Fault: a number or string state errored on state.cooldown. Fix: clear checks type(state) ~= table and returns false. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Respawn or die mid-move; a corrupt state probe clears safely. Check reversal and stance in clips 8865 to 8868.
