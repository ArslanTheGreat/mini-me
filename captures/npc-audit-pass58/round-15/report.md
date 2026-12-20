# NPC pass 58 round 15

## Fault
A talk prompt wanting to appear during the cooldown must wait.

## Fix
PromptShown holds talk prompts while talkPromptGateBlocked or otherKeyCooling is true.

TEST ONLY, 0 Studio Play frames.
