# NPC pass 63 round 03

## Fault
The banner rect lived on HudLayout instead of GuidanceHud.

## Fix
GuidanceHud computes the rect and publishes HintBannerX/Y/W/H attributes on GuideHud.

TEST ONLY, 0 Studio Play frames.
