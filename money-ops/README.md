# money-ops

These are the first two cuts of the short-form project. Download a video and upload it to the app yourself.

## Videos

- [clips/story-22s.mp4](clips/story-22s.mp4) — story cut, 22.0 s, 1080x1920, 30 fps, H.264.
- [clips/clip-10s.mp4](clips/clip-10s.mp4) — short cut, 10.0 s, 1080x1920, 30 fps, H.264.

## Captions

- [captions/story-22s.md](captions/story-22s.md) — TikTok, YouTube Shorts and Instagram Reels text for the 22 s cut.
- [captions/clip-10s.md](captions/clip-10s.md) — TikTok, YouTube Shorts and Instagram Reels text for the 10 s cut.

## Research

- [research/topics.md](research/topics.md) — numbers, sources and dates from December 2026.

## Rebuild

- [clips/build/build.sh](clips/build/build.sh) — rebuilds both cuts.
- [clips/build/story.ass](clips/build/story.ass) and [clips/build/clip.ass](clips/build/clip.ass) — captions burned into the video.
- [clips/build/](clips/build/) — the four stills (s1.jpg to s4.jpg) and the font.

Run it:

```
cd clips/build
./build.sh
```
