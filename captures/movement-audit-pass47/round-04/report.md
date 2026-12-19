# Movement audit pass 47 round 04 (TEST ONLY)

Fix commit: 04f0bf703

Round 04: FootDust.throwChunks - FootDust.throwChunks checks only that root is truthy before reading root.CFrame; a Folder or other non-BasePart Instance errors. FootDust.throwChunks now returns 0 when root is not an Instance or not a BasePart before reading root.CFrame. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
