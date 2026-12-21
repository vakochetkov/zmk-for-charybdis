# ZMK Studio: a beginner's guide for this keyboard

ZMK Studio lets you change what each key does from a browser, without rebuilding the firmware.
Changes take effect immediately and are stored in the keyboard's own memory.

## What you need

- The **right half** connected to the computer with a **data** USB-C cable. Studio only works through
  the right half, because it is the main half and the left half just reports its keys to it.
- **Chrome, Edge or another Chromium browser** at <https://zmk.studio>. Safari and Firefox can't open
  serial ports. There is also a desktop app, linked from the same page.
- On Linux, your user may need to be in the `dialout` group to open the port.

## Connect and unlock

1. Plug the right half in by USB. Keep the left half switched on, so you can test changes on both halves.
2. Open <https://zmk.studio> and choose **USB**. Pick the keyboard's serial port in the browser's list.
3. Studio says the keyboard is **locked**. That is deliberate: a website can't change your keyboard unless
   you are physically there.
4. Unlock it on the keyboard: hold **Enter + Esc** (the two inner thumb keys) to reach the ADJ layer, then press
   the outer key of the Q row, on either side. On the base layer these are `]` (left) and `[` (right).
5. The keyboard locks again after 10 minutes without Studio activity. Unlock it the same way.

## Change a key

1. Pick a **layer** in the list on the left, for example BASE.
2. Click a key on the picture.
3. Choose a **behavior** and its parameters. The common ones are:
   - **Key Press**: types one key, optionally with modifiers (for example Cmd + C).
   - **Mod-Tap**: one key on a tap, a modifier while held.
   - **Layer-Tap**: one key on a tap, a layer while held.
   - **Momentary Layer**: a layer while held. **Toggle Layer**: switches a layer on and off.
   - **Mouse Key Press**: mouse buttons.
   - **Transparent**: uses whatever the layer below has. **None**: does nothing.
4. The change works straight away, so try it.
5. Click **Save** to keep it after the keyboard restarts. **Discard** throws away unsaved changes.

This keymap also has behaviors of its own, shown by their internal names. For example,
`space_shift_hold_tap` is Space on a tap and Shift while held, and `edge_hold_tap` is the outer keys with Ctrl or Shift on hold.
Their timings can only be changed in the keymap file.

## Rules for this keyboard

- **Don't add, remove or reorder layers.** The trackball uses layers 7 (SCROLL) and 8 (SNIPE) by number,
  and the Mac/PC mode switches layers 2, 6, 9 and 10 by number. Renaming a layer is fine.
- Studio can't create new hold-taps, macros or combos, and can't change timings. Those need the keymap file and a rebuild.
- Keep a working way to reach ADJ, Studio Unlock and Bootloader. If you lose them, the physical button still
  restarts the half (one press) or enters the bootloader (two quick presses).

## Studio changes and firmware updates

Studio edits are saved on the keyboard **on top of** the keymap built into the firmware:

- Flashing new firmware **keeps** your Studio edits. Key positions you changed in Studio keep the Studio version,
  even if the new firmware's keymap file changed them.
- **Restore Stock Settings** (in Studio's menu) drops all Studio edits and goes back to the keymap in the firmware.
  Flashing `settings_reset` does the same, but also forgets all Bluetooth pairings.
- The printed chart in `keymap-drawer/` is made from the keymap file, so it doesn't show Studio edits.

A good workflow is to try an idea in Studio. Once you like it, copy it into `config/charybdis.keymap`,
push, flash the new firmware, then use Restore Stock Settings. That way the repository, the chart and the keyboard all match.

## If something goes wrong

- **No serial port listed:** the cable may be charge-only, the left half may be plugged in instead of the right,
  the browser may not be Chromium-based, or on Linux you may need the `dialout` group.
- **Studio says locked:** press Studio Unlock on the keyboard again (ADJ + outer Q-row key).
- **A key no longer works and you can't fix it in Studio:** use Restore Stock Settings, or flash `settings_reset`
  and then the firmware again.
