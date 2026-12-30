{#! sources: wiki:Mod-ESP32-C3-Wireless-Module ("Never plug a USB cable into the SuperMini while it is connected to the instrument"); src:src/application/companion/link.cpp (powerOff); src:src/esp32/main/sleep_timer.hpp and main.cpp (the two minutes); src:src/esp32/main/network_identity.cpp (the name); issue:779; issue:326 (the voltage with a charger in); release:v0.24.7 (the power-off); locales/en.json; board:inside.cell (marking); board:observed.probe_reference !#}
{#! open: The case is closed: not done by us. The check that the module goes off with the instrument was made by OpenOSC's author on a ZT-703S with an ESP32-C3 only; the S3 was checked in software (issue 779). What the supply hole of a ZT-706S carries with a charger in is not known. !#}
{% set ah = (board.inside.cell.marking.split("-")[1].split("mAh")[0] | float) / 1000 %}
The module answers, and the back is on ({{ ref("mods/wireless-switch-on", "Switch on with the module fitted") }}). Three things are left: does the module go off with the instrument, does the instrument measure as before, and how does it take its first charge? We have done none of them.

### Check that the module goes off with the instrument

A module that stays awake empties the cell while the instrument lies in a drawer. An owner of a ZT-703S with an older version saw an ESP32-S3 do so (issue 779). OpenOSC's author tried the cure on a ZT-703S with an ESP32-C3, and checked the S3 in software only. So make this check on yours, with {{ says("Development Mode") }} off, as it is on a new module.

1. With the module on and its network showing on the phone, hold the red key until the instrument is off. It asks the module to sleep, and can take up to a second and a half longer than usual.
2. Switch the phone's Wi-Fi off and on, so that its list is fresh. The network should be gone.
3. If it is still there, wait two minutes and look again. A module that hears nothing from the instrument sleeps by itself after that time.
4. If it is there even then, look at three things. The last six characters of the name must be those of your module's {{ says("Network") }} row: another module nearby makes a network of the same kind. {{ says("Development Mode") }} must be off, and no update may be running: both keep the module awake. If none of these explains it, load the module's two files of this release again: {{ ref("mods/wireless-load", "Updating a fitted module") }}. An older program does not have the sleep after two minutes, and we found no page or row that shows the module's version. Until it is cured, take the cell out when you put the instrument away. If the module has emptied the cell, measure it before a cable goes in: the instrument's own switch-off does not stop the module, and a cell under 2.5 V is not charged again ({{ ref("faults/power", "The unit is dead") }}).

A network that is gone says that the module's Wi-Fi is off. It does not say how little current the module now draws. To find that out, read the battery's voltage in the status bar ({{ ref("mods/wireless-supply", "Check the reading a second way") }}, step 2), leave the instrument switched off overnight, and read it again. The module of that owner drew about 0.06 A, and twelve hours of that take 0.06 × 12 = {{ (0.06 * 12) | round(1) }} Ah out of the cell. Ours is printed {{ (ah * 1000) | int }} mAh, which is {{ ah }} Ah, so that would be {{ (0.06 * 12 / ah * 100) | round | int }} per cent of it, and the figure would show it.

### Check that it still measures as before

With the back closed, read the test signal again with the same probe and settings: first with the module's {{ says("Power") }} off, then with its Wi-Fi on and idle. Both should lie among the three readings you wrote down before the fit, or as near to them as they are to each other. A change with Wi-Fi on says that the module disturbs the measurement.

### The first charge

With the case closed, the instrument's own USB socket is used as before. The module's own socket stays empty for as long as the module is wired. Before the cable goes in, take every lead off the circuit ({{ ref("safety/usb-not-isolated#before-cable", "What to do") }}).

What the pad B+ gets while the charger is in, we do not know: we found no reading from a ZT-706S. What protects the module here is the range of B+ that you checked before you soldered ({{ ref("mods/wireless-route", "The range of B+: find yours") }}). The charge cannot replace that check. Too high a voltage can harm a chip without any warmth that you would feel through the case, at once or after many charges. What the first charge can show is a fault that heats: a poor joint or a short. So leave the instrument on for it, with the module on, stay beside it, and feel the back over the module every few minutes. If it gets hot or smells, pull the cable out, hold the red key until the instrument is off, and take the cell out once it is cool. A cell that is hot itself is for {{ ref("opening/cell-hot", "A cell that is hot, smoking or hissing") }}. Afterwards open the module's web page once more: a module that still answers has come through this charge.

The job is done. What the module now does for you is in {{ ref("mods/wireless-use", "The module's web page, its password and its sleep") }}.
