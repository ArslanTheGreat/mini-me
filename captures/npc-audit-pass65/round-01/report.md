# NPC pass 65 round 01

## Fault
TalkBox did not read the live travel wait line rect.

## Fix
Added liveTravelLine reading HG_TravelLine TextLabel AbsolutePosition and AbsoluteSize with gone/empty guards.

TEST ONLY, 0 Studio Play frames.
