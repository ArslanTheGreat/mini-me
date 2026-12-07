# Visual capture: what the agent needs from the desktop

Roblox Studio is a Windows desktop application. The build machine for this project is a
Linux cloud VM, so it can build, publish and inspect the server DataModel, but it cannot run
Studio, a player client, or a graphics capture. Studio's own MCP server is also a local
stdio process on the operator's PC; `.mcp.json` tells a local client how to launch it, it is
not a remote endpoint.

Two routes can give the agent real images and clips. Pick one; both use outbound connections
only, so the PC does not need an open inbound port.

## A. Self-hosted runner (recommended): unattended captures

This is the path the checked-in [roblox-capture workflow](../.github/workflows/roblox-capture.yml)
expects.

**On the Windows PC:**

1. Install Roblox Studio and sign in. Keep the PC awake while a capture runs.
2. Install ffmpeg: `winget install Gyan.FFmpeg`.
3. Optional but recommended for an automatic PASS/FAIL: install
   [run-in-roblox](https://github.com/rojo-rbx/run-in-roblox/releases).
4. Install a GitHub Actions **self-hosted runner** for `ArslanTheGreat/mini-me` as the same
   Windows user that is signed in to Studio. Add the custom label `roblox-studio`.
5. Start the runner with `run.cmd` from that signed-in desktop session, **not** as a Windows
   service. A service runs in Session 0, where `gdigrab` cannot see the desktop. Keep the
   runner window open and the desktop unlocked.
6. The runner user needs `state/playtests` writable (the workflow writes it in the checkout).

**From the agent:** dispatch `roblox-capture` with the minutes and place path, wait for the
run, download the `roblox-capture-<run-id>` artifact, then post the MP4 and selected PNGs to
Discord. The workflow builds the place first, so the recording matches the source commit.

**Important limit:** the checked-in harness opens the place in Studio and records the Studio
window. Its `run-in-roblox` path runs in **edit mode with no player**, and its checkpoint tags
do not exist in Hidden Gems. So this workflow can give an edit-view still/clip, not proof that
a character walked, equipped a pickaxe or mined. For that Play-mode evidence, use option B
(Studio MCP `start_stop_play` + `character_navigation` + `screen_capture`). The workflow also
does not produce a vision verdict; frames are evidence for a multimodal reviewer or the
operator.

## B. Studio MCP over an authenticated private tunnel (interactive)

Studio ships an MCP server with `screen_capture`, `character_navigation`,
`user_keyboard_input`, `start_stop_play`, `get_console_output` and `execute_luau`. That is the
most direct visual loop, but the server is stdio-only on the PC. To use it from the cloud VM:

1. Keep Studio open with the place loaded and MCP enabled.
2. Run a stdio-to-HTTP MCP proxy on the PC (for example `mcp-proxy`), bound to loopback.
3. Expose it through a private, authenticated path — Tailscale, or a Cloudflare Tunnel with
   Cloudflare Access. Do not expose an unauthenticated public URL: the MCP server can edit and
   save the open place.
4. Give the agent the endpoint and a short-lived token through a secret, never in chat. Put
   the endpoint/token in the project's secret store, not in a committed file.
5. The agent needs a direct MCP client script (the existing `mcp_playtest.py` delegates to a
   local Claude Code client). Once the endpoint exists, that client can be wired to call
   `start_stop_play` → `character_navigation` → `screen_capture` → `get_console_output`.

This route can inspect the live client, walk the character and record interactions. It also
grants control of the open Studio session, which is why it must be private and revocable.
The existing `mcp_playtest.py` delegates to a local MCP client; a direct MCP client for the
cloud agent still needs to be wired once an endpoint exists. Until then, option A is an
edit-view capture, not a gameplay proof.

## What is still impossible from the cloud alone

- Running `RobloxStudioBeta.exe`: there is no Linux Studio build.
- Capturing the 3D client with Open Cloud: Open Cloud can run server Luau, but it does not
  render a client viewport or return screenshots.
- Treating a Roblox experience thumbnail as a screenshot: the public thumbnail endpoint
  currently returns the default placeholder for this experience, not a live frame.

A server-side boot check (Open Cloud Luau Execution) and a visual capture are different
evidence. The first can prove the map, veins and prompts exist; only the second can show
what a player sees.
