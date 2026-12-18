# World audit pass 10 round 03 (TEST ONLY)

Fix commit: b25c07cd

Round 03: ToolInput disconnects the old character connections on respawn. Added `charConns` and `disconnectChar()`, called before binding the new character's two child signals which are stored in `charConns`, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 10 check in Studio Play on TahaLaptop.
