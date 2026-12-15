#!/usr/bin/env bash
# Usage: tools/zine-art.sh <source-image> <out-dir> [polaroid-crop-y-offset]
# Writes <name>-polaroid.webp (faded instant-film print).
set -euo pipefail
src=$1 out=$2 yoff=${3:-0}
name=$(basename "${src%.*}")
mkdir -p "$out"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

w=$(magick identify -format %w "$src")
h=$(magick identify -format %h "$src")
side=$(( w < h ? w : h ))

# Polaroid 600: square crop, lifted blacks, warm highlights, cyan shadows, soft focus, vignette, grain.
magick "$src" -crop "${side}x${side}+0+${yoff}" +repage -resize 900x900 \
  -modulate 112,80 -gamma 1.25 \
  -channel R -level 0%,94%,1.08 -channel B +level 12%,90% -channel G +level 5%,97% +channel \
  +level 13%,93% \
  -blur 0x0.6 \
  \( -size 900x900 radial-gradient:white-'#c9b79c' -level 45%,100% \) -compose multiply -composite \
  \( +clone -fill gray50 -colorize 100 -attenuate 0.5 +noise Gaussian -colorspace gray \) -compose overlay -composite \
  "$tmp/polaroid.png"
cwebp -quiet -q 82 -m 6 -sharp_yuv "$tmp/polaroid.png" -o "$out/$name-polaroid.webp"
