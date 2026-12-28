{#! fingerprint: 80e580d8cd5c70b8 !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/ui/settings/properties.cpp; src:include/openosc/application/generator_startup.hpp; src:src/application/data_actions.cpp; src:include/openosc/board/zt706s.hpp; locales/en.json; wiki:Settings-Menu !#}
Generator at startup decides whether the signal generator's output comes back on when the instrument
is switched on.

**When to change it.** Choose Restore last when you always run the same test, so the signal is there
without a key press. Keep the default, Off, when you want the output to stay off after every start.

The choices are {{ says("Off") }} (the default) and {{ says("Restore last") }}.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Power", "Generator", "Generator at startup") }} and press {{ key("MENU") }}. Power is on the
   {{ row_page("settings/device/power") }} page of Device, and Generator on the {{ row_page("settings/device/power/generator") }} page of Power. The choices
   open as a list.
3. Press {{ key("↑") }} or {{ key("↓") }} to reach the choice you want.
4. Press {{ key("MENU") }} to choose it.

**How it works.** The instrument remembers whether the output was on or off the last time you set it
with the generator. It remembers only a state the generator has confirmed. Stops that the instrument
makes by itself, such as a zero calibration or a run-mode change, change nothing that is remembered.

With Restore last, the row shows the remembered state: `Restore last (ON)` or `Restore last (OFF)`. The
output comes back on at the next start only when the remembered state is ON.

See {{ ref("generator/background", "Keeping the output on") }} for what the generator does while you
use the other instruments.

{% if board.id == "zt706s" %}
**While the instrument starts.** Whatever this row says, the generator module can put a 1 kHz square of its own, about
5 V, on the signal terminal for a moment. See
{{ ref("generator/background", "What happens when you switch the instrument on") }}.

{% endif %}
**The lead at a start.** Take the generator's signal lead off the circuit before you switch the instrument on or restart it,
whatever this row says. Clip it on again, last, when the instrument has started. With {{ says("Restore last") }}, your
signal can be on the lead from the moment you clip it on.

**The probe check square.** Off does not stop the 1 kHz reference. While the oscilloscope is in use and the output is
off, the square can still be on the generator output. Disconnect any lead from the output before you change the wiring or
connect another circuit. Switching the output off is not enough. See {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }}.
On a circuit you built, disconnect every other source too: {{ ref("bench/safe", "Stay safe while you build") }}.

To go back, choose Off.
