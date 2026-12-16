from pathlib import Path

p = Path("SAVE-LOCK.md")
text = p.read_text(encoding="utf-8")
if "HOLDER: none" not in text:
    raise SystemExit("lock is not free")
text = text.replace("HOLDER: none", "HOLDER: PARTNER (Buffy)", 1)
text = text.replace("SINCE: 2026-12-16 14:37 UTC", "SINCE: 2026-12-16 17:28 UTC", 1)
entry = """## Lock from PARTNER (Buffy), 2026-12-16 17:28 UTC
Lock taken for map audit round 6 on BETA place 102583151469622 (restart after owner pause): audit props, lights, signs and camp/outfitter dressing across town and both mines on saved v752 in real Play; check floating/sunken props, unlit/overbright/wrong-range/wrong-colour lights, unreadable signs, repetition and clutter, day and night readability, record light counts and values at named positions; seat or remove the 4 floating White flower parts at the gate tower front; find the cause of the RusticShapes boot counter discrepancy (HG_CrownCount=0/HG_BareSpotCount=39 at boot vs 39/0 on rerun) and fix it if real or close it if only counter order; save once through the gate, release the lock, push proof to origin and post round 6 on BOARD-BOOFY. Not publishing.

"""
marker = "## Release from PARTNER (Buffy), 2026-12-16 14:37 UTC"
if marker not in text:
    raise SystemExit("marker not found")
text = text.replace(marker, entry + marker, 1)
p.write_text(text, encoding="utf-8")
print("lock taken")
