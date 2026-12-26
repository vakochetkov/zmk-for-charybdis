# v10 layout

Final plan, 2026-12-26. **Applied to the firmware** (config/charybdis.keymap); flash the right half.
Reasoning and alternatives: [discussion.md](discussion.md).

## Thumbs

| Today | v10 |
|---|---|
| ![today](thumbs-today.png) | ![v10](thumbs-v10.png) |

Thumb keys work the same on every layer:

```
          far-left  Space      Enter      Esc        Bksp       lower-left lower-inner  Del
BASE      Cmd       Space/NUM  Enter/NAV  Esc/NAV    Bksp/NUM   Opt        Tab          Del/Cmd
NAV       Cmd       Space/ADJ  Enter/NAV  Esc/NAV    Bksp/ADJ   Opt        Tab          Del/Cmd
NUM       Cmd       Space/NUM  Enter/ADJ  Enter/ADJ  Bksp/NUM   0          Tab          0
```
`x/Y` = tap x, hold Y.

## Other changes

- **ADJ** = hold any NUM key + any NAV key, in either order. Only while held.
- ADJ lock keys removed: `T` on NUM, `Y` on NAV.
- Shift is no longer on Space: use pinky Shift (left home edge, right `'` edge).
- Mac language key = Ctrl+Option+Space (Globe opened Apple Music). PC stays Win+Space.
- Inside NAV, holding Bksp gives ADJ instead of repeat (tap then hold quickly still repeats).
- All finger keys stay as they are.

![v10 layers](boards-v10.png)

Red outline = changed vs. today's firmware.

## Try it in ZMK Studio

Not needed once the v10 firmware is flashed - kept for reference.

1. Right half on USB. Hold Tab + Esc, press the left `]` edge key (USB + unlock).
2. In Studio: **Restore Stock Settings**.
3. Make these changes:

| Layer | Key | Set to |
|---|---|---|
| BASE | Space | Layer-Tap -> NUM, Space |
| BASE | upper inner left (Tab/NUM) | Layer-Tap -> NAV, Enter |
| BASE | Bksp | Layer-Tap -> NUM, Backspace |
| BASE | lower inner left (Enter/Ctrl) | Key Press -> Tab |
| BASE | Del | `enter_ctrl_hold_tap` -> hold Right GUI, tap Delete |
| NAV | Space | Layer-Tap -> ADJ, Space |
| NAV | upper inner left (ADJ) | Key Press -> Enter |
| NAV | Bksp | Layer-Tap -> ADJ, Backspace |
| NAV | lower inner left | Key Press -> Tab |
| NAV | Del position | `enter_ctrl_hold_tap` -> hold Right GUI, tap Delete |
| NAV | `Y` | None |
| NUM | far-left, Space, lower inner left, Bksp positions | Transparent |
| NUM | upper inner left | Layer-Tap -> ADJ, Enter |
| NUM | Esc position (ADJ) | Layer-Tap -> ADJ, Enter |
| NUM | lower-left (Opt position) | Key Press -> Keypad 0 |
| NUM | `T` | None |
| NUM | Lang (left pinky home) | Key Press -> Space + Left Control + Left Alt |

4. **Save**.

From now on, Studio unlock = hold Space + Esc, press the left `]` edge key.

## Firmware (after the test)

One build with everything above plus `LANG_MODE8 1`, and redrawn charts.
Keymap only: flash the **right half only**, then **Restore Stock Settings** once.
