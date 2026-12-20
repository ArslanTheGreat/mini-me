# NPC pass 64 round 06

## Fault
TalkBox could read an inactive or stale rect.

## Fix
publishedHintBanner requires HintBannerActive true, live numeric rect and positive width and height.

TEST ONLY, 0 Studio Play frames.
