# World audit pass 8 round 04 (TEST ONLY)

Fix commit: f5e890bd

Round 04: BagClient read workspace.CurrentCamera's viewport signal directly at load and passed any viewport width into math.max/bagWidth. Added finiteNumber width handling and a bindCamera that guards a nil camera and follows CurrentCamera swaps. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Open the bag at a narrow phone width, rotate or swap the camera and confirm the bag width stays inside the panel rule with no Output error.
