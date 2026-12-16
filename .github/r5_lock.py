from pathlib import Path

p = Path("SAVE-LOCK.md")
text = p.read_text(encoding="utf-8")
if "HOLDER: PARTNER (Buffy)" in text:
    raise SystemExit("lock already held")
text = text.replace("HOLDER: none", "HOLDER: PARTNER (Buffy)", 1)
text = text.replace("SINCE: 2026-12-16 12:34 UTC", "SINCE: 2026-12-16 13:45 UTC", 1)
entry = """## Lock from PARTNER (Buffy), 2026-12-16 13:45 UTC
Lock taken for map audit round 5 on BETA place 102583151469622: audit trees, canopy and ground cover on saved v751 in real Play; check all 39 tree spots and RusticForms ownership, leftover Layered canopies in HG_HangingGardens/HG_LaneGarden/HG_SwitchbackMistGarden, studio crownSpot guard risk, and grass/rocks/ground cover; cut the Tavern BoulevardCap at (3425.28,13,820.79) and prove the straight walk reaches Tavern_Floor; move LanternPost3 clear of the stair top landing and prove the climb reaches the landing; save once through the gate, release the lock, push proof to origin and post round 5 on BOARD-BOOFY. Not publishing.

"""
marker = "## Lock from PARTNER (Buffy), 2026-12-16 12:34 UTC"
if marker not in text:
    raise SystemExit("marker not found")
text = text.replace(marker, entry + marker, 1)
p.write_text(text, encoding="utf-8")
print("lock taken")
