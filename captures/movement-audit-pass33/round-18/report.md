# Movement audit pass 33 round 18 (TEST ONLY)

Fix commit: b23f7509

Round 18: Parkour.unit guards move.x and move.z operand types before tonumber. Fault: parkour.unit guards move.x and move.z operand types before tonumber. Fix: parkour.unit guards move.x and move.z operand types before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, strafe and move backward; direction stays correct and a bad stick vector reads no direction. Check in clips 8865 to 8868.
