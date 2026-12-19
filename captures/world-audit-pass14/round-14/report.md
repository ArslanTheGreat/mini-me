# World audit pass 14 round 14 (TEST ONLY)

Fix commit: 0529926a

Round 14: AreaLight.start skips non-finite seam core positions. Light.start summed seam core Positions without a finite check, so one malformed core poisoned the bottom tier anchor and raycast. Light.start now skips non-finite seam_vault positions before summing, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 14 check in Studio Play on TahaLaptop.
