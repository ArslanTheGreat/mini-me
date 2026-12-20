# NPC pass 59 round 19

## Fault
Held prompts and pending quick presses from the old body must not survive death.

## Fix
resetTalkPromptState re-enables held prompts, clears maps, gate, cooldown and pending; Removing and Added call it.

TEST ONLY, 0 Studio Play frames.
