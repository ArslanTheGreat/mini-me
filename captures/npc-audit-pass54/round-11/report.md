# NPC pass 54 round 11

## Fault
hide() clears hideAt but leaves talkAnchor, so later movement can keep testing an old spot.

## Fix
Clear talkAnchor = nil after hideAt = 0 in TalkBox.hide().

TEST ONLY, 0 Studio Play frames.
