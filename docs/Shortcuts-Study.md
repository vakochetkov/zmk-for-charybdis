# Shortcuts and thumb cluster study (towards v10)

Draft for discussion, based on the first day with the v9 firmware.
Nothing here is in the firmware yet. The interactive version, with live comparison against BastardKB,
Ergonaut One and your own thumb variant, is `Shortcuts-Study.html`.

Feedback this study answers:

1. Shift on Space is needed. Pinky Shift in shortcuts is awkward.
2. Cmd+Tab and other commands feel clumsy.
3. ZMK Studio did not connect over USB (separate topic, see the end).
4. Layer keys and Enter are too far. The lower thumb keys are easier than the far corners.
5. Pinky use in general is clumsy compared with thumb + home row. Shortcuts on Mac, Linux and Windows
   should be fast, and close to Ergonaut One or regular keyboard habits.
6. NAV needs cross-platform editing: delete word and delete line (⌥⌫, ⌘⌫ on Mac), and similar.

## 1. Thumb key names

```
          left half                         right half
     [L1]   [L2]   [L3]                  [R1]   [R2]
            [L4]   [L5]                  [R3]
   (L1 = far left, L3 = inner)        (R1 = inner, R2 = far right)
```

| Key | v9 (now) | Ergonaut One (3+3 thumbs) | BastardKB default |
|---|---|---|---|
| L1 | Cmd | Tab / RAISE | Cmd (GUI) |
| L2 | Space / Shift | Space / Shift | Space |
| L3 | Enter / NUM | Enter / LOWER | LOWER |
| L4 | Alt (Option) | - | Alt |
| L5 | Tab / Ctrl | - | Backspace |
| R1 | Esc / NAV | Esc / LOWER | RAISE |
| R2 | Backspace | Backspace / **Shift** | Enter |
| R3 | Delete | Del / RAISE | Delete |

Ergonaut One also had the modifiers on the outer pinky columns: Cmd/`]`, Ctrl/`` ` `` and Alt/`-` on the left, mirrored on the right.
On the Charybdis key well those outer columns are a longer reach than on the flat Ergonaut, which explains feedback 5.

Facts from the comparison:

* **BastardKB puts its layer keys exactly where v9 has NUM and NAV (L3, R1).** It feels easier there
  because Enter is a plain key on the right thumb, and Tab and Esc are on the pinky. Not because the layer keys are better placed.
* **Ergonaut had Shift on both thumbs** (Space and Backspace). v9 has it only on the left one.

## 2. Root cause

**In v9 every modifier and Enter are on the left thumb**: Cmd, Space/Shift, Enter/NUM, Alt, Tab/Ctrl.
Any shortcut that needs two of them asks one thumb to hold one key and press another:

| Shortcut | Why it is common | v9 keys | Problem |
|---|---|---|---|
| Shift+Enter | new line in chats, Slack, AI tools | L2 hold + L3 | one thumb, two keys |
| Cmd/Ctrl+Enter | send, submit, run cell | L1 + L3 | one thumb, two keys |
| Cmd+Shift+Z / T / P | redo, reopen tab, command palette | L1 + L2 hold | one thumb, two keys, or pinky Shift |
| Cmd+Tab / Alt+Tab | switch apps | L1 + L5 tap / L4 + L5 tap | one thumb, two keys |
| Shift+Tab | back in forms, outdent | L2 hold + L5 tap | one thumb, two keys |
| Ctrl+Tab | next tab | L5 hold + L5 tap | **same key** |
| Cmd+Space | Spotlight or Raycast | L1 + L2 | one thumb, two keys |
| Ctrl+Cmd+Q, Cmd+Opt+Esc | lock, force quit | L5+L1, L1+L4 | one thumb, two keys |

The right thumb has only Esc/NAV, Backspace and Delete, so it can't help.
Every workaround goes through the pinky, which is the complaint in feedback 1 and 5.

### Other issues found

* **Russian typing can misfire.** In the Russian layout `'` is the letter **э**, and it is Shift on hold (balanced, 185 ms).
  If you press э and then the next letter before letting go of э, you get a capital letter and no э.
  Fast typing does this all the time. `[` and `]` are **х** and **ъ** and give Alt on hold. These are safer (tap-preferred, 180 ms)
  but can still trigger on a slow press.
* **Cmd+click is impossible on Mac.** PTR is held with the pinky on Z, and PTR's Cmd is on A, which is also the pinky.
  On PC, Ctrl is on D (middle finger), so Ctrl+click works.
