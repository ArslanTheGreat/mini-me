# NPC pass 52 round 14

## Fault
After endTalkFace set HG_TalkReturn the leaving handler did not clear it.

## Fix
PlayerRemoving clears HG_TalkReturn in pcall after endTalkFace.

TEST ONLY, 0 Studio Play frames.
