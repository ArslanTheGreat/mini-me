#!/usr/bin/env bash
# Rebuild both cuts from the four stills.
# Needs node + npm (for ffmpeg-static), curl, unzip.
set -euo pipefail
cd "$(dirname "$0")"

FF=./node_modules/ffmpeg-static/ffmpeg

# 1. ffmpeg binary
if [ ! -x "$FF" ]; then
  npm init -y >/dev/null
  npm install ffmpeg-static
fi

# 2. stills
[ -f s1.jpg ] || curl -sfL -o s1.jpg https://www.codebuff.com/api/v1/generate-image/a55f99fa-2095-49a0-8be7-31451ce9e885.jpg
[ -f s2.jpg ] || curl -sfL -o s2.jpg https://www.codebuff.com/api/v1/generate-image/39226f9a-4405-4b32-97af-1aca3d0812ea.jpg
[ -f s3.jpg ] || curl -sfL -o s3.jpg https://www.codebuff.com/api/v1/generate-image/293777f6-dd7f-469d-8690-b39eebe1694c.jpg
[ -f s4.jpg ] || curl -sfL -o s4.jpg https://www.codebuff.com/api/v1/generate-image/f40faaf0-d1c4-492b-b50a-2b51d03e3015.jpg

# 3. font for libass
if [ ! -f fonts/DejaVuSans-Bold.ttf ]; then
  mkdir -p fonts
  curl -sfL -o /tmp/dejavu.zip https://github.com/dejavu-fonts/dejavu-fonts/releases/download/version_2_37/dejavu-fonts-ttf-2.37.zip
  unzip -o -j /tmp/dejavu.zip "*/ttf/DejaVuSans.ttf" "*/ttf/DejaVuSans-Bold.ttf" -d fonts >/dev/null
fi

# 4. slow push zoom per shot: 165 frames = 5.5 s (story), 75 frames = 2.5 s (clip)
shot() { # $1 still  $2 out  $3 frames
  "$FF" -y -loop 1 -i "$1" \
    -vf "scale=1620:2880:force_original_aspect_ratio=increase,crop=1620:2880,zoompan=z='min(zoom+0.00030,1.10)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$3:s=1080x1920:fps=30,setsar=1" \
    -frames:v "$3" -c:v libx264 -preset veryfast -pix_fmt yuv420p "$2"
}

build() { # $1 name  $2 frames  $3 ass
  for i in 1 2 3 4; do shot "s$i.jpg" "${1}_s$i.mp4" "$2"; done
  rm -f "list_$1.txt"
  for i in 1 2 3 4; do echo "file '${1}_s$i.mp4'" >> "list_$1.txt"; done
  "$FF" -y -f concat -safe 0 -i "list_$1.txt" -c copy "${1}_raw.mp4"
  "$FF" -y -i "${1}_raw.mp4" -vf "ass=$3:fontsdir=fonts,setsar=1" \
    -c:v libx264 -preset veryfast -crf 23 -pix_fmt yuv420p -movflags +faststart "../$1.mp4"
  rm -f "${1}_s"*.mp4 "${1}_raw.mp4" "list_$1.txt"
}

build story-22s 165 story.ass
build clip-10s 75 clip.ass

"$FF" -i ../story-22s.mp4 2>&1 | grep -E "Duration|Stream" || true
"$FF" -i ../clip-10s.mp4 2>&1 | grep -E "Duration|Stream" || true
