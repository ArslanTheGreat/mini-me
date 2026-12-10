# Pass 1 captures

Taken through the Studio MCP bridge (`scripts/playtest/mcp_http_bridge.py`) from this Linux
host against the owner's open Studio place, during Play mode. The changed scripts were
injected into the open place with `execute_luau` before the session started, because the
place is not synced from Rojo on this machine. Nothing was published and nothing was saved
over the owner's place.

| File | What it shows |
| --- | --- |
| `01-start-1.jpg` | First Play attempt. The world build failed (`Size` was nil) and the player fell in the sky. |
| `02-world-1.jpg` | The start screen after the `CORE_SIZE` order fix; the world built again. |
| `05-hud-1.jpg` | In game at Glasswater Harbour: the new four-tile arcade rail, the depth bar and the party pips. |
| `06-vein-1.jpg` | Night on Crown Isle, camera aimed low; the pickaxe and the rail are in frame. |
| `07-reveal-climb-1.jpg` | The reveal mid-climb: ladder rungs NORMAL / LUCKY / INSANE lit, GODLY title, 1 IN 23, LEGENDARY badge, CLAIM and SKIP. |
| `08-reveal-burst-1.jpg` | The settled reveal over a dark backdrop. |
| `refstudy/` | Frames pulled from the in-repo clips (`art/hidden-gems-concept-teaser.gif`, `captures/playtest/reveal.mp4`, `captures/showcase/reveal-timeline.mp4`) with ffmpeg, one per second or half second. |

## How the reveal shots were triggered

The session could not walk to a rare vein inside the capture budget, so the client attribute
that the reveal listens to (`LastFindEvent`) was set on the local player from `execute_luau`.
That exercises the real `RarityReveal` code path, the real UI and the real world effect. It
is **not** proof that a server roll reaches a player: no vein was mined in this session.
