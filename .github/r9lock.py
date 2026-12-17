import re
from pathlib import Path

now = "2026-12-17 00:49 UTC"
p = Path("SAVE-LOCK.md")
text = p.read_text(encoding="utf-8")
text = re.sub(r"^HOLDER:.*$", "HOLDER: PARTNER (Buffy)", text, count=1, flags=re.M)
text = re.sub(r"^SINCE:.*$", f"SINCE: {now}", text, count=1, flags=re.M)
text = re.sub(r"^RELEASED BY:.*$", "RELEASED BY: PARTNER (Buffy)", text, count=1, flags=re.M)
text = re.sub(r"^EXPIRES:.*$", "EXPIRES:", text, count=1, flags=re.M)
entry = f"""

## Lock from PARTNER (Buffy), {now}
Lock taken for map audit round 9 on BETA place 102583151469622: full visual quality and performance pass on saved v772 - lighting balance and dark spots across town, plaza, mine mouth, caves, deep vault and SunlitQuarter; overbright lights; sign readability and sign text faults; floating or overlapping props; part and light counts; phone performance risks; remaining round 6/7 open items still open. Fix what is safe and real; save once through the gate, release the lock, push proof to origin and post round 9 on BOARD-BOOFY. Not publishing.
"""
if "## Lock from PARTNER (Buffy), 2026-12-17 00:49 UTC" not in text:
    text = text.rstrip() + entry
p.write_text(text, encoding="utf-8")
print("round 9 lock taken")
