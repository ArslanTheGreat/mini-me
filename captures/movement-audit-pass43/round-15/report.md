# Movement audit pass 43 round 15 (TEST ONLY)

Fix commit: c18597ec

Round 15: MoveStride.publish active flag. MoveStride.publish normalizes a non-boolean active flag. Fault: A truthy string or table active flag in publish took the active attribute branch; publish now normalizes active to false when it is not a boolean before writing HG_StrideActive. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and strafe stride; a non-boolean active flag publishes inactive. Check in clips 8865 to 8868.
