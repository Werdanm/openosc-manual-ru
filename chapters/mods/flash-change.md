{#! sources: wiki:Mod-Larger-NOR-Flash (Before you replace the chip; After the replacement); wiki:Recovery (Hold F2; FORMAT EXTERNAL DISK); wiki:Files-on-the-Device; src:src/storage/nor_probe.cpp (the refusals and the size the firmware takes); src:src/storage/spi_bus.cpp (the bus and its select line); src:src/recovery/fat_screens.cpp (the format screen); src:src/main.cpp (F2 at switch-on); board:inside (pins) !#}
{#! open: Where the storage chip sits on our board: not identified on our photographs (PLACES question d). The firmware's bus to it is known, and its four processor leads are printed below; the chip itself is not. !#}
{% if board.inside is defined %}This is work on the board: read {{ ref("opening/before#when", "When the board is worth opening") }} first.{% else %}This is work on the board, for a change you have decided to make. Work on a board out of curiosity can upset the instrument's calibration, and a slip can add a fault that was not there.{% endif +%}

We have not changed the storage chip of an instrument. The steps below are the project's, from its page, and the firmware's own screens and checks.

### Finding the chip

{% if board.inside is defined %}
We have not identified the storage chip on our board: our photographs do not show it. What the firmware does say is this. It drives the chip over its SPI4 bus (`src/storage/spi_bus.cpp`).
That bus uses four of the processor's leads, and their numbers in ST's table for the 100-lead package are these:

{% for pin in board.inside.pins if pin.name in ["PE2", "PE4", "PE5", "PE6"] +%}
- {{ pin.name }}, lead {{ pin.lead }}: {{ pin.used_for }}.
{% endfor +%}

The firmware names none of them, but the setting it chooses (alternate function 5) fixes which of PE2, PE5 and PE6 carries
the clock, which the data in and which the data out: ST's table gives them (DS13196 Rev 7, Table 12, page 57). PE4 is the chip select, which the firmware sets itself, by software: high at start, low during
a transfer, high after. Lead 1 and the rest of
the processor's leads are found by the marks in {{ ref("inside/lead1", "Find lead 1 of the processor") }}, and
{{ ref("inside/leads", "The processor's leads") }} gives the others.

{{ package("Our drawing of the processor's package. Leads 1, 3, 4 and 5, drawn in red, are the four the firmware uses for the SPI4 bus to the storage chip. The chip itself is not identified on our board.", [1, 3, 4, 5]) }}


A reader can find the chip with a second meter, the cell out and the instrument switched off. Put its black lead in **COM** and its
red lead in the jack for volts and ohms. Go through {{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}, then set it to
ohms and read from each of those four leads to each lead of a part on the board. A part with a lead joined to each of the
four, by next to nothing or by some tens of ohms where a small resistor sits in the line, is the chip, or the candidate for
it: its print must then name a flash memory. We have not done this, and have measured none of these connections. First touch the meter's
two tips together: next to nothing there shows that the meter and its leads work.
{% else %}
We have not opened a ZT-703S, so we do not say where its storage chip sits, nor how to find it on the board. The steps
below, from the project's page, do not depend on the board.
{% endif +%}

So a replacement is specified like this. It is a SPI NOR flash chip, larger than 16 MiB and no larger than 256 MiB. It
has the 4 KiB sector erase, and its maker's code is in the list. Its supply voltage must match the old chip's. The
sources do not give that voltage, so read it from the old chip's marking and from the maker's data sheet for that
marking. It must have the same package as the old chip, so that it fits the same pads.

The same package is not enough. Lay the two chips' data sheets side by side and compare them lead by lead: supply, ground, select,
clock, data in and data out must be on the same numbers, and so must the leads that the board holds high or low (often named WP, HOLD
or RESET). Two chips can fit the same pads with a supply where the other has a signal. Then find lead 1: a dot or a notch
on the old chip, and the mark on the board beside it. Photograph both before the iron is on, because the new chip must lie the same way round.

If the firmware refuses the new chip, put the old one back: it is the one you know works. The project's page then asks for a
report: name the chip and its JEDEC ID (`wiki:Mod-Larger-NOR-Flash`, the last line). Keep the old chip until the new one has
been formatted and has held a full set of your files with no error. After that it is electronic waste: take it to the place
where your area accepts that, and do not put it in the household bin.

### Before you change the chip

First, while the instrument still runs, take every lead off the circuit before the USB cable goes in ({{ ref("safety/usb-not-isolated#before-cable", "What to do") }}). Then copy the whole `/openosc` folder off the chip, with everything in it: your settings, your calibration files, and whatever
else the instrument has written there (`wiki:Mod-Larger-NOR-Flash`, "Before you replace the chip"). Copy it the way
{{ ref("files/screenshots", "Copying them to a computer") }} describes for the screenshots folder. Check the copy on the
computer before you change anything. The files stay on the old chip, and the new one
starts empty.

{% if board.inside is defined %}Only then open it. The chip is soldered to the board, and a soldering iron needs the instrument open. So the
cell comes out before the iron is on, as {{ ref("opening/cell", "Take the cell out") }} says, and the USB cable is out and the instrument
switched off.{% else %}Only then open it. The chip is soldered to the board, and a soldering iron needs the instrument open. So the cell
comes out before the iron is on, as {{ ref("safety/battery", "Replacing the battery") }} says, and the USB cable is out and the instrument
switched off.{% endif %} With the cell in, a bridge of solder across two pads can short the cell's supply, and a
shorted lithium cell can catch fire.

The replacement itself is soldering on the open board, and this section gives no steps for it: we have not
changed a storage chip. Before the cell goes back in, look at the joints under a magnifier and read in ohms from the new chip's supply lead to its
ground lead: a figure close to what the meter's tips show when they touch points to a bridge of solder. What follows starts
with that done, the cell back in and the instrument closed.

### After the replacement {.checks}

1. Hold **F2** while you switch the instrument on. That opens Recovery (`src/main.cpp`, line 24; `wiki:Recovery`).
2. Select **FORMAT EXTERNAL DISK** and confirm. The screen asks "FORMAT EXTERNAL DISK?", warns that all files will be
   lost, and says that the factory, Recovery and application are kept. It also says to keep the power on until the
   format is complete (`src/recovery/fat_screens.cpp`, lines 38 to 42). Keep the power on until the screen says it is
   done.
3. With nothing in the jacks and sockets, put the USB cable in and copy your files back to the same folders.
4. When the copying has finished, eject the drive, wait until the computer says that you can remove it, and take the cable out.
5. Choose {{ says("START APPLICATION") }} and press {{ key("MENU") }}, then {{ key("F3") }} at {{ says("START APPLICATION?") }}.
   The firmware starts.
6. Open {{ menu("Settings", "Device", "Storage") }}. It shows the new size (`wiki:Mod-Larger-NOR-Flash`, step 4). Check that figure
   against the chip's own data sheet, for its marking. The firmware takes the size from the chip's SFDP table or from its
   JEDEC ID (`src/storage/nor_probe.cpp`), so a figure that differs from the data sheet means the chip's ID says something
   other than the data sheet does. Do not take the instrument's figure as right until you know which is wrong.

The format creates a new file system that uses the whole chip (`wiki:Mod-Larger-NOR-Flash`).