* **Windows and Linux have no delete-to-line-start or delete-to-line-end key.** It has to be a macro (select to line start or end, then delete).
* **Home and End on a Mac** scroll instead of moving the cursor in most apps. Only the PC side of NAV row 3 is useful.
* **Terminals are their own world** on every system: Ctrl+W (delete word), Ctrl+U (delete to line start),
  Ctrl+K (delete to line end), Ctrl+A / Ctrl+E (line start / end). Editor shortcuts such as ⌥⌫ work in shells
  only if the terminal is set up for them (Terminal.app "Use Option as Meta", iTerm2 "Option as Esc+").

## 3. Rules for the redesign

1. **No two keys on one thumb.** The left thumb holds at most one modifier, and the key it combines with is a finger or the right thumb.
2. **Shift on both thumbs** (Ergonaut habit): one to hold, the other hand presses the key.
3. **Enter on the right thumb.** Shift+Enter and Cmd+Enter then work with two thumbs.
4. **One "shortcut key" spot on every system**: Cmd on Mac, Ctrl on PC (the swap discussed earlier).
5. **Shortcuts with the left hand alone** while the right hand is on the trackball: copy, paste, undo, close tab, save and find.
   They are all left-hand letters, so the shortcut key belongs on the left thumb.
6. **Semantic NAV keys**: one key does "delete word" and sends the right shortcut for the system.
   The existing PC copy of NAV (PCNAV) does this already for word and line jumps, so it is the same mechanism.
