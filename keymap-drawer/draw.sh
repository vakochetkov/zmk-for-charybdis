#!/bin/sh
# Draws the printable keymap charts into keymap-drawer/:
#   charybdis.svg/.png  one diagram per layer (BASE, DH, NUM, NAV, PTR, ADJ)
#   stacked.svg/.png    all layers on one keyboard, other layers in coloured corners
# Needs: pip install keymap-drawer resvg-py
# Print: open an SVG or PNG and print it landscape, fit to page.
set -e
cd "$(dirname "$0")/.."
png() {
  python3 -c "import resvg_py, sys; open(sys.argv[2], 'wb').write(bytes(resvg_py.svg_to_bytes(svg_path=sys.argv[1], zoom=2, background='white')))" "$1" "$2"
}
keymap -c keymap-drawer/config.yaml parse -z config/charybdis.keymap > keymap-drawer/charybdis.yaml
keymap -c keymap-drawer/config.yaml draw keymap-drawer/charybdis.yaml \
  -d config/boards/shields/charybdis/charybdis.dtsi \
  -s BASE DH NUM NAV PTR ADJ > keymap-drawer/charybdis.svg
png keymap-drawer/charybdis.svg keymap-drawer/charybdis.png

python3 keymap-drawer/make_stacked.py
keymap -c keymap-drawer/config-stacked.yaml draw keymap-drawer/stacked.yaml \
  -j keymap-drawer/stacked-layout.json > keymap-drawer/stacked.svg
python3 keymap-drawer/make_stacked.py --fix-svg keymap-drawer/stacked.svg
png keymap-drawer/stacked.svg keymap-drawer/stacked.png
