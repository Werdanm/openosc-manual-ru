{#! fingerprint: d57ed6d4e4f60a5a !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/settings/defaults.cpp; src:src/application/settings/actions.cpp; src:include/openosc/settings/preferences.hpp; src:src/application/controller.cpp; src:locales/en.json; wiki:Settings-Menu !#}
Restore settings puts the instrument's settings back to their defaults, then restarts it. Use it
when you have changed many settings and want a clean start.

**What it changes.** Every value in the settings file goes back to its default. That covers the
display, scope, generator, power and language settings, and the time zone of the
{{ ref("settings/wireless-module", "Wireless Module") }}. The language returns to English, and the time zone to UTC.
The instrument also forgets which waveform file of yours to load at the start; the file itself stays on the drive.

**What it does not change.** The scope calibration corrections are kept in their own files, so this
does not remove them. Your own theme file is not deleted either, but the screen goes back to the
built-in theme. To use your theme file again, open {{ menu("Display", "Appearance", "Theme") }}, on the
{{ row_page("settings/display/appearance") }} page of the Display list, and choose {{ says("Reload theme JSON") }}, the
last row of the list, as {{ ref("settings/display/appearance/theme", "Theme") }} says.

1. Take the generator's signal lead off the circuit.{% if board.id == "zt706s" %} While the instrument starts, the
   terminal can carry a square of about 5 V for a moment: {{ ref("settings/device/power/generator/generator-at-startup", "Generator at startup") }}.{% endif %} The
   {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is On again after the start, even if
   you had switched it off.
2. Hold {{ key("MENU") }} to open Settings.
3. Choose {{ menu("Device", "Restore settings") }}, on the {{ row_page("settings/device/restore-settings") }} page of its list, and press {{ key("MENU") }}.
4. The screen asks {{ says("RESTORE SETTINGS?") }}. The first choice is {{ says("Cancel") }}. Press
   {{ key("↓") }} to select {{ says("Restore and restart") }}, then press {{ key("MENU") }}.
5. Wait while the instrument restarts with its default settings.

To stop without changing anything, choose Cancel.

**What can go wrong.** If a screenshot is being saved, the restore is refused until it finishes.
