#!/usr/bin/env bash
# Usage: tools/crt-shot.sh <ansi-png> <out-png> [cabinet-photo]
# With a cabinet photo, the screen goes into its CRT; without one, a close-up of a CRT on a dark square.
set -euo pipefail
ansi=$1 out=$2 cab=${3:-}
if [[ -n $cab ]]; then W=600 H=372 X=210 Y=518; else W=940 H=588 X=42 Y=218; fi
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
r=$(( W / 13 ))
# Scanlines, phosphor bloom, barrel bulge, darker edges, rounded glass.
magick "$ansi" -filter point -resize ${W}x${H}! "$t/s.png"
# One scanline per ANSI pixel row, so they stay coarse in the close-ups.
magick -size ${W}x400 pattern:horizontal2 -negate -fill gray75 -opaque black -filter point -resize ${W}x${H}! "$t/scan.png"
magick "$t/s.png" "$t/scan.png" -compose multiply -composite \
  \( "$t/s.png" -blur 0x$(( W / 150 )) -modulate 100,120 \) -compose screen -composite \
  -blur 0x0.5 -background black -virtual-pixel background -distort Barrel "0 0 -0.03 1.03" \
  \( -size ${W}x${H} radial-gradient:white-gray35 \) -compose multiply -composite \
  -modulate 92,90 "$t/screen.png"
magick -size ${W}x${H} xc:black -fill white -draw "roundrectangle 4,3 $((W-5)),$((H-4)) $r,$r" -blur 0x3 "$t/mask.png"
magick "$t/screen.png" "$t/mask.png" -alpha off -compose copy-opacity -composite "$t/glass.png"
magick "$t/screen.png" -resize 110% -blur 0x$(( W / 20 )) -modulate 60 "$t/spill.png"
sw=$(magick identify -format %w "$t/spill.png")
sh=$(magick identify -format %h "$t/spill.png")
if [[ -n $cab ]]; then
  magick "$cab" "$t/base.png"
else
  # Dark plastic bezel around the tube.
  magick -size 1024x1024 radial-gradient:'#2a2824'-'#0c0b0a' \
    -fill '#151412' -draw "roundrectangle $((X-30)),$((Y-30)) $((X+W+29)),$((Y+H+29)) $((r+24)),$((r+24))" \
    -fill '#050505' -draw "roundrectangle $((X-6)),$((Y-6)) $((X+W+5)),$((Y+H+5)) $((r+6)),$((r+6))" "$t/base.png"
fi
magick "$t/base.png" \
  "$t/spill.png" -geometry +$((X - (sw - W) / 2))+$((Y - (sh - H) / 2)) -compose screen -composite \
  "$t/glass.png" -geometry +$X+$Y -compose over -composite \
  "$out"
