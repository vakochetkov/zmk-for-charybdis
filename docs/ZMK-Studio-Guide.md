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

Studio only answers on the connection the keyboard is **typing on** right now. The host keys
(ADJ + number row) switch typing to Bluetooth and the keyboard remembers that, so with the USB cable
plugged in, the serial port appears but Studio gets no answer: "Failed to connect to the chosen device".
The left Studio key below fixes that by switching typing to USB first.

1. Plug the right half in by USB. Keep the left half switched on, so you can test changes on both halves.
2. On the keyboard, hold the **Tab** thumb (lower inner left, NUM on hold) and the **Esc** thumb (upper right, NAV on hold); any NUM thumb + any NAV thumb works to reach the ADJ layer, then press the
   outer key of the Q row on the **left** (`]` on the base layer). This switches typing to USB and unlocks Studio.
3. Open <https://zmk.studio>, choose **USB** and pick the keyboard's serial port in the browser's list.
4. When you are done, press a host key (ADJ + number row) to go back to Bluetooth.

The keyboard locks again after 10 minutes without Studio activity. Unlock it again with the same key,
or with the right outer Q-row key on ADJ (`[` on the base layer), which only unlocks.

### Over Bluetooth instead

Studio also works over Bluetooth, with no cable: choose **Bluetooth** instead of USB in Studio.
The computer must be the one the keyboard is typing on. Unlock with the **right** Studio key
(ADJ + right outer Q-row key), which leaves typing on Bluetooth.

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

- **"Failed to connect to the chosen device" although the serial port is listed:** the keyboard is typing over
  Bluetooth. Press the left Studio key (ADJ + left outer Q-row key), then **reload the Studio page** and connect again.
  After a failed attempt Studio keeps the port open, so a retry without reloading fails with "The port is already open"
  ([zmk-studio#181](https://github.com/zmkfirmware/zmk-studio/issues/181)).
- **On Windows:** close any other program that may hold the COM port (serial terminals, Arduino IDE, the Studio desktop
  app in another window). Only one program can open it.
- **Two serial ports listed:** only a debug build with USB logging has two. Studio works on one of them; try the other.
- **No serial port listed:** the cable may be charge-only, the left half may be plugged in instead of the right,
  the browser may not be Chromium-based, or on Linux you may need the `dialout` group.
- **Studio says locked:** press Studio Unlock on the keyboard again (ADJ + outer Q-row key).
- **A key no longer works and you can't fix it in Studio:** use Restore Stock Settings, or flash `settings_reset`
  and then the firmware again.

### Why it happened (for reference)

ZMK v0.3.0 starts the Studio connection on the transport of the selected output only
(`refresh_selected_transport()` in `app/src/studio/rpc.c`). When both USB and Bluetooth are connected,
the output follows the last `&out` choice, and the host keys choose Bluetooth.
