# v10 thumb & layer plan

Status 2026-12-25: **decided, test in ZMK Studio first, firmware later.** Nothing is flashed yet.
Pictures are drawn by keymap-drawer from a draft keymap on the real Charybdis geometry.
Red outline = changed vs. today. Lavender = layer key (tap / **hold**), blue = modifier.

## 1. Decisions

| Today (firmware) | v10 |
|---|---|
| ![today](thumbs-today.png) | ![v10](thumbs-v10.png) |

- Cmd far left, Opt and Tab on the lower row as in BastardKB (Option A). **No Opt/Tab swap.**
- **NAV** on Enter (left) and Esc (right). **NUM** on Space (left) and Bksp (right).
- **Cmd mirror**: Del = tap Delete, hold Cmd.
- Shift leaves Space: pinky Shift on both hands (left home edge, right `'` edge).
- **ADJ** = hold a NUM key, then a NAV key (any side). Only while held, no ADJ lock keys.
- **Language key** on Mac = Ctrl+Option+Space (Globe opened Apple Music). PC stays Win+Space.

## 2. ADJ

Pink = hold first (NUM), yellow = then press (NAV).

| Space, then Enter (one thumb) | Space, then Esc |
|---|---|
| ![](adj0.png) | ![](adj1.png) |
| **Bksp, then Enter** | **Bksp, then Esc (one thumb)** |
| ![](adj2.png) | ![](adj3.png) |

NUM must come first: inside NAV, Space and Bksp stay plain keys so Backspace still repeats
and a long Backspace never lands you on the Bluetooth keys of ADJ.

## 3. What changes on NUM and NAV

| | Problem | v10 |
|---|---|---|
| NUM | Enter was on Bksp, which is now the NUM key | tap Enter as usual (firmware) |
| NUM | 0 sits under the right thumb when it holds Bksp | 0 also on the Opt key (Opt stays on S) |
| NUM | Esc key was ADJ | tap = Esc, hold = ADJ |
| NAV | left pinky had Play / Prev instead of Shift / Ctrl | Shift, Ctrl, Opt back on the left edge; Prev Play Next moved to U I O |
| NAV | Enter key was ADJ | tap = Enter |
| BASE | holding Bksp no longer repeats (it is NUM now) | tap then hold quickly = repeat; Opt+Bksp = delete word |

## 4. One hand: which thumb holds the layer

| Hold **Enter** = NAV: left hand alone, right hand on the ball | Hold **Esc** = NAV, as today |
|---|---|
| ![](hEnter.png) | ![](hEsc.png) |
| **Hold Space** = NUM, as today | **Hold Bksp** = NUM: right hand alone, left on trackpad |
| ![](hSpace.png) | ![](hBksp.png) |

## 5. Do normal keys work with the NAV modifiers?

While NAV is held every key gives its NAV version. Green = same as normal, blue = NAV
modifiers, red = NAV's own key (e.g. `` ` `` gives F12), dashed = nothing.

![what keys send while NAV is held](navsends.png)

So NAV modifiers are for **modifier + arrow / Home / End** only. For Cmd+`` ` ``, Cmd+Enter,
Ctrl+Tab... use the normal modifiers, which are on both hands (yellow):

![modifiers without any layer](mods.png)

| | left | right |
|---|---|---|
| Opt | `]` edge (hold), thumb Opt | `[` edge (hold) |
| Ctrl | `=` corner (hold) | `\` corner (hold) |
| Shift | pinky home | `'` edge (hold) |
| Cmd | thumb Cmd | Del (hold) |

The layer trick still works: hold layer, hold modifier, release layer, tap any key.

## 6. Miryoku in a minute

![miryoku thumbs on a Charybdis](thumbs-miryoku.png)

1. Modifiers on the home row of both hands, mirrored. 2. Every thumb key = tap a key, hold a
layer. 3. Layer content on the other hand; the holding hand keeps its modifiers. 4. Hold-only
layers. 5. 36 keys. 6. Shift on index home keys.
We take 2, 3, 4. We skip home-row mods on the normal layer (misfires in fast and Russian typing).
Ideas for later: Caps Word, clipboard keys on NAV.

## 7. ZMK Studio test

Connect: right half on USB, hold Tab + Esc, press left `]` edge key. Then
**Restore Stock Settings**, make the changes, **Save**.

| Layer | Key | Set to |
|---|---|---|
| BASE | Space | Layer-Tap -> NUM, Space |
| BASE | upper inner left (Tab/NUM) | Layer-Tap -> NAV, Enter |
| BASE | Bksp | Layer-Tap -> NUM, Backspace |
| BASE | lower inner left (Enter/Ctrl) | Key Press -> Tab |
| BASE | Del | `enter_ctrl_hold_tap` -> hold Right GUI, tap Delete |
| NAV | upper inner left | Key Press -> Enter |
| NAV | lower inner left | Key Press -> Tab |
| NAV | Del position | `enter_ctrl_hold_tap` -> hold Right GUI, tap Delete |
| NUM | upper inner left | Momentary Layer -> ADJ |
| NUM | Opt position | Key Press -> Keypad 0 |
| NUM | Lang (left pinky home) | Key Press -> Space + Left Control + Left Alt |

Leave alone: Cmd, Opt, Esc/NAV on BASE; Space and Bksp on NAV.
In the test, ADJ = Space or Bksp, then Enter or Esc - same as the final design.
After saving, Studio unlock = hold Space + Esc, press left `]` edge key.

Studio can't do: the real ADJ rule, tap Enter / tap Esc while a layer is held, removing the
ADJ lock keys, the NAV pinky Shift/Ctrl. These come with the firmware.

## 8. Firmware (when the test feels right)

One build: everything above, ADJ as a conditional layer, `LANG_MODE8 1`, redrawn charts.
Keymap only, so flash the **right half only**, then **Restore Stock Settings** once so old
Studio edits stop overriding it.

## 9. All layers of the v10 draft

![v10 draft boards](boards-v10.png)
