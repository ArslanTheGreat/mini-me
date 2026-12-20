# NPC pass 62 round 17

## Fault
A respawned walker model was not wired talkable after replacement.

## Fix
Added relinkWired/link/queued, queueRelink and filtered DescendantAdded watcher.

TEST ONLY, 0 Studio Play frames.
