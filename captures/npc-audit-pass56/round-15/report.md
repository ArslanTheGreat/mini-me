# NPC pass 56 round 15

## Fault
Ride-safe pair must match; Guidance talkDone must already count once with no movement writes.

## Fix
Keep TalkBox copies identical; check Guidance.s.talked[key] ~= true and no movement writes in talkDone.

TEST ONLY, 0 Studio Play frames.
