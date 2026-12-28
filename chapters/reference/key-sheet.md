{#! sources: wiki:Controls; src:include/openosc/input/gestures.hpp; src:src/application/controller.cpp; src:src/ui/settings/catalog.cpp; src:src/ui/editors/property_navigator.cpp; src:include/openosc/input/scope_scale_repeat.hpp; src:src/application/instruments/recorder.cpp; src:src/application/instruments/scope_keys.cpp; src:src/instrument/data_access.cpp; src:src/instrument/poll.cpp; src:src/generator/module_output.cpp; src:src/application/instruments/meter_keys.cpp; src:src/application/instruments/meter_qc.cpp; src:src/application/instruments/theme_keys.cpp; src:src/ui/settings/key_guide.cpp; release:v0.23.9 !#}
What each key of the {{ board.label }} does, pressed and held. The keys are the same on both models.

| Key | Short press | Hold |
|-------|--------------------|-----------------------|
| {{ key("MODE") }} | Switches between the oscilloscope and the multimeter. From the generator, returns to the oscilloscope. Closes an open panel. | Opens the generator from the oscilloscope or the multimeter. From the generator, opens the multimeter. |
| {{ key("MENU") }} | Opens the panel of the screen or its lit card. In a panel or menu, takes the selected row. Dimmed screen: only wakes it. | From the oscilloscope, the multimeter or the generator: opens Settings, after about 1 second. In USB Remote, the first hold leaves Remote. |
| {{ key("HOLD") }} | Oscilloscope: run or stop. Multimeter: hold the reading. Generator: output on or off. With it off, a 1 kHz square can still come out, unless {{ says("1 kHz reference") }} is off in Settings. | Takes a screenshot of the screen, after about 1 second. |
| {{ key("AUTO") }} | Oscilloscope, Quick mode: Auto Setup, or cancel it. Classic mode: reset the pan, or cancel. Multimeter: manual range, then the next range. | Held 2 seconds: Quick mode opens Zoom & Pan, Classic mode starts Auto Setup. Multimeter: auto range. |
| {{ key("REL") }} and {{ key("POWER") }} | Oscilloscope: next page of values. Multimeter: relative measurement on or off. While a log records: stops it. | Hold the red key to switch the instrument off. The bar {{ says("Hold to power off") }} appears after half a second. The hold time is 1, 1.5 or 2 seconds. Let go before the bar appears and the key does its short-press job; let go after, and nothing happens. |
| {{ key("F1") }} to {{ key("F4") }} | Each screen gives them their own job. The label above each key shows it. Multimeter: while a QC check runs, a tap on any of them only ends it. | Oscilloscope: F1 Probe / MATH, F2 Home view, F3 Pretrigger + Level 50%, F4 Cursor settings (or your own choice, from {{ menu("Settings", "Keys & tips", "Scope shortcuts") }}). Multimeter, 1 second, the key of the function in use: QC check. Generator: nothing. |
| Arrows: {{ key("←") }} {{ key("→") }} {{ key("↑") }} {{ key("↓") }} | Change the selected value. In menus, move between rows. | After 0.4 seconds, repeats every 0.08 seconds; on the Scale card, about twice a second. |

**Recorder.** {{ key("HOLD") }} and {{ key("MODE") }} together open it from the oscilloscope or the multimeter. Hold {{ key("F3") }}
for 1 second to start a recording, tap it to stop. {{ key("HOLD") }} freezes the live graph. {{ key("F4") }} or {{ key("MODE") }} leaves.

**Waveform screen.** {{ key("F1") }} is Scale and {{ key("F2") }} Position; press again for the next trace. {{ key("F3") }} is
the Trigger card; press again for Auto, Normal and Single. {{ key("F4") }} opens Analyze. With cursors on, it takes the next
cursor, and {{ key("MENU") }} then opens Analyze.

**In menus.** {{ key("↑") }} and {{ key("↓") }} select a row. {{ key("MENU") }} opens a list, starts editing a number, or runs
the row. {{ key("→") }} also opens a page. {{ key("F4") }} goes back one level, and {{ key("←") }} does too, unless
{{ menu("Settings", "Keys & tips", "Left key in menus") }} says {{ says("Step") }}. In the theme list, {{ key("F4") }} keeps
the colours shown, and {{ key("←") }} goes back without them.

**While you edit a number.** {{ key("MENU") }} keeps the new value. {{ key("F4") }} puts back the value you had before you
started.
