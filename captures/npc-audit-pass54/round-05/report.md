# NPC pass 54 round 05

## Fault
Stale sweep must skip keepModel and match only the same player user id.

## Fix
Guard model ~= keepModel and compare HG_TalkUserId with player.UserId.

TEST ONLY, 0 Studio Play frames.
