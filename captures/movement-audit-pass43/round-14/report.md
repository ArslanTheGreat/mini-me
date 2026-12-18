# Movement audit pass 43 round 14 (TEST ONLY)

Fix commit: 8bed3347

Round 14: MoveFeel.forgetCharacter instance. MoveFeel.forgetCharacter checks armState.character is an Instance before SetAttribute. Fault: A non-Instance armState.character could error at SetAttribute in forgetCharacter; forgetCharacter now checks typeof(armState.character) is Instance before clearing the published arm attributes. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint arms; a non-Instance stored character is cleared without an attribute error. Check in clips 8865 to 8868.
