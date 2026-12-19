# World audit pass 8 round 19 (TEST ONLY)

Fix commit: 5e4df6e9

Round 19: VillageReveal.show passed the parsed digits from a core toast straight into string.format("%d") and tier pair lookups; huge digits could parse as infinity or exceed the tier tables. Added a finite fallback of 1 and clamped the floored tier to the smaller of TIER_COLORS and Config.tierWeights before formatting, colour lookup and odds. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Mine a core and see the reveal card show Tier N core with the right colour and "tier N of M" line; no Output error appears.
