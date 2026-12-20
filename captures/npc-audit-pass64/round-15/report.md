# NPC pass 64 round 15

## Fault
TalkBox must not use old geometry or HudLayout hint geometry.

## Fix
Source reads HintBannerActive and the four live attributes only; no HudLayout.hintBanner and no geometry fallback.

TEST ONLY, 0 Studio Play frames.
