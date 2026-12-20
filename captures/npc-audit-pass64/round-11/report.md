# NPC pass 64 round 11

## Fault
A disabled GuideHud banner is not drawn and must clear the rect.

## Fix
bannerVisible requires gui.Enabled; publish also clears when disabled.

TEST ONLY, 0 Studio Play frames.
