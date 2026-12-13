#!/bin/sh
# Print files for making the carrier by toner transfer. Run from anywhere:  sh pcb/scripts/export_prints.sh
# All prints are 1:1 (placement 2:1) and carry a 50 mm scale bar: check it with a ruler before ironing.
set -e
cd "$(dirname "$0")/.."
B=carrier.kicad_pcb
q() { "$@" 2>/dev/null >/dev/null; }      # hide kicad-cli's Fontconfig noise
# copper, mirrored for transfer; holes drawn small so the copper ring keeps a centring dot for the drill
q kicad-cli pcb export pdf $B --layers F.Cu,Edge.Cuts,Cmts.User --mirror --mode-single --black-and-white --drill-shape-opt 1 -o carrier-copper-mirrored.pdf
# the same, not mirrored, for checking against the parts
q kicad-cli pcb export pdf $B --layers F.Cu,Edge.Cuts,Cmts.User --mode-single --black-and-white --drill-shape-opt 1 -o carrier-copper.pdf
# drill guide: real hole sizes, seen from the copper side
q kicad-cli pcb export pdf $B --layers Edge.Cuts,Cmts.User,F.Fab --mode-single --black-and-white --drill-shape-opt 2 -o carrier-drill.pdf
# placement at 2:1 with references, plus the outlines of the parts behind the board
q kicad-cli pcb export pdf $B --layers F.Fab,Edge.Cuts,Dwgs.User,Cmts.User --mode-single --scale 2 -o carrier-placement.pdf
# A4 sheet with as many mirrored copies as fit (pick the best transfer)
swift scripts/a4_sheet.swift >/dev/null
echo "wrote carrier-copper-mirrored.pdf carrier-copper.pdf carrier-drill.pdf carrier-placement.pdf carrier-copper-mirrored-A4.pdf"
