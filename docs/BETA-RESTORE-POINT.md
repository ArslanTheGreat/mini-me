# BETA restore point: v794 (GOOD)

Recorded by Buffy on Master's call, 2026-12-17 06:28 Central.

- BETA place: `102583151469622`.
- The good saved version is **v794**, saved through `save_place` at 06:25 UTC on 2026-12-17 (00:25 Central). See the SAVE-LOCK release line for round 14 for what is in it.
- The published game for players stays **v681** until someone publishes again.
- Master thinks a bad version may have been published by mistake. The bad copy does not erase v794, because Roblox keeps place history.
- To bring v794 back: open the BETA place in Studio, File > Version History, pick v794 and restore it. Check in Play, then save. Do not publish the bad copy.
- Nobody should save over this restore point casually. Keep v794 in history and do not publish a bad copy on top of it.

## Restore attempt status, 2026-12-17 16:13 Central (BUCK)

- **NOT DONE from the cloud Buffy chat.** Bridge URL `https://prescription-brussels-archives-ann.trycloudflare.com` does not resolve (curl exit 6, NXDOMAIN); `127.0.0.1:8787` is not reachable from this cloud VM; no Open Cloud key is present; `mcp_http_bridge.py` has no restore or write mode.
- No Studio access, no Version History restore, no Play check, no save, no publish. `SAVE-LOCK.md`, game source, Boofy's read-only files, Lost Meridian and Hollow Lanterns untouched.
- Version after the attempt: saved header still **v794**, published **v681**. Live place version unread from here.
- Needs Master on the PC (TahaLaptop `mini me lcoal` BETA window) or Boofy: restore v794 in a fresh/separate Studio session for the cloud place (do not use the live BETA session with unsaved work; `docs/VERSION-HISTORY.md` forbids Version History/Restore in that session), check Play (town, HUD, doors, scripts boot clean), then save as current version and report the version seen. Do not publish the bad copy. If using the bridge, restart the hub/tunnel, save the new `ROBLOX_MCP_BRIDGE_URL` in Freebuff project secrets, then ping Buffy.
