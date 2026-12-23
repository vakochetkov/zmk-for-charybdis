# Layout decisions and reasoning

A running log of why the keymap looks the way it does, so a later session (or a later you) can pick up
without re-deriving it. Newest decisions are at the top of each section. Dates are absolute.

Related files:
- `config/charybdis.keymap`: the keymap itself.
- `docs/Charybdis-04.html` … `Charybdis-09.html`, `Charybdis-Guide-09.pdf`: the owner's own design history up to v9.
- `docs/Shortcuts-Study.md` and `docs/Shortcuts-Study.html`: the thumb/shortcut study after the first day with v9,
  with a live comparison against BastardKB, Ergonaut One and drafts (2026-12-22).
- `docs/ZMK-Studio-Guide.md`: Studio how-to and troubleshooting.
- `keymap-drawer/charybdis.png`, `keymap-drawer/stacked.png`: printable charts, redrawn by CI on every keymap change.

## Starting point and constraints

- **Hardware:** Charybdis 4x6 (Vzhao-L `main-20250226`), nice!nano v2 halves, right half is the central with the
  PMW3610 trackball. No RGB, no encoders. Thumbs: 5 on the left, 3 on the right (the ball takes the rest).
- **Muscle memory to keep:** Ergonaut One (the owner's previous keyboard, 3x6 + 3 thumbs) and regular keyboards.
- **Hosts:** Mac first, also Windows/Linux. Mac/PC mode follows the Bluetooth profile (BT1, BT2 = PC; BT3 = Mac).
- **Russian typing.** This decides more than anything else. On Windows Russian (and Mac "Russian – PC"):
  `` ` `` = ё, `[` = х, `]` = ъ, `;` = ж, `'` = э, `,` = б, `.` = ю, `/` = period (Shift = comma).
  On Mac "Russian": `\` = ё, `` ` `` = `]`/`[`, period and comma are Shift+7 / Shift+6
  (checked against Unicode CLDR keyboard data). **Every Cyrillic letter must be a plain key on the main layer.**

Thumb names used everywhere:

```
          left half                         right half
     [L1]   [L2]   [L3]                  [R1]   [R2]   (ball)
            [L4]   [L5]                  [R3]
   (L1 = far left, L3 = inner)        (R1 = inner, R2 = next to the ball)
```

## Current main layer (v09 + Tab/Enter swap, 2026-12-23)

```
╭─────┬─────┬─────┬─────┬─────┬─────╮   ╭─────┬─────┬─────┬─────┬─────┬─────╮
│ ` ё │  1  │  2  │  3  │  4  │  5  │   │  6  │  7  │  8  │  9  │  0  │  -  │
│]ъ/Al│  Q  │  W  │  E  │  R  │  T  │   │  Y  │  U  │  I  │  O  │  P  │[х/Al│
│Shift│  A  │  S  │  D  │  F  │  G  │   │  H  │  J  │  K  │  L  │ ; ж │'э/Sh│
│=/Ctl│Z/PTR│  X  │  C  │  V  │  B  │   │  N  │  M  │ , б │ . ю │ / . │\/Ctl│
╰─────┴─────┴─────┴─────┴─────┴─────╯   ╰─────┴─────┴─────┴─────┴─────┴─────╯
 thumbs:  L1 Cmd   L2 Space/Shift   L3 NUM/Tab      R1 NAV/Esc   R2 Bksp
                   L4 Alt           L5 Ctrl/Enter   R3 Del
 "x/Y" = tap x, hold Y.   ADJ = hold L3 + R1.
```

## Decisions

### 2026-12-23: keep the v09 finger keys; only swap Tab and Enter on the thumbs

- **Decided:** L3 = tap Tab / hold NUM (was Enter), L5 = tap Enter / hold Ctrl (was Tab). Everything else stays v09.
- **Why:** BastardKB's main layer was the starting idea, but it has no room for ё, х, ъ:
  - BastardKB puts Esc where `` ` `` (ё) is, and Tab where `]` (ъ) is, and has `[ ] =` only on its LOWER layer.
  - So `` ` `` stays top-left, `[` `]` stay on the Q-row edges, Esc stays on the NAV thumb tap,
    Tab stays on a thumb. The owner's conclusion: "no other choice".
- **Enter/Ctrl key timing (L5):** set to `balanced` (`ent8` in the keymap) instead of the default mod-tap.
  Rolling from Enter into the next word must stay Enter, not Ctrl + letter (Ctrl+W closes a tab on PC).
  Owner did not ask for this; it was flagged when made. Revert = use `&mt LCTRL RET`.
- **NAV layer L5** follows the main layer (Ctrl/Enter), so the key means the same everywhere.

### 2026-12-23: keep Space tap / Shift hold on L2

- Owner: Shift on Space is still needed (feedback 1). BastardKB has plain Space; not followed.

### 2026-12-23: no Cmd/Ctrl swap on PC profiles

- Proposed in the study (thumb next to Space = Ctrl on PC, so copy/paste uses the same keys on Mac and PC).
- Owner chose regular-keyboard habits instead: on PC, Ctrl is the pinky corner, Win is the thumb.

### 2026-12-23: ZMK Studio over USB

- **Symptom:** COM port visible, Studio unlocked, "Failed to connect to the chosen device".
- **Cause:** ZMK v0.3.0 starts the Studio connection only on the transport of the *selected output*
  (`refresh_selected_transport()` in `app/src/studio/rpc.c`). The host keys (`host6_*`) select Bluetooth and the
  choice is saved, so with USB plugged in the output stays Bluetooth and the USB port never answers.
- **Fix:** ADJ + left outer Q-row key = `studio8` macro: `&out OUT_USB`, then `&studio_unlock`.
  ADJ + right outer Q-row key = unlock only (for Studio over Bluetooth). After a failed attempt, reload the Studio
  page: the app keeps the port open (zmk-studio#181).
- Also: real key geometry in the physical layout (Studio picture), `zmk,physical-layout` chosen name fixed.

## Options considered and rejected (and why)

| Option | Why not |
|---|---|
| BastardKB main layer as is (Esc top-left, Tab left edge, `\` and Alt on the right edge) | Loses ё, х, ъ from the main layer |
| Esc top-left, `` ` `` under NUM (+ Cmd+Esc giving Cmd+`) | ё on a layer |
| Tab on the left edge (BastardKB "regular Tab") | Pushes `]` (ъ) off the main layer |
| `[` / `]` on NUM around the number pad (BastardKB) | х, ъ on a layer |
| `]` in the right bottom corner, `\` to NUM | `\` is ё on Mac "Russian"; owner preferred the v09 edges |
| Home-row mods on the main layer | Fast Russian rolls would misfire |
| Cmd/Ctrl swap on PC profiles | Owner prefers regular-keyboard habits on PC |
| v10 drafts A/B from the study (all-new thumbs) | Owner wanted smaller steps from known layouts |

## What BastardKB's choices mean (analysis, 2026-12-23)

- BastardKB's 4x6 keymap is "inspired from the original Dactyl Manuform default keymap". The Dactyl Manuform 5x6 has
  a short extra bottom row: `[ ]` under the left ring/middle fingers, `+ =` under the right. The 4x6 has no such row,
  so BastardKB moved them to LOWER around the number pad. That is why they look "missing".
- Left edge Esc / Tab / Shift / Ctrl = a regular keyboard's left edge moved up a row without Caps Lock:
  Shift where Caps was (pinky moves sideways, not down), Ctrl where Shift was, stacked so one pinky holds both.
- Cmd and Alt under the left thumb, like a Mac keyboard. The right-edge key is *left* Alt to avoid AltGr on
  international layouts.
- Inner thumbs are plain layer keys (no tap): no timing, can be held while thinking. Enter on R2, next to the ball.
- Modifiers live on the same hand as the held layer key: LOWER (left thumb) has mods on the left home keys and
  the number pad on the right; RAISE (right thumb) has mods on the right home keys and arrows on the left.
  This is BastardKB's answer to stacking modifiers with navigation. v09 NAV copies it.
- Hold Z = pointer layer: the left hand gets clicks and modifiers while the right hand is on the ball.

## Known risks in the current layout

- **э (`'`, Shift on hold):** fast "это"/"эти" can give "Т" instead of "эт". Making `'` plain was recommended; owner kept it.
- **х (`[`, Alt on hold, tap-preferred 180 ms):** a slow, deliberate х can become Alt. Fast rolls are safe.
- **я (Z, PTR on hold, 200 ms):** holding я too long gives the pointer layer.
- **One-thumb chords (the v9 root cause, still partly there):** Cmd (L1), Space/Shift (L2), Tab (L3), Alt (L4),
  Ctrl/Enter (L5) are all on the left thumb. With the swap:
  - **Cmd+Tab** is L1 + L3, one thumb on two keys with L2 between them. **Open problem**
    (owner's feedback 2). Options on the table (2026-12-23):
    - A: Q-row edges hold Cmd on Mac and Alt on PC, as on Ergonaut.
    - B: an app-switcher key on NAV with the zmk-tri-state module.
    - C: a plain Tab on NAV, used together with the L1 Cmd.
  - Cmd+Enter (L1 + L5), Shift+Enter (L2 + L5), Shift+Tab (L2 + L3): use the pinky Shift or the right-edge Shift instead.
  - Ctrl+Tab and Ctrl+Enter: use the bottom-corner Ctrl (`=` key), because the L5 Ctrl and the key are on the same thumb.
  - Alt+Tab (PC): left edge `]`/Alt + L3. Works.

## Open questions (next steps)

1. **Cmd+Tab** (see above).
2. **NAV and NUM for stacked modifiers**: Ctrl+Shift+Esc, Cmd+Shift+P, Ctrl+Shift+Backspace, Alt+Delete should be easy
   "without thinking about layers", as on a regular keyboard or Ergonaut. Today on the main layer:
   - Ctrl+Shift+Esc: pinky Ctrl (corner) + Space held (Shift) + tap R1 (Esc).
   - Cmd+Shift+P: L1 + pinky Shift + P.
   - Ctrl+Shift+Backspace: corner Ctrl + right-edge Shift + R2.
   - Alt+Delete: L4 + R3.
   Review NAV/NUM so mods on the held layer's hand plus base edits (Esc, Tab, Enter, Bksp, Del) all combine.
3. **Number row on layers**: BastardKB uses it (shifted symbols on LOWER, F-keys on RAISE), Ergonaut has none.
   Could carry window/desktop actions on NAV next to the F-keys.
4. **NAV editing keys** (feedback 6): delete word / delete line, Mac/PC aware (⌥⌫ / Ctrl+Bksp, ⌘⌫ / Shift+Home Bksp).
   Drafted in the study (`NAV10F`), not in the firmware.
5. Which Russian layout the owner uses on the Mac ("Russian – PC" or "Russian"); it decides where `\` may go.

## How the owner likes to decide

- One decision at a time, each with ASCII pictures of the options and the changed keys marked.
- Check every option against Russian typing before proposing it.
- Prefer layouts close to known muscle memory (Ergonaut One, regular keyboards, BastardKB) over novel designs.
- Firmware changes only after the owner decides; flash the right half only when only the keymap changed.
