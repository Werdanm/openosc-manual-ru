{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (the rule to measure first; "Switch off the instrument before making the connections"; "Never plug a USB cable into the SuperMini while it is connected to the instrument"; "short insulated wires, clean solder joints and covered component leads"; the page's first block on running on battery with every USB cable unplugged); src:src/esp32/README.md (wiring); src:src/application/companion/link.cpp (the notices at start, read to the end of the function that sets each); src:src/application/companion/uart.cpp (Uart::open, the three ways it can refuse); src:src/application/companion/menu.cpp (the Power row and its states); src:src/application/companion/link.cpp (powerOff); src:src/esp32/main/sleep_timer.hpp and main.cpp (the two minutes); issue:674; issue:779; release:v0.24.7 (known issues; the power-off); locales/en.json; board:inside (case, cell, measured); board:observed.probe_reference !#}
{#! open: Switch on with the module fitted: not done by us. The check that the module goes off with the instrument was made by OpenOSC's author on a ZT-703S with an ESP32-C3 only; the S3 was checked in software (issue 779). !#}
This is work on the board: read {{ ref("opening/before#when", "When the board is worth opening") }} first.

This follows {{ ref("mods/wireless-fit", "Solder the module in, and check it") }}: the four joints are made and checked, and the cell is still out. We have not done it.

### First switch-on

1. Put the cell in, with the instrument off and the back still off, its plus button at {{ board.inside.cell.plus_end }}. Wait a minute and hold the back of a finger near the module and the cell. If the supply hole is live with the instrument off, the module has power from this moment.
2. Keep to {{ ref("opening/live", "Measure on the open board while it runs") }}: nothing in the jacks or the sockets, no USB cable. Switch the instrument on, and feel for heat again. One ZT-706S owner saw their module's red light come on with the instrument (issue 674).
3. Choose {{ menu("Settings", "Wireless Module") }}, then {{ says("Power") }}. The notice {{ says("Waking the companion") }} shows and the row reads {{ says("Starting") }}. When the module answers, the row reads {{ says("On") }}. We know this from the firmware's source.
4. Choose {{ says("Wi-Fi mode") }}, then {{ says("Access point") }}. The rows {{ says("Network") }} and {{ says("IPv4 address") }} fill.
5. On a phone or a computer, join that network, `OpenOSC-` and six characters, with the password `12345678`, and open `http://192.168.4.1/`. This is the module's web page.
6. Change the password there at once: {{ ref("settings/wireless-module", "Who can reach it") }}.

If the module, the board or the cell smells hot or feels hot, hold the red key until the instrument is off. If the cell itself is cool, take it out as well: where the supply hole is live with the instrument off, the red key does not take the module's power away. If the cell itself is hot, or anything smokes, do not reach in for it: go to {{ ref("opening/cell-hot", "A cell that is hot, smoking or hissing") }}. 
Otherwise switch the instrument off. If the module did not answer, take the cell out and go on below. If it answered and nothing got warm, look once more that the module is held fast and that no wire or tape lies on the contacts of the cell holder. Then close the back with the cell in ({{ ref("opening/back", "Open the back, and close it again") }}). If the back does not close without force, open it again and take the cell out: the module needs another place. The two checks at the end of this section are made with the case closed.

### The first charge

With the case closed, the instrument's own USB socket is used as before. The module's own socket stays empty for as long as the module is wired. What the pad B+ gets while the charger is in, we do not know: we found no reading from a ZT-706S ({{ ref("mods/wireless-route", "Which way to wire the supply") }}). So stay beside the instrument for the first charge, and feel the back over the module every few minutes. If it gets hot or smells, pull the cable out, hold the red key until the instrument is off, and take the cell out once it is cool. A cell that is hot itself is for {{ ref("opening/cell-hot", "A cell that is hot, smoking or hissing") }}.

### When it does not answer

- {{ says("No reply") }} with the notice {{ says("Companion link timed out") }}: the module did not answer. Two owners of a ZT-706S met this message (issue 674). One had a solder bridge from TMS to GND at the small pads beside the holes, the other a poor ground joint. Switch off, take the cell out, and go through {{ ref("mods/wireless-fit", "Check before the cell goes in") }} again.
- The same message, but a phone shows the module's network: the module may be in its Recovery. Join it and open `http://192.168.4.1/`. If the page's heading ends in **Recovery** and it has the button **Start module application**, press it, then choose {{ says("Power") }} again.
- The same message with every joint good: with the cell out, lift the tape over the pads B+ and 3V3. Then read volts at the module, the black lead clipped on before the cell goes in, as {{ ref("opening/live-ground", "Where the black lead goes") }} says. B+ reads what the hole VIN reads, and the pad 3V3, which the module's own regulator feeds, near 3.3 V. Take the cell out again before you put the tape back. If both are right, {{ ref("mods/wireless-holes", "The check to the processor") }} is what is left.
- {{ says("Companion pins or clock unavailable") }}: the instrument could not take its two leads. A wired programmer that is still attached can do this. Take it off and restart the instrument.
- The foot notice {{ says("Disconnect SWD debugger before enabling") }} shows whenever the module is not on and there is nothing else to report. It does not mean that a debugger is attached.
- Wi-Fi works and then drops: the release notes say that a high transmit power can do this. Under {{ says("Wi-Fi options") }}, lower {{ says("Wi-Fi TX power") }}.

### Check that the module goes off with the instrument {.checks}

A module that stays awake empties the cell while the instrument lies in a drawer. An owner of a ZT-703S with an older version saw an ESP32-S3 do so (issue 779). OpenOSC's author tried the cure on a ZT-703S with an ESP32-C3, and checked the S3 in software only. So make this check on yours, with {{ says("Development Mode") }} off, as it is on a new module.

1. With the module on and its network showing on the phone, hold the red key until the instrument is off. It asks the module to sleep, and can take up to a second and a half longer than usual.
2. Switch the phone's Wi-Fi off and on, so that its list is fresh. The network should be gone.
3. If it is still there, wait two minutes and look again. A module that hears nothing from the instrument sleeps by itself after that time.
4. If it is there even then, the module runs an older program: {{ ref("mods/wireless-load", "Updating a fitted module") }}. Until that is cured, take the cell out when you put the instrument away.

### Check that it still measures as before {.checks}

With the back closed, read the test signal again with the same probe and settings: first with the module's {{ says("Power") }} off, then with its Wi-Fi on and idle. Both should agree with your reading from before the fit, to within the spread between two reads of the same signal. A change with Wi-Fi on says that the module disturbs the measurement.