7. **No hold function on letters** used in the Russian layout (`'` `[` `]` `;` `,` `.` `` ` ``).
8. **Layer keys on the lower thumb keys** (feedback 4), one per hand, so ADJ = both lower keys.
9. **Fewer pinky holds.** Pinky modifiers stay only as spares.

Rejected: **home-row modifiers on BASE** (hold A/S/D/F for modifiers). They fit "thumb + home row",
but the reliable setup only accepts a modifier from the opposite hand. Cmd+C with the left hand alone would then
be impossible while the right hand is on the ball. They also add timing misfires to two languages.
v9 already has home-row modifiers on the NUM, NAV and PTR layers, where they are safe.

## 4. Draft v10 thumbs

Assumption until you rank the keys: lower keys (L4, L5, R3) and L2 are the easiest.
The inner (L3, R1) and outer (L1, R2) upper keys are harder.

```
               left half                                   right half
  [L1 Ctrl]   [L2 Space / ⇧]   [L3 Opt/Alt]          [R1 Bksp / ⇧]   [R2 Enter]
              [L4 Cmd]         [L5 Tab / NUM]        [R3 Esc / NAV]
  PC mode:  L1 = Win, L4 = Ctrl (shortcut key always on L4)
```

* **L4 Cmd**: the shortcut key, on the easy lower key right under Space. On PC mode it sends Ctrl.
* **L5 Tab/NUM, R3 Esc/NAV**: layers on the lower keys. ADJ = hold both.
* **R1 Backspace/Shift**: Ergonaut's second Shift. A quick tap and then a hold still repeats Backspace.
* **R2 Enter**: plain key, right hand, as on BastardKB.
* **L1 Ctrl**: real Ctrl on Mac for terminals, Ctrl+Tab and Rectangle. Win on PC.
* **L3 Option/Alt**: least used modifier, on a harder key.
* **Delete** leaves the thumbs. It goes on NAV, which also gets the semantic delete keys.
* **`'` (э) becomes a plain key.** Right Shift is now on R1.

Alternative, closer to BastardKB: plain layer keys (no tap function), Enter on R2, Backspace/Shift on R3, NAV on R1.
Which one is right depends on your thumb ranking.

## 5. Draft v10 NAV (hold R3; left hand moves, right hand holds modifiers)

Every key below sends the right shortcut for the system (Mac / PC), as word jumps do now.

```
             outer       Q            W            E            R            T
  row 1      Doc start   Line start   Word ←       Word →       Line end     Page Up
  row 2      Doc end     ←            ↑            ↓            →            Page Down
  row 3      Delete      Del ⇤ line   Del ← word   Del word →   Del line ⇥   Backspace
  thumbs     L1 Ctrl  L2 Shift (select)  L3 Opt  L4 Cmd  L5 App switcher
```

Pattern: row 1 moves, the key under it in row 3 deletes over the same distance.

| Key | Mac | Windows / Linux |
|---|---|---|
| Line start / end | ⌘← / ⌘→ | Home / End |
| Word ← / → | ⌥← / ⌥→ | Ctrl+← / Ctrl+→ |
| Doc start / end | ⌘↑ / ⌘↓ | Ctrl+Home / Ctrl+End |
| Del ← word | ⌥⌫ | Ctrl+Backspace |
| Del word → | ⌥⌦ | Ctrl+Delete |
| Del ⇤ line | ⌘⌫ | macro Shift+Home, Backspace |
| Del line ⇥ | macro ⌘⇧→, ⌫ | macro Shift+End, Delete |
| App switcher | holds ⌘, taps Tab | holds Alt, taps Tab |

Selecting: NAV + L2 (Shift) + any motion key. J (Shift) on the right still works too.

When the cursor is already at the end of a line, the "Del line ⇥" macro deletes the line break (like Ctrl+K in Emacs).
When it is at the start, "Del ⇤ line" deletes the character before.

**Right hand on NAV** (draft): J K L ; keep Shift, Ctrl, Alt, Cmd.
Free keys can take semantic window and tab keys:

| Key | Mac | Windows | Note |
|---|---|---|---|
| Previous / next tab | ⌘⇧[ / ⌘⇧] | Ctrl+PgUp / Ctrl+PgDn | Browsers, VS Code, terminals |
| Back / forward | ⌘[ / ⌘] | Alt+← / Alt+→ | Browsers, Finder, Explorer |
| Window left / right / maximize | ⌃⌥⌘ ← → ↑ (your Rectangle setup) | Win+← → ↑ | |
| Desktop left / right | ⌃← / ⌃→ | Win+Ctrl+← / → | GNOME uses Super+PgUp / PgDn |
| Launcher | ⌘Space | Win | Spotlight, Raycast |

Media and brightness keys stay on the right edge. They move only if the space is needed.

### App switcher (feedback 2)

Hold NAV (right thumb) and tap L5 (left thumb). The first tap holds Cmd (Alt on PC) and presses Tab.
Each later tap moves to the next app. The arrows on the left hand work in the switcher, and releasing NAV picks the app.
This is the "swapper" behavior, from the module `dhruvinsh/zmk-tri-state` (21 stars, used by several public ZMK keymaps).
It would be pinned like the trackball driver, and has to be checked against ZMK v0.3 in CI.

Option without a module: hold Cmd (L4), hold NAV (R3), and tap a Tab key placed on the NAV left-hand side. It works, but it needs three things held at once.

## 6. Two or more modifiers (rare shortcuts)

Hold the layer, hold the modifiers on its home row, let go of the layer, then press the key.
A key that is held keeps what it was pressed as, even after the layer is gone.
This already works in v9:

* Cmd+Opt+I (developer tools): hold NUM, hold A (Cmd) + S (Opt), let go of NUM, press I.
* Ctrl+Cmd+Q (lock): hold NAV, hold K (Ctrl) + ; (Cmd), let go of NAV, press Q.

## 7. Shortcut list: v9 compared with the v10 draft

✅ comfortable, same on both systems · ⚠️ works but awkward or differs between systems · ❌ one thumb on two keys, or not possible

| Action | Mac | Windows / Linux | v9 | v10 draft |
|---|---|---|---|---|
| Copy, paste, cut, undo, select all, save, find, new/close tab | ⌘+key | Ctrl+key | ⚠️ L1 (far); PC uses L5, a different thumb key | ✅ L4 + key, both systems |
| ⌘P, ⌘L, ⌘K, ⌘/, ⌘, (right-hand letters) | ⌘+key | Ctrl+key | ⚠️ as above | ✅ L4 + key |
| Redo | ⌘⇧Z | Ctrl+Y / Ctrl+⇧Z | ❌ / pinky ⚠️ (PTR B ✅) | ✅ L4 + R1⇧ + Z, or PTR B |
| Reopen tab, command palette | ⌘⇧T, ⌘⇧P | Ctrl+⇧T, Ctrl+⇧P | ❌ / pinky ⚠️ | ✅ L4 + R1⇧ + key |
| New line in chat | ⇧Enter | ⇧Enter | ❌ L2 + L3 | ✅ L2⇧ + R2 |
| Send / submit | ⌘Enter | Ctrl+Enter | ❌ L1 + L3 | ✅ L4 + R2 |
| Shift+Tab | ⇧Tab | ⇧Tab | ❌ L2 + L5 | ✅ R1⇧ + L5 |
| Switch app | ⌘Tab | Alt+Tab | ❌ L1 + L5 | ✅ NAV + L5 (switcher) |
| Next / previous tab | ⌘⇧] or ⌃Tab | Ctrl+PgDn | ❌ | ✅ NAV key |
| Launcher | ⌘Space | Win | ❌ L1 + L2 | ✅ NAV key (PC: L1 tap) |
| Word / line / document jumps | ⌥←, ⌘← … | Ctrl+←, Home … | ✅ NAV | ✅ NAV |
| Select by word or line | +⇧ | +⇧ | ✅ NAV + J | ✅ NAV + L2 or J |
| Delete word ← / → | ⌥⌫ / ⌥⌦ | Ctrl+⌫ / Ctrl+Del | ⚠️ different thumbs per system | ✅ NAV X / C |
| Delete to line start / end | ⌘⌫ / ⌘⇧→⌫ | none (macro) | ❌ on PC | ✅ NAV Z / V |
| Back / forward | ⌘[ / ⌘] | Alt+← / → | ⚠️ pinky `[`; PTR mouse buttons | ✅ NAV key; PTR mouse buttons |
| Window halves, maximize | Rectangle ⌃⌥⌘+arrow | Win+arrow | ⚠️ three right fingers + arrow | ✅ NAV key |
| Desktops | ⌃← / ⌃→ | Win+Ctrl+← / → | ⚠️ | ✅ NAV key |
| Terminal Ctrl+C/D/R/W/U/K/A/E | ⌃ | Ctrl | ✅ L5 | ✅ L1 on Mac; L4 on PC (it is the PC Ctrl) |
| Linux terminal copy / paste | - | Ctrl+⇧C / V | ❌ / pinky | ✅ L4 + R1⇧ + C |
| Screenshot | ⌘⇧4 | Win+⇧S | ⚠️ | ✅ L4 + R1⇧ + 4 / L1 + R1⇧ + S |
| Lock screen | ⌃⌘Q | Win+L | ❌ | ⚠️ section 6 trick, or a key on ADJ |
| Developer tools | ⌘⌥I | F12 | ❌ | ⚠️ F12 on NAV, or section 6 trick |
| Move line up / down (VS Code) | ⌥↑ / ⌥↓ | Alt+↑ / ↓ | ✅ L4 + NAV | ✅ L3 + NAV |
| Cmd/Ctrl+click, Shift+click | ⌘/⇧ click | Ctrl/⇧ click | ❌ Cmd on Mac; ✅ others | ✅ if PTR puts the shortcut key on D |
| Same-app windows | ⌘` | - | ⚠️ | ⚠️ L4 + `` ` `` |
| Quit app | ⌘Q | Alt+F4 | ✅ / ⚠️ | ✅ / ⚠️ |

