# NPC pass 67 round 07

## Fault
Separate PromptShown handler records non-DeepWell prompts; PromptHidden clears them. could fail without the pass 67 gate.

## Fix
DeepWellClient tracks other shown prompts in otherShownPrompts and clears on hide.

TEST ONLY, 0 Studio Play frames.
