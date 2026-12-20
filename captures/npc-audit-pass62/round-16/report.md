# NPC pass 62 round 16

## Fault
A replaced NPC model left its old hold behind.

## Fix
closeLostSpeakers calls releaseHold; refreshTalkRanges calls closeLostSpeakers.

TEST ONLY, 0 Studio Play frames.