## 8. PTR adjustments

* Put the shortcut key on **D** (Cmd on Mac, Ctrl on PC), Alt on S and Shift on F, so the pinky can keep holding Z.
* Keep the clicks on the left thumbs. Check that they still make sense once Cmd moves to L4.
* Possible later: an automatic mouse layer that turns on when the ball moves (no Z hold). That changes how clicking works and is a separate decision.

## 9. ZMK Studio over USB (feedback 3)

The right half has Studio over USB (`studio-rpc-usb-uart`). Checks:

1. Plug the cable into the **right** half, and use a data cable.
2. With only the right half plugged in, a serial port should appear:
   `ls /dev/cu.usbmodem*` (macOS), `ls /dev/ttyACM*` (Linux, also needs the `dialout` group), or a COM port in Device Manager (Windows).
3. No port: the cable, or the right half doesn't have the Studio firmware.
   Port present: use Chrome or Edge (Firefox and Safari can't connect) or the Studio desktop app.
4. For a closer look: an extra CI download of the right half with USB logging (`zmk-usb-logging`), read with `tio` or `screen`.

## 10. Open questions

1. Rank the 8 thumb keys from easiest to hardest (L1–L5, R1–R3 as in section 1).
2. Does holding Space give Shift on your board now (is the right half on the latest firmware)?
3. App switcher: module (`zmk-tri-state`) or the three-key version without a module?
4. NAV: is the row-1-moves / row-3-deletes pattern good? Which window and tab keys do you use daily?
5. `[` `]` `=` `\`: keep their hold modifiers as spares, or make them plain keys like `'`?
6. Linux desktop: GNOME, KDE or other (workspace keys differ)?
