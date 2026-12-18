# World audit pass 14 round 06 (TEST ONLY)

Fix commit: aafe5fdd

Round 06: PhotoHelper.releaseCamera rejects malformed saved camera type. releaseCamera restored _G.HG_CAM_TYPE straight into cam.CameraType, so a non-enum saved value errored the release. releaseCamera now restores the saved camera type only when it is an EnumItem and not Scriptable, else falls back to Custom, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 14 check in Studio Play on TahaLaptop.
