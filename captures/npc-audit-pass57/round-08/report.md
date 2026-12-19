# NPC pass 57 round 08

## Fault
Prompt names HG_TalkPrompt and cast TalkPrompt both need gating.

## Fix
holdTalkPrompt disables only Enabled prompts once and records them in heldTalkPrompts.

TEST ONLY, 0 Studio Play frames.
