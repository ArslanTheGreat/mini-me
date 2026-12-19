# Movement audit pass 35 round 20 (TEST ONLY)

Fix commit: 5ced9d3c

Round 20: MoveClip.phaseStep guards phase, dt and speed operand types before tonumber. Fault: A table or boolean phase, dt or speed errored inside tonumber. Fix: phaseStep guards phase, dt and speed operand types before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; gait phase stays bounded and never errors. Check in clips 8865 to 8868.
