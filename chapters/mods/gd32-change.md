{#! sources: wiki:Mod-GD32H737-MCU-Replacement ("Before removing the original MCU"; "Replace and program the MCU", step 1); src:src/esp32/README.md (Wireless SWD programmer; "Recover an instrument that cannot start OpenOSC"; Development Mode); src:src/esp32/main/main.cpp (the start with GPIO5 low, the start in Development Mode, the web start with the link off); src:src/esp32/main/portal_page.hpp (Wireless SWD, Start Wireless SWD); board:inside.pins (the supply leads of the old chip, ST's DS13196 Rev 7, Table 7) !#}
{#! open: We have not replaced a processor. The hot-air method is ordinary electronics practice, not the project's and not tried by us. The preparation of a fitted module is worked out from the module's README and its source, not tried. !#}
This is the second part of the job that {{ ref("mods/gd32", "Another processor: the GD32H737") }} begins: the old chip comes off and the new one goes on. **We have not done it.** The project's page gives the order and the checks; the method with hot air is ordinary practice, and it is ours.

### While the old chip still runs

The new chip is blank. It cannot wake a Wireless Module, show a menu or read a file, so do these first:

1. Back up the factory block ({{ ref("install/back-to-stock", "Optional: back up the factory block") }}), and copy your files off the drive.
2. Have the two programs built, and the `.hex` file on the computer ({{ ref("mods/gd32", "Build the two programs") }}).
3. Decide what will write to the blank chip, and make it ready:

| What you have | What to do now |
|-------|------------|
| No Wireless Module | Use a wired programmer. Look in its maker's list for the GD32H737: a programmer that does not know the chip's flash cannot write it. |
| A module, and the row {{ says("Development") }} in {{ menu("Settings", "Wireless Module") }} | With the module on, turn {{ says("Development Mode") }} on. The module then starts its network by itself whenever it gets power, also with a blank chip. Rehearse it, as below. |
| A module, without that row | The module can still start as a programmer by itself, through its pad GPIO5: {{ ref("mods/gd32-program", "With a fitted Wireless Module") }}. Write down the network's name and password now, from the rows {{ says("Network") }} and {{ says("AP password") }}, with the module's own network on. |

**The rehearsal, with Development Mode on.** Switch the instrument off, then on again while you hold {{ key("F2") }}: it stays in Recovery, where it does not talk to the module. Look for the module's network and join it: its own, `OpenOSC-` and six characters, or the one you saved in it. Open the module's page, `http://192.168.4.1/` on its own network or the address it has on yours, go to **Services** and press **Start Wireless SWD**. Then run the project's check for the old chip, from {{ ref("mods/wireless-programmer", "Running it") }}. If it names the processor, the wires, the network and OpenOCD all work, and only the chip will be different. Close the session as that section says.

### Take the old chip off

1. Take every lead off the circuit, switch off, take out the USB cable, and then take the leads and probes out of the instrument. {% if board.id == "zt706s" %}Open the back and take the cell out ({{ ref("opening/cell", "Replace the cell") }}).{% else %}Disconnect the battery.{% endif %} {% if board.id == "zt706s" %}The processor is on the display side, so the board comes out of the case: {{ ref("opening/board", "Take the board out") }}.{% else %}We have not opened a ZT-703S, so we do not describe how its board comes out of the case.{% endif +%}
2. Find the board's mark for lead 1, and take a sharp photograph of the chip with that mark in it{% if board.id == "zt706s" %} ({{ ref("inside/lead1", "Find lead 1 of the processor") }}){% endif %}.
3. Take the readings that you will compare with afterwards. Second meter: black lead in **COM**, red lead in the jack for volts and ohms. On DC volts, look that nothing is left between the board's ground and the supply leads ({{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}). Then, in ohms, one tip on the board's ground and the other on each supply lead in turn. In ST's table for the old chip these are leads 11, 27, 50, 75 and 100, lead 6 for the backup supply, leads 20 and 21 for the converters, and the two core leads 48 and 73. Wait until each figure settles, and write it down.
4. Shield the display's ribbon connector beside the chip from the heat with heat-resistant tape.
5. Put flux along all four sides. Move the hot air steadily round them until every joint has melted, then lift the chip straight up with tweezers. Do not lever it, which tears pads off the board.
6. Keep the old chip: it is the way back.

### Put the new chip on

1. Clean the pads flat with flux and solder wick. Look at each pad under magnification: all 100 must still be there.
2. Set the new chip with its lead 1 at the board's mark. Compare with your photograph.
3. Solder one corner, line up all four sides and solder the opposite corner. Then draw a fluxed iron tip with a little solder along each side.
4. Look at all four sides under magnification for joined or unsoldered leads.
5. Before any power, take the readings of step 3 above again, on the same leads: they have the same numbers on the new chip. The new chip is another part, so the figures will differ somewhat. One that has fallen to next to nothing, close to what the meter shows with its tips touched together, points to a bridge of solder at the chip. Look again under the magnifier, clear it and read again before you go on.

Leave the board open, and go on with {{ ref("mods/gd32-program", "Program the new processor") }}.
