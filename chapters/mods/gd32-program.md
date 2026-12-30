{#! sources: wiki:Mod-GD32H737-MCU-Replacement ("Replace and program the MCU", steps 2 to 4; "Using a Wireless Module instead of a wired probe"; "First start and later updates"; "Clock profiles"); src:scripts/gd32_swd.py (--host, --first-install, the blank check, GD32 SWD VERIFY OK, OPENOSC_OPENOCD); src:src/esp32/README.md (Wireless SWD programmer; "Recover an instrument that cannot start OpenOSC"; Sleep when idle); src:src/esp32/main/main.cpp (standalone, savedDevelopment at a start, the probe's waiting time); src:src/esp32/main/portal_page.hpp (Start Wireless SWD); src:src/platform/control_latch.cpp; src:src/platform/power.cpp; src:include/openosc/platform/soft_off.hpp; board:inside (pads); ST DS13196 Rev 7 (Table 20, page 66: VDD 1.62 V to 3.6 V; Table 7: the supply leads); GigaDevice, GD32H737xx Datasheet, Revision 1.9, May 2026, the file the wiki page links (Table 4-3, page 108 as printed: VDD 1.71 V to 3.6 V; Table 4-2 on the same page: 3.6 V is the absolute maximum too) !#}
{#! open: We have not programmed a GD32H737, by wire or by the module. How a blank processor is kept powered is worked out from the firmware's source (src/platform/control_latch.cpp, src/platform/power.cpp, include/openosc/platform/soft_off.hpp), not tried. That a module in Development Mode, or with GPIO5 at ground, starts its network beside a blank processor is our reading of src/esp32/main/main.cpp. No point for the programmer's voltage-sense wire has been measured. !#}
This is the third part of the job that {{ ref("mods/gd32", "Another processor: the GD32H737") }} begins. The new chip is on the board and blank, and the checks of {{ ref("mods/gd32-change", "Exchange the processor") }} are done. **We have not done this part either.**

### Keep the board powered

Normally a short press of the power key is enough: early in its start, the program on the chip switches on the circuit that keeps the supply on. A blank chip has no program to do that, so **you have to hold the supply on: each time a step below says to power the board, and without a break while the file is written and verified**. Two ways follow from the firmware's source, and we have tried neither:

- Have a helper hold the power key down the whole time.{% if board.id == "zt706s" %} The key is part of the rubber keypad, so the board then lies in the front half, battery side up: steps 1 to 5 of {{ ref("opening/board-back", "Put it back") }}. Before that, solder a thin wire to each point that you need on the display side, and lead it out at the edge.{% endif +%}
- Put a charger on the USB socket. The source says that on external power the processor may keep running without that circuit.{% if board.id == "zt706s" %} This sets aside one rule of {{ ref("opening/live", "Measure on the open board while it runs") }}, no USB cable: the cell then charges on an open board, so stay beside it.{% else %} The battery then charges beside an open board: stay with it for as long as the cable is in, and keep every loose tool and wire off the board. For a reading, clip the black lead to ground before the power comes on, cover the red tip with sleeving up to its last 2 mm, and touch one point at a time.{% endif %} With a Wireless Module fitted, take the first way: the charger can raise the module's supply as well.

Nothing else goes into a jack or a socket: with a wired programmer, the instrument's ground is joined to the computer's ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}).

### With a wired programmer

