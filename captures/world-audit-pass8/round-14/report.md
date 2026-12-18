# World audit pass 8 round 14 (TEST ONLY)

Fix commit: d8ebdd80

Round 14: SprintBar assigned billboard.Adornee from any child named HumanoidRootPart, even when it was not a BasePart, which errors each frame on a malformed character. Added an IsA("BasePart") check that nils a bad root before the Adornee write. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint with the stamina bar visible beside the player and confirm it follows the character with no Output error on respawn.
