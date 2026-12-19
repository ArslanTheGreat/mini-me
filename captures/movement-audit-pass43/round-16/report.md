# Movement audit pass 43 round 16 (TEST ONLY)

Fix commit: c18597ec

Round 16: MoveStride.restore writeBase. MoveStride.restore normalizes a non-boolean writeBase flag. Fault: A truthy string or table writeBase flag in restore rewrote the base hip C0; restore now normalizes writeBase to false when it is not a boolean. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Stride restore on stance and vault; a non-boolean writeBase leaves the base hip C0 alone. Check in clips 8865 to 8868.
