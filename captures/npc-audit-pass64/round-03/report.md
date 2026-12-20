# NPC pass 64 round 03

## Fault
Edge menu hideGuide hid the guide panels but left the published banner rect live.

## Fix
RenderStepped tracks guideHidden and banner visibility, hiding the banner and clearing or republishing the live rect.

TEST ONLY, 0 Studio Play frames.
