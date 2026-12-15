#!/usr/bin/env bash
# Usage: tools/zine-art.sh <source-image> <out-dir> [polaroid-crop-y-offset]
# Writes <name>-polaroid.webp (faded instant-film print) and <name>-ansi.png (80-col CGA half-block art).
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
  -attenuate 0.35 +noise Gaussian \
  "$tmp/polaroid.png"
cwebp -quiet -q 82 -m 6 -sharp_yuv "$tmp/polaroid.png" -o "$out/$name-polaroid.webp"

# ANSI: 80 columns of 8x16 half-block cells = 80 x 2*rows square pixels in the 16-color CGA palette.
magick -size 1x1 xc:'#000000' xc:'#0000aa' xc:'#00aa00' xc:'#00aaaa' xc:'#aa0000' xc:'#aa00aa' xc:'#aa5500' xc:'#aaaaaa' \
  xc:'#555555' xc:'#5555ff' xc:'#55ff55' xc:'#55ffff' xc:'#ff5555' xc:'#ff55ff' xc:'#ffff55' xc:'#ffffff' +append "$tmp/cga.png"
rows=$(( (h * 80 / w + 1) / 2 * 2 ))
magick "$src" -resize "80x${rows}!" -modulate 115,150 -sigmoidal-contrast 5x40% \
  -dither None -remap "$tmp/cga.png" \
  -scale 800% -strip PNG8:"$out/$name-ansi.png"
