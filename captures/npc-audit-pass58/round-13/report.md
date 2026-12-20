# NPC pass 58 round 13

## Fault
Without a short cooldown the talk prompt could return on the same press.

## Fix
Added OTHER_KEY_COOLDOWN_SECONDS 0.15, otherKeyCooling and a blocked check in refreshTalkPrompts.

TEST ONLY, 0 Studio Play frames.
