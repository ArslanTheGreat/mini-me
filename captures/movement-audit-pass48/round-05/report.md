# Movement audit pass 48 round 05 (TEST ONLY)

Fix commit: a5b791c12

Round 05: MoveStride.restore - MoveStride.restore indexed entry.joints and entry.baseC0 for every key without checking either was a table; a partial entry errored in the writeBase loop. MoveStride.restore now resets wrote and active, publishes inactive and returns before the loop when joints or baseC0 is not a table. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
