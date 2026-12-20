#!/bin/sh
# Export every printable part of frame.scad to frame/stl/ (print orientation).
# Run this only once the design is final.
cd "$(dirname "$0")"
mkdir -p stl
for p in screen_frame junction1 junction2 junction3 junction4 junction5 junction6 \
         junction1_port junction2_port junction3_port junction4_port junction5_port junction6_port \
         pack_tray \
         carrier_bar carrier_bar_port display_clamp display_clamp_port touch_holder holder_gy45 holder_sht30 holder_tp4056 plate_md0829; do
  echo "$p"
  openscad --backend=manifold -D "part=\"$p\"" -o "stl/$p.stl" frame.scad 2>&1 | grep -iE "warning|error"
done
