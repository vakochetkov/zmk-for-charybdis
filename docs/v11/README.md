# v11 layout: Shift back on the thumbs

Decided 2026-12-29. Applied to the firmware (config/charybdis.keymap). Keymap only: if the left half already runs
firmware from this branch, flash the right half only; coming from `main-20250226`, flash both halves (sleep and
battery settings). Then ZMK Studio **Restore Stock Settings** once.

## Thumbs

```
v10:  [Cmd] [Space/NUM]   [Enter/NAV]    [Esc/NAV] [Bksp/NUM]
       [Opt] [Tab]                              [Del/Cmd]

v11:  [Cmd] [Space/Shift] [Enter/NAV]    [Esc/NAV] [Bksp/Shift]
       [Opt] [Tab/NUM]                          [Del/NUM]
```
`x/Y` = tap x, hold Y.

Thumb keys work the same on every layer; only these change:

```
NUM held:  [ ▽ ] [ ▽ ] [ ▽ ]    [0/NAV] [ ▽ ]
            [ ▽ ] [NUM]               [NUM]
```
`▽` = same as BASE. NAV held: all thumbs as on BASE.

## Why

- Shift on Space and Bksp again, as on Ergonaut One (Space/LShift, Bksp/RShift; Tab/RSE and Del/RSE there).
- NUM moves to Tab and Del, the keys that had no hold function. This keeps both inner upper keys free for Shift.
- ADJ = any NUM thumb + any NAV thumb, held, in either order. Since 2026-12-30 a conditional layer
  (NUM + NAV = ADJ): let go of either thumb and ADJ turns off. Before, ADJ stayed on while the second
  thumb was held, even after the first was let go (review finding).
- 0 only on the right thumb (BastardKB 4x6 LOWER also has 0 on the right thumb only). With left Tab/NUM held,
  the right hand types the whole number.

## Timing

- Space/Shift (`space8`): balanced, 200 ms, quick-tap 0. Tap then hold = Shift (". The").
- Bksp/Shift (`bksp8`): balanced, 200 ms, quick-tap 150. Tap then hold = repeat Bksp.
- Layer keys (`&lt`): balanced, 200 ms, quick-tap 150.
- Ergonaut One for comparison: `&mt` hold-preferred, 200 ms, quick-tap 200. Balanced is a bit safer
  against fast rolls (Shift only when another key is pressed and released while held).

## Accepted costs

- Hold Tab, Del or Bksp no longer repeats (only tap-then-hold on Bksp does).
- No Cmd on the right thumb (Del/Cmd is gone).
- Left pinky key stays plain Shift for now; maybe Ctrl later, as on Ergonaut One.

## Compared with BastardKB 4x6 (vendor keymap)

```
BastardKB:  [Cmd] [Space] [LOWER]      [RAISE] [Enter]
             [Alt] [Bksp]                    [Del]
```
Same: Cmd, Space, Opt/Alt, Del positions. Different: Enter on the left thumb, Bksp on the right,
Esc and Tab on thumbs, Shift on hold. BastardKB turns the other thumbs off on LOWER; ours keep working.
