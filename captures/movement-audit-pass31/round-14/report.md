# Movement audit pass 31 round 14 (TEST ONLY)

Fix commit: 8f3e235f

Round 14: MovePoseRunner.flatYaw sanitizes fallback. Fault: A bad fallback returned a string or non-finite yaw from the vertical-camera path. Fix: flatYaw normalizes fallback with tonumber and finite checks before the camera check, keeping 735 lines. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Look straight down and turn; a bad fallback stays 0. Check lean into turn and reversal in clips 8865 to 8868.
