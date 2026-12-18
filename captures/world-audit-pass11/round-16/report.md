# World audit pass 11 round 16 (TEST ONLY)

Fix commit: 6b75b55c

Round 16: PhotoHelper restores prior camera type. holdCamera stores the prior CameraType in _G.HG_CAM_TYPE before forcing Scriptable, and releaseCamera clears and restores it when it is not nil or Scriptable, falling back to the pinned Custom line. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 11 check in Studio Play on TahaLaptop.
