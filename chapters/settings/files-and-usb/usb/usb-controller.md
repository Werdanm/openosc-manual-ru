{#! fingerprint: 4a9524fcd373cda2 !#}
{#! sources: wiki:USB-and-Remote-Mode; wiki:Settings-Menu; src:src/ui/settings/properties.cpp; src:include/openosc/settings/preferences.hpp; src:include/openosc/usb/clock_policy.hpp; src:locales/en.json !#}
Whether the USB port carries data to a computer. The choices are:

- {{ says("Disabled") }}: the USB data controller is off. The cable still supplies power and ground, so this does not
  separate a circuit from the computer: {{ ref("safety/usb-not-isolated#before-cable", "What to do") }}.
- {{ says("Enabled") }}, the default: USB data works, in every performance profile.
- {{ says("Auto") }}: the controller turns on when a computer is connected. If no computer appears within five
  seconds, it turns off again and tries later.

The row shows your choice. If the processor's clock has failed, the instrument runs on a spare clock inside the
processor, called HSI, and USB data is off: the row then reads, for example, **Enabled, off on HSI**. Restart the
instrument, as in {{ ref("settings/device/performance/restart-device", "Restart device") }}.

**When to change it.** Choose {{ says("Enabled") }} if a computer cannot see the instrument when the row is on
{{ says("Auto") }}. Choose {{ says("Disabled") }} to keep the data controller off altogether.

How the connection is used is taught in {{ ref("computer/usb-modes", "USB modes") }}.
