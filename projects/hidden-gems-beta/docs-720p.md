# HUD photo at a real 1280x720

The bridge cannot resize the Studio window, so the emulation is one manual step:

1. In Studio, open the **Test** tab.
2. Click **Device** (the phone icon). A device bar appears above the viewport.
3. Pick **1280 x 720** from the size list (or type it in Custom).
4. Press Play. The viewport is now a real 1280x720 render, and `workspace.CurrentCamera.ViewportSize` reads `1280, 720`.
5. Run `python3 scripts/playtest/capture_hud.py --check-720` or take the shot; the script refuses to save unless the viewport is 1280x720.

To drop the window without emulation: drag the Studio window's corner until the viewport is 720 tall, or use View > Full Screen and a 1280x720 display mode.
