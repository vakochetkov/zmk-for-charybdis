zmk-config for charybdis (4x6)

Fork of [Vzhao-L/zmk-for-charybdis](https://github.com/Vzhao-L/zmk-for-charybdis) (`main-20250226` hardware: nice!nano v2 halves, right half central with PMW3610 trackball, no RGB, no encoders).

## Layout

Keymap `config/charybdis.keymap` implements layout v09, with Tab and Enter swapped on the thumbs (NUM/Tab, Ctrl/Enter).
The layout's design history and user guide are in `docs/` (`Charybdis-09.html`, `Charybdis-Guide-09.pdf`).
Why the layout is the way it is, what was rejected and what is still open: [`docs/Layout-Decisions.md`](docs/Layout-Decisions.md).
Thumb cluster decision in progress (interactive, open in a browser): [`docs/Thumbs-Decision.html`](https://htmlpreview.github.io/?https://github.com/vakochetkov/zmk-for-charybdis/blob/feat/v9-keymap/docs/Thumbs-Decision.html).

Layers: BASE 0, DH 1, PC 2, NUM 3, NAV 4, PTR 5, PCPTR 6, SCROLL 7, SNIPE 8, PCNAV 9, PCNUM 10, ADJ 11.
SCROLL and SNIPE numbers are also used by the trackball listener in `charybdis_right.overlay`.
Do not reorder, add or remove layers in ZMK Studio.

The left Space thumb is Space on a tap and Shift while held, as on Ergonaut One (`space8` in the keymap).

Printable colour charts (also as `.svg`):
- [`keymap-drawer/stacked.png`](keymap-drawer/stacked.png): all layers on one keyboard, other layers in coloured corners.
- [`keymap-drawer/charybdis.png`](keymap-drawer/charybdis.png): one diagram per layer.

It is drawn from the keymap with [keymap-drawer](https://github.com/caksoylar/keymap-drawer):
GitHub Actions (`.github/workflows/draw.yml`) redraws it after every push that changes the keymap
and commits it to the same branch, so pull before your next push. To draw locally, run `keymap-drawer/draw.sh`
(needs `pip install keymap-drawer resvg-py`).

ZMK Studio for beginners: [`docs/ZMK-Studio-Guide.md`](docs/ZMK-Studio-Guide.md).

## Firmware parts

- ZMK `v0.3.0`, pinned by commit in `config/west.yml` and `.github/workflows/build.yml`.
- Trackball driver [badjeff/zmk-pmw3610-driver](https://github.com/badjeff/zmk-pmw3610-driver), `zmk-0.3` branch, pinned by commit.
  CPI and direction are on the trackball node; scroll (layer 7) and snipe (layer 8) are ZMK input processors.
- Mac/PC mode follows the active output: a small module in this repo (`zephyr/module.yml`, `src/endpoint_layer.c`)
  sets the PC layer per BLE profile and for USB, as configured by the `endpoint_layer` node in the keymap
  (BT1, BT2 = PC; BT3 = Mac; BT4, BT5 and USB keep the current mode; ADJ B/N toggles it by hand).
- ZMK Studio on the right half, with locking. Over USB: ADJ + `]` switches typing to USB and unlocks; ADJ + `[` only unlocks (for Bluetooth).

## Build

GitHub Actions builds on every push: `charybdis_left`, `charybdis_right` (with Studio) and `settings_reset`
for `nice_nano_v2`. Download the `firmware` artifact from the workflow run.
