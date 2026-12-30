# Layout decisions and reasoning

A running log of why the keymap looks the way it does, so a later session (or a later you) can pick up
without re-deriving it. Newest decisions are at the top of each section. Dates are absolute.

Related files:
- `config/charybdis.keymap`: the keymap itself.
- `docs/Charybdis-04.html` … `Charybdis-09.html`, `Charybdis-Guide-09.pdf`: the owner's own design history up to v9.
- `docs/Shortcuts-Study.md` and `docs/Shortcuts-Study.html`: the thumb/shortcut study after the first day with v9,
  with a live comparison against BastardKB, Ergonaut One and drafts (2026-12-22).
- `docs/Thumbs-Decision.html`: the thumb decision after testing (2026-12-24): Option 1 vs 2, mirrored modifiers,
  one-hand mode, exact ZMK Studio steps.
- `docs/ZMK-Studio-Guide.md`: Studio how-to and troubleshooting.
- `keymap-drawer/charybdis.png`, `keymap-drawer/stacked.png`: printable charts, redrawn by CI on every keymap change.

## Starting point and constraints

- **Hardware:** Charybdis 4x6 (Vzhao-L `main-20250226`), nice!nano v2 halves, right half is the central with the
  PMW3610 trackball. No RGB, no encoders. Thumbs: 5 on the left, 3 on the right (the ball takes the rest).
