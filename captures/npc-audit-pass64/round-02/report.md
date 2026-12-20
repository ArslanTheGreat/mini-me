# NPC pass 64 round 02

## Fault
Banner attributes could present a rect while the banner was hidden or the guide GUI was off.

## Fix
publishHintBanner now requires hintBannerRef.Visible, gui.Enabled and guide not hidden; otherwise it clears the rect.

TEST ONLY, 0 Studio Play frames.
