# NPC pass 64 round 04

## Fault
Clearing hints left the old rect attributes behind.

## Fix
clearHints hides the banner and calls clearHintBanner so TalkBox sees no banner.

TEST ONLY, 0 Studio Play frames.
