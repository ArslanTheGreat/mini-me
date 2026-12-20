# NPC pass 59 round 09

## Fault
Watch must restore the prompt in range and then apply the held intent once.

## Fix
restore loop records restoredPrompt; refresh calls applyPendingTalkPress(restoredPrompt) after it.

TEST ONLY, 0 Studio Play frames.
