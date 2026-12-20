# NPC pass 64 round 09

## Fault
Fallback publish before layout could drift from the drawn banner rect.

## Fix
bannerRectNow uses the live viewport and guide panel width; layout stores hintBannerRect and publishes the same rect.

TEST ONLY, 0 Studio Play frames.
