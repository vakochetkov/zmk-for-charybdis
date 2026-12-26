#!/usr/bin/env python3
"""Build a one-picture "stacked" chart from keymap-drawer/charybdis.yaml.

Each key shows its BASE legend in the centre (hold function at the bottom) and,
in coloured corners, what it does on the other layers:

    top-left  NUM (hold Space/Bksp)  top-right     NAV (hold Enter/Esc)
    bottom-left PTR (hold Z)         bottom-right  ADJ (hold a NUM + a NAV key)

Mac/PC keys show the action (for example "Word→"), which is the same on both.
An extra legend key is placed in the gap between the halves.

Writes keymap-drawer/stacked.yaml and keymap-drawer/stacked-layout.json.
With --fix-svg FILE it instead moves each BASE hold legend from the bottom edge
to just under the tap legend, so it does not collide with the bottom corners.
Run by keymap-drawer/draw.sh after `keymap parse` and after `keymap draw`.
"""
import json
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DTSI = ROOT / "config/boards/shields/charybdis/charybdis.dtsi"

CORNERS = [("NUM", "tl"), ("NAV", "tr"), ("PTR", "bl"), ("ADJ", "br")]

# Corner text is small: shorten long legends (after newlines become spaces).
SHORT = {
    "Num Lock": "NumLk", "Caps Lock": "Caps", "Cmd Win": "Cmd", "Opt Alt": "Alt",
    "⇧ Shift": "Shift", "Zen": "Zen", "Lang": "Lang",
    "Line start": "⇤Line", "Line end": "Line⇥", "Word ←": "←Word", "Word →": "Word→",
    "Doc top": "⤒Doc", "Doc end": "⤓Doc", "Bright +": "Bri+", "Bright −": "Bri−",
    "Vol +": "Vol+", "Vol −": "Vol−", "⌫ Bksp": "Bksp", "Del ⌦": "Del",
    "Back": "Back", "Forward": "Fwd", "Precise": "Slow",
    "Left click": "LClick", "Right click": "RClick", "Middle click": "MClick",
    "Forget BT": "BT clr", "BT 1": "BT1", "BT 2": "BT2", "BT 3": "BT3",
    "BT 4": "BT4", "BT 5": "BT5", "BT prev": "BT◀", "BT next": "BT▶",
    "Bluetooth": "BLE", "Restart": "Reset", "Studio": "Unlock",
}
# Legends that only make sense with their small second label.
WITH_HOLD = {"ADJ": {"lock": "ADJ⇪", "exit": "ADJ✕"}}


def text(key, layer=""):
    """Short corner legend for a parsed key, or '' for nothing ('●' = this layer's own key)."""
    if key is None or key == "":
        return ""
    if isinstance(key, str):
        return SHORT.get(key, key)
    if key.get("type") in ("trans", "ghost"):
        return ""
    t = str(key.get("t", "")).replace("\n", " ")
    if key.get("type") == "held" or (t == layer and not key.get("h")):
        return "●"
    h = str(key.get("h", ""))
    if t in WITH_HOLD and h in WITH_HOLD[t]:
        return WITH_HOLD[t][h]
    return SHORT.get(t, t)


def physical_keys():
    """Position and rotation of every key, in key units, from the ZMK physical layout."""
    attrs = re.findall(
        r"&key_physical_attrs\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+\(?(-?\d+)\)?\s+(\d+)\s+(\d+)",
        DTSI.read_text())
    keys = []
    for _w, _h, x, y, r, rx, ry in attrs:
        k = {"x": int(x) / 100, "y": int(y) / 100}
        if int(r):
            k.update(r=int(r) / 100, rx=int(rx) / 100, ry=int(ry) / 100)
        keys.append(k)
    return keys


def main():
    parsed = yaml.safe_load((HERE / "charybdis.yaml").read_text())
    layers = parsed["layers"]
    base = layers["BASE"]
    keys = []
    for pos, bkey in enumerate(base):
        b = bkey if isinstance(bkey, dict) else {"t": bkey}
        out = {"t": str(b.get("t", "")), "type": "base"}
        if b.get("h"):
            out["h"] = str(b["h"])
        base_text = text(b)
        for layer, corner in CORNERS:
            c = text(layers[layer][pos], layer)
            if c and c != base_text:
                out[corner] = c
        keys.append(out)

    # Legend key in the empty gap between the halves, above the thumbs.
    keys.append({"t": "BASE", "h": "hold", "tl": "NUM", "tr": "NAV",
                 "bl": "PTR", "br": "ADJ", "type": "legend"})
    layout = physical_keys()
    layout.append({"x": 8, "y": 1.5})

    (HERE / "stacked.yaml").write_text(yaml.safe_dump(
        {"layers": {"Charybdis 4x6 · all layers": keys}}, allow_unicode=True, sort_keys=False))
    (HERE / "stacked-layout.json").write_text(json.dumps(
        {"layouts": {"LAYOUT": {"layout": layout}}}, indent=1))


def fix_svg(path):
    """Lift hold legends off the bottom edge; nudge their tap legend up to make room."""
    svg = Path(path).read_text()

    def lift(group):
        g = group.group(0)
        if ' hold">' not in g:
            return g
        g = re.sub(r'(<text x="0" y=")0(" class="key \w+ tap">)', r"\g<1>-7\2", g)
        return re.sub(r'(<text x="0" y=")-?\d+(" class="key \w+ hold">)', r"\g<1>17\2", g)

    Path(path).write_text(re.sub(r"<g transform[^>]*keypos-\d+\">.*?</g>", lift, svg, flags=re.S))


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--fix-svg":
        fix_svg(sys.argv[2])
    else:
        main()
