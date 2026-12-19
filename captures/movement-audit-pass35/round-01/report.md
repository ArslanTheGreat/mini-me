# Movement audit pass 35 round 01 (TEST ONLY)

Fix commit: 1d270999

Round 01: MovePose.easeHeadingYaw treats table or boolean yaw and targetYaw as 0 before tonumber. Fault: A table or boolean yaw or targetYaw errored inside tonumber. Fix: easeHeadingYaw guards yaw and targetYaw operand types before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Turn and walk; heading ease stays finite and never errors with a bad yaw probe. Check in clips 8865 to 8868.
