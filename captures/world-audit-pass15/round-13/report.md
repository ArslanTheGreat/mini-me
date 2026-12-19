# World audit pass 15 round 13 (TEST ONLY)

Fix commit: ca44a866

Round 13: AreaLight.Light.check host position. Light.check raycast from d.Position raw and computed distance from it, so a host entry with a NaN or infinite Position poisoned the rig check instead of turning the light off. Light.check now skips a non-finite host position and turns its light off before the raycast. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 15 check in Studio Play on TahaLaptop.
