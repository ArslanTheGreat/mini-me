# World audit pass 13 round 19 (TEST ONLY)

Fix commit: cb7d0a4a

Round 19: PhotoModeClient.hideOne ignores non-Instance entries. hideOne indexed hidden[d] and called d:IsA without a first Instance type check, so a malformed entry in the hide pass errored before the billboard or humanoid check. hideOne returns early unless typeof(d) == "Instance" before hidden or IsA, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 13 check in Studio Play on TahaLaptop.