- **Muscle memory to keep:** Ergonaut One (the owner's previous keyboard, 3x6 + 3 thumbs) and regular keyboards.
- **Hosts:** Mac first, also Windows/Linux. Mac/PC mode follows the Bluetooth profile (BT1, BT2 = PC; BT3, BT4 = Mac; BT5 = mobile, PC mode).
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

### 2026-12-24: owner's thumb test, two options left (PENDING, decide one at a time)

Owner tested and narrowed the left thumb to two options. Backspace stays on R2. Enter goes back to L3 (with NUM on hold, as on Ergonaut).

```
Option 1 (= original v09, Tab plain)      Option 2 (Ergonaut top row)
 [Cmd] [Space/⇧] [Enter/NUM]               [Tab] [Space/⇧] [Enter/NUM]
       [Alt]     [Tab]                           [Alt]     [Cmd]
```

- **How the owner presses Cmd+Tab:** NUM layer's Cmd + Tab "in its thumb position". That is the layer trick:
  hold NUM, hold A (Cmd on NUM), let go of NUM, tap Tab. Keep NUM down a moment first, or it counts as a tap.
- **Owner wants symmetric modifiers like Ergonaut** (one-hand work with a mouse/trackpad in the other hand), and
  floated moving modifiers from the upper to the lower thumb row, trying it in ZMK Studio first (no reflash).
- **Analysis (Thumbs-Decision.html):**
  - Mirror keys: R1 = L3, R2 = L2, R3 = L5. L1 and L4 have no twin (the ball). So only Option 2's Cmd (L5) can be mirrored.
  - Option 2 = "top row types, bottom row holds" (Tab, Space, Enter up; Alt, Cmd down).
  - Proposed **R3 = tap Delete, hold Cmd** (`&ent8 RGUI DEL`, balanced). Cmd+Tab, Cmd+Enter, Cmd+Space, Cmd+Shift+P become
    two-thumb chords. Right hand alone gets Cmd+L/K/P//. Mac score (both hands) 18 → 21 ✅ of 33.
  - Both options take Ctrl off the thumbs (it was the hold on Enter). On PC (no swap), Ctrl+C/V/Z go to the pinky corner.
    Optional: L1 = tap Tab, hold Ctrl.
  - Optional: R2 = tap Backspace, hold Shift (Ergonaut's second Shift) for Shift+Enter and Shift+Tab with two thumbs.
  - Left hand alone (right hand on the ball) cannot use arrows/word jumps in any variant: NAV is the right thumb.
- **Studio:** custom hold-taps are usable in Studio (v0.3.0 builds their parameter lists from the wrapped behaviors).
  `enter_ctrl_hold_tap` (ent8) is the balanced one to use for any thumb "tap X, hold Y". Studio edits survive reflashing
  until "Restore Stock Settings" or settings reset, and the printed charts show the firmware only.
- Decide in this order: 1) Option 1 vs 2, 2) R3 Delete/Cmd, 3) R2 Backspace/Shift, 4) L1 Tab/Ctrl.
- **2026-12-24 decided: start with Option 2** (owner tries it in ZMK Studio first). Mirrored Cmd etc. still open.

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
    (owner's feedback 2). 2026-12-24: owner uses the NUM-Cmd layer trick; the mirrored Cmd on R3 (pending) would make it
    R3 + L1. Older options (2026-12-23):
    - A: Q-row edges hold Cmd on Mac and Alt on PC, as on Ergonaut.
    - B: an app-switcher key on NAV with the zmk-tri-state module.
    - C: a plain Tab on NAV, used together with the L1 Cmd.
  - Cmd+Enter (L1 + L5), Shift+Enter (L2 + L5), Shift+Tab (L2 + L3): use the pinky Shift or the right-edge Shift instead.
  - Ctrl+Tab and Ctrl+Enter: use the bottom-corner Ctrl (`=` key), because the L5 Ctrl and the key are on the same thumb.
  - Alt+Tab (PC): left edge `]`/Alt + L3. Works.

## Open questions (next steps)

0. **Thumb decision 2026-12-24** (see the top of Decisions): Option 1 vs 2, then the mirrored modifiers.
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
- **2026-12-25 decided (v10 plan, see [v10-plan/README.md](v10-plan/README.md)):** Option A thumbs (Cmd far left, Opt + Tab lower row, no swap);
  NAV on Enter + Esc, NUM on Space + Bksp; Del = tap Delete / hold Cmd; Shift leaves Space (pinky Shift);
  ADJ = NUM key then NAV key, hold-only, ADJ lock keys removed; Mac language key = Ctrl+Option+Space (Globe opened Apple Music).
  Owner tests in ZMK Studio first, then firmware.
- **2026-12-26:** NAV finger keys stay as they are (settled; never change them unasked). Thumb keys work the same on every layer:
  NAV thumbs = normal thumbs; NUM thumbs = normal thumbs with 0 on the Opt and Del positions; Enter/Esc inside NUM = tap key, hold ADJ.
  No ADJ lock keys on NUM and NAV. Open: inside NUM, Esc key = Esc (a, rule kept) or Enter (b).
- **2026-12-26 decided:** option b (inside NUM the Esc key types Enter). ADJ = any NUM key + any NAV key in any order:
  NUM's Enter/Esc keys and NAV's Space/Bksp keys are Layer-Tap ADJ. Accepted cost: inside NAV, a long Bksp gives ADJ, not repeat.
- **2026-12-26 applied to firmware:** v10 plan as in [v10-plan/README.md](v10-plan/README.md) (keymap only; ADJ via Layer-Tap ADJ keys on NUM and NAV, no conditional layer; LANG_MODE8 1).
- **2026-12-29 decided and applied (v11, see [v11/README.md](v11/README.md)):** Shift back on the thumbs: Space/Shift, Bksp/Shift;
  NUM on Tab and Del; NAV stays on Enter and Esc. NUM thumbs: Esc position = 0 (hold ADJ), Opt position no longer 0.
  NAV thumbs: Tab and Del = hold ADJ. Left pinky key stays plain Shift (maybe Ctrl later). Accepted: no hold-repeat on
  Tab/Del, no right Cmd. Timing stays balanced (not Ergonaut's hold-preferred).
- **2026-12-30 decided:** every Bluetooth profile has a fixed Mac/PC mode: BT1 PC, BT2 PC, BT3 Mac, BT4 Mac, BT5 mobile (PC mode).
  Before, BT4/BT5 kept the current mode, and switching from USB could leave them in the wrong one (review finding).
  USB still keeps the current mode.
- **2026-12-30 accepted:** each half sleeps on its own 2 h timer. The left half can sleep during long trackball-only use;
  then its first key press only wakes it and the halves reconnect (about a second). Normal typing uses the left
  Space thumb, so this is rare.
- **2026-12-30 decided and applied:** ADJ = conditional layer (NUM + NAV), replacing the Layer-Tap ADJ keys on NUM and NAV.
  Letting go of either thumb now turns ADJ off (before, ADJ stayed on while the second thumb was held). Thumbs on
  NUM and NAV keep their BASE keys; the NUM Esc thumb is tap 0, hold NAV.
