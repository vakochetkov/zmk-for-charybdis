# v10 plan - full discussion (2026-12-25/26)

The short, final version is in [README.md](README.md). This file keeps the reasoning.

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
- **Thumb keys work the same on every layer.** NAV and NUM thumbs copy the normal thumbs;
  NUM only adds two 0 keys.
- **ADJ** = any NUM key + any NAV key, **in any order**, any side. Only while held, no ADJ lock keys on NUM and NAV.
- **Language key** on Mac = Ctrl+Option+Space (Globe opened Apple Music). PC stays Win+Space.

## 2. ADJ

Hold one key of a pair, then the other, **in either order** - 8 ways, all give ADJ:

| Space + Enter (one thumb) | Space + Esc |
|---|---|
| ![](adj0.png) | ![](adj1.png) |
| **Bksp + Enter** | **Bksp + Esc (one thumb)** |
| ![](adj2.png) | ![](adj3.png) |

How: the key you press second is a Layer-Tap (tap = its normal key, hold = ADJ):

| holding | Space / Bksp | Enter / Esc |
|---|---|---|
| NUM (Space or Bksp) | - | Enter / Enter (option b) **hold = ADJ** |
| NAV (Enter or Esc) | Space / Bksp **hold = ADJ** | - |

Cost: inside NAV, holding Bksp gives ADJ instead of repeating (tap then hold quickly still
repeats). Careful: ADJ's left home row is BT prev / BT next / USB / BLE, right under the arrows.

## 3. What changes on NUM and NAV

Finger keys of both layers stay exactly as today. Only the ADJ lock keys go (`T` on NUM, `Y` on NAV).

**NAV thumbs** = the normal thumbs (Enter, Tab, Del/Cmd added); Space and Bksp also hold ADJ.

**NUM thumbs** = the normal thumbs, except Opt and Del/Cmd give **0**
(Opt and Cmd are still on the NUM left home row). **Decided: option b** - inside NUM the Esc
key types Enter, so the right thumb has Enter while the left holds Space.

| NUM thumbs today | NUM thumbs v10 (option b) |
|---|---|
| ![](num-today.png) | ![](num-b.png) |

Other effects:

| | Change | Note |
|---|---|---|
| BASE | holding Bksp no longer repeats (it is NUM now) | tap then hold quickly = repeat; Opt+Bksp = delete word |
| NUM | Enter no longer on the Bksp position | Enter is on the Enter key and the Esc key |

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
| NAV | upper inner left (ADJ) | Key Press -> Enter |
| NAV | lower inner left | Key Press -> Tab |
| NAV | Del position | `enter_ctrl_hold_tap` -> hold Right GUI, tap Delete |
| NAV | Space | Layer-Tap -> ADJ, Space |
| NAV | Bksp | Layer-Tap -> ADJ, Backspace |
| NAV | `Y` (ADJ lock) | None |
| NUM | Cmd position, Space, lower inner left, Bksp position | Transparent |
| NUM | upper inner left | Layer-Tap -> ADJ, Enter |
| NUM | Esc position (ADJ) | Layer-Tap -> ADJ, Enter |
| NUM | Opt position | Key Press -> Keypad 0 |
| NUM | `T` (ADJ lock) | None |
| NUM | Lang (left pinky home) | Key Press -> Space + Left Control + Left Alt |

Leave alone: Cmd, Opt, Esc/NAV on BASE; 0 on NUM Del position;
all finger keys except `T`, `Y` and Lang.
After saving, Studio unlock = hold Space + Esc, press left `]` edge key.
Everything in this plan can be done in Studio.

## 8. Firmware (when the test feels right)

One build: everything above, `LANG_MODE8 1`, redrawn charts.
Keymap only, so flash the **right half only**, then **Restore Stock Settings** once so old
Studio edits stop overriding it.

## 9. All layers of the v10 draft

![v10 draft boards](boards-v10.png)
