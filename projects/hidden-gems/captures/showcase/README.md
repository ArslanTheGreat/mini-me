# Showcase design preview

These files are an **offline design preview**, not an in-game capture.

`reveal-timeline.mp4` (4.6 s, 30 fps) and the four `reveal-*.jpg` stills draw the same
composition and timings as `src/client/RarityReveal.luau`. The colours, tier labels and
odds come from `src/shared/Showcase.luau` and the real `Mining.weights` table, read
through the Luau binary, so a palette edit changes the next render.

Regenerate from the repository root:

```bash
python3 scripts/playtest/render_showcase_preview.py --out projects/hidden-gems/captures/showcase
```

An in-game capture needs Studio and the MCP bridge. None was available for this pass.
