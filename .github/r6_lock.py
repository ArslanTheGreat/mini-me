from pathlib import Path

p = Path("SAVE-LOCK.md")
text = p.read_text(encoding="utf-8")
if "HOLDER: PARTNER (Buffy)" in text:
    raise SystemExit("lock already held")
text = text.replace("HOLDER: none", "HOLDER: PARTNER (Buffy)", 1)
text = text.replace("SINCE: 2026-12-16 13:45 UTC", "SINCE: 2026-12-16 14:34 UTC", 1)
entry = """## Lock from PARTNER (Buffy), 2026-12-16 14:34 UTC
Lock taken for map audit round 6 on BETA place 102583151469622: audit props, lights, signs and camp dressing across town and both mines on saved v752 in real Play; check floating/sunken props, unlit/overbright/wrong-range/wrong-colour lights, unreadable signs, repetition and clutter, day and night readability, light counts and values at named positions; seat or remove the 4 floating White flower parts at the gate tower front; find the cause of the RusticShapes boot counter discrepancy and fix it if real or close it if only counter order; save once through the gate, release the lock, push proof to origin and post round 6 on BOARD-BOOFY. Not publishing.

"""
marker = "## Lock from PARTNER (Buffy), 2026-12-16 13:45 UTC"
if marker not in text:
    raise SystemExit("marker not found")
text = text.replace(marker, entry + marker, 1)
p.write_text(text, encoding="utf-8")
print("lock taken")
