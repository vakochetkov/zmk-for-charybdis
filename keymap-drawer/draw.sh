#!/bin/sh
# Draws the keymap as keymap-drawer/charybdis.svg and .png.
# Needs: pip install keymap-drawer resvg-py
# Print: open the SVG or PNG and print it landscape, fit to page.
set -e
cd "$(dirname "$0")/.."
keymap -c keymap-drawer/config.yaml parse -z config/charybdis.keymap > keymap-drawer/charybdis.yaml
keymap -c keymap-drawer/config.yaml draw keymap-drawer/charybdis.yaml \
  -d config/boards/shields/charybdis/charybdis.dtsi \
  -s BASE DH NUM NAV PTR ADJ > keymap-drawer/charybdis.svg
python3 -c "import resvg_py; open('keymap-drawer/charybdis.png', 'wb').write(bytes(resvg_py.svg_to_bytes(svg_path='keymap-drawer/charybdis.svg', zoom=2, background='white')))"
