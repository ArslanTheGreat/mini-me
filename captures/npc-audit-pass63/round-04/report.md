# NPC pass 63 round 04

## Fault
TalkBox read HudLayout.hintBanner instead of GuidanceHud.

## Fix
TalkBox helper publishedHintBanner reads the four GuideHud attributes and fitTalkBox uses it.

TEST ONLY, 0 Studio Play frames.