1. Find where the programmer's voltage-sense wire goes. Many programmers name that wire VTref: it tells the programmer how high its signals may be, so it needs the processor's own supply. It must be an input: a pin that gives 3.3 V out, as some small programmers have, stays off the board. The project's page names no point for it, and we have measured none.{% if board.id == "zt706s" %} The hole printed VIN beside the two signal holes is not that point, because two owners read a cell's voltage there ({{ ref("mods/wireless-supply", "What the supply hole carries") }}). The display side prints a pad **3V** beside pads printed TCK, TMS and GND: it is the first to try ({{ ref("mods/wireless-holes", "The four holes for the module") }}).{% endif %} The point has to pass two tests:
   - With the {% if board.id == "zt706s" %}cell out{% else %}battery off{% endif %} and no voltage left ({{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}), it reads next to nothing in ohms to a supply lead of the processor, lead 100 for example.
   - With the board powered in one of the two ways above, it reads steadily and no more than 3.6 V to ground on DC volts, the highest supply that GigaDevice allows the chip (GD32H737xx data sheet, revision 1.9, page 108){% if board.id == "zt706s" %}. Measure it by the method of {{ ref("opening/live", "Measure on the open board while it runs") }}{% endif %}.
2. Let the power key go, or take the charger's cable out, and {% if board.id == "zt706s" %}take the cell out{% else %}disconnect the battery{% endif %}.
3. If a Wireless Module is fitted, take its two signal wires off and cover their ends: the module and the programmer would drive the same two leads ({{ ref("mods/wireless-programmer", "Using the wireless programmer, and what it costs") }}).
4. Join the programmer's ground to ground, its SWDIO to PA13 (lead 72), its SWCLK to PA14 (lead 76) and its voltage-sense wire to the point you found.{% if board.id == "zt706s" %} By the print, the holes TMS and TCK lead to 72 and 76: make {{ ref("mods/wireless-holes", "The check to the processor") }} first.{% endif %} Solder thin insulated wires, so that nothing can slip.
5. Put the {% if board.id == "zt706s" %}cell back in{% else %}battery back on{% endif %} and power the board as before.
6. Check before you program: the voltage at the voltage-sense wire must stay up for several minutes. If it falls away, the board is not being held on.
7. In the programmer's software choose GD32H737VMT6. Check there, as the project asks, that the chip boots from its main flash and has the default layout of its shared SRAM. Load the `.hex` file, program it and verify it. Keep the board powered until the software says "verified".

### With a fitted Wireless Module

No other programmer may be on the two wires. The module sleeps until the instrument wakes it, and a blank chip cannot, so it has to start by itself:

- **Development Mode is on.** Put the {% if board.id == "zt706s" %}cell{% else %}battery{% endif %} in and power the board as above. The module starts its Wi-Fi. Join the same network as in the rehearsal, open the module's page, go to **Services** and press **Start Wireless SWD**.
- **Development Mode is off, or the instrument never offered it.** With the {% if board.id == "zt706s" %}cell{% else %}battery{% endif %} still out, join the module's pad GPIO5 (**5**) to its pad **GND** with a thin insulated wire that touches neither 3V3 nor 5V. Then put the {% if board.id == "zt706s" %}cell{% else %}battery{% endif %} in and power the board as above. The module reads that pad as it gets its power, and starts as a programmer: its own network, `OpenOSC-` and six characters, with the password you gave it (12345678 if you never changed it), and no web page. Join that network.

Then:

1. If no network appears within half a minute, look whether the board has power, and at the wire to GPIO5. Then take all power off the board, the {% if board.id == "zt706s" %}cell{% else %}battery{% endif %} too, and put it on again: the module reads GPIO5 only at that moment.
2. In the source folder, run this command. 192.168.4.1 is the module on its own network; on yours, use its address there.

{% if board.id == "zt706s" %}```
.venv/bin/python scripts/gd32_swd.py zt706s --host 192.168.4.1 --first-install
```
{% else %}```
.venv/bin/python scripts/gd32_swd.py zt703s --host 192.168.4.1 --first-install
```
{% endif +%}

3. Keep the board powered until the terminal shows `GD32 SWD VERIFY OK`. If a check fails, the command stops, and so do you: it refuses another chip, or one whose flash is not blank.

Start the command soon after the network is up. A programmer that nobody calls stops after the time set in {{ says("Sleep when idle") }}, 15 minutes unless you changed it, or after five minutes if that row says {{ says("Never") }}. The command needs the same OpenOCD as {{ ref("mods/wireless-programmer", "Running it") }}. If that is not the one your computer starts by the name `openocd`, write `OPENOSC_OPENOCD=` and its path in front of the command.

### First start and later updates {.checks}

The new chip starts Recovery as soon as it is reset, and Recovery starts the firmware. Either one holds the supply on by itself.

- After the module's command: it has reset the chip already. Let the power key go.
- After a wired programmer: let the power key go or take the charger's cable out, then press the power key as you always do{% if board.id == "zt706s" %}, with the board in the front half{% endif %}.

If the screen comes up, switch off and {% if board.id == "zt706s" %}take the cell out{% else %}disconnect the battery{% endif %}. Take off the programmer's wires or the wire at GPIO5, and join a module's two signal wires again. Then close the instrument{% if board.id == "zt706s" %} ({{ ref("opening/board-back", "Put the board back") }}){% endif %}: nothing goes into a jack or a socket before that. If the screen stays dark, take the power off, and go back to the magnifier and the readings of {{ ref("mods/gd32-change", "Put the new chip on") }}.

Set {{ menu("Settings", "Device", "Performance", "Run mode") }} to **400/100**. Then check the keys, the screen, the power key, the drive over USB and both channels on a low voltage that you know, then the trigger, the meter and the generator, and calibrate ({{ ref("calibration/how", "Running the calibrations") }}). If you turned {{ says("Development Mode") }} on for this job, turn it off again: a module that has it on does not go to sleep with the instrument.

{{ menu("Settings", "Device", "About") }} names the chip the program was built for: {{ board.name }} / GD32H737VMT6.

To update, build again and take every lead off the circuit ({{ ref("safety/usb-not-isolated#before-cable", "What to do") }}). Hold {{ key("F2") }} while you switch on, to stay in Recovery. There, copy the new `.OSC` file, from the folder `.pio/build/{{ board.id }}_gd32h737_firmware`, to `/openosc/UPDATE/`, eject the drive and choose {{ says("UPDATE FIRMWARE") }}. The factory `.ZTK` update does not work on this chip.

{{ says("Run mode") }} pairs the processor's clock in MHz with the highest sample rate in millions of samples a second (MS/s), from 400/100 to 600/150. All above 400/100 drive the converter past its rated 100 MS/s; the project's author saw distorted waveforms at 150. If the instrument resets soon after a start at 600/150, it can go back to 400/100 by itself.
