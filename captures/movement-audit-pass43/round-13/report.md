# Movement audit pass 43 round 13 (TEST ONLY)

Fix commit: 8bed3347

Round 13: MoveFeel.clipPitch sign. MoveFeel.clipPitch guards sign before multiplying the pitch. Fault: A table, boolean or non-finite sign reached the clipPitch multiplication; clipPitch now normalizes sign to a finite number before returning the signed pitch. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint arms; a bad clipPitch sign falls back to 1 before the signed pitch returns. Check in clips 8865 to 8868.
