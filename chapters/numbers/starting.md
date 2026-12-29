{#! sources: circuits/sketches/program_loop (the sketch on D9, NOT RUN); course/datasheets.yml (optiboot: the Uno's loader, Optiboot, from its source and Makefile in the Arduino AVR Boards 1.8.8 package, each figure with its line; atmega328p: the watchdog time-out, Table 11-2, the start-up delay after reset, Table 9-4, and the delay after a watchdog reset, Section 11.6, and where the chip starts after a reset, Section 27.6 with Table 27-4, Table 27-13 for the boot section and Table 28-8 for the fuse byte, all from DS40002061A (2018), each with its printed page); course/examples.yml (loader-wait: the wait from the release of the reset to the sketch's first edge, worked from those figures); the Arduino AVR Boards 1.8.8 package: boards.txt (line 95, the Uno's low fuses; line 96, the Uno's high fuses, 0xDE; line 100, the Uno's loader image; lines 221 and 236, the Nano's high fuses, 0xDA; lines 223 and 238, the Nano's two loaders: in both fuse bytes the bit BOOTRST is 0, programmed) and bootloaders/optiboot/optiboot_atmega328.lst (the listing of the shipped Uno image: its flash code and its timer count); this manual: practice/sketches (loading a sketch), safety/usb-not-isolated (the board comes off the computer before a probe goes on), scope-trigger/edge (the edge trigger), scope-trigger/modes, scope-trigger/pretrigger, scope-controls/roll, scope-measure/cursors, numbers/program (the sketch), mods/wireless-load (the optional wireless module) !#}
{% set w = ex("loader-wait") %}
{% set a = ex("ds-atmega328p") %}
### A loader runs first

After a reset the processor starts at one of two places in its program memory, and a **fuse** decides which: address 0, at the bottom, or the start of the **boot section**, which is {{ a.boot_section }} (pages {{ a.boot_reset_page }} and {{ a.boot_section_page }} of its sheet, {{ a.document }}). A fuse is a setting that the chip keeps apart from its program, and the program cannot change it. The fuses that the Arduino package sets for the Uno and for the Nano choose the boot section. The sketch begins at address 0, below it.

The small program in the boot section is the bootloader, and so it runs before the sketch. It is the kit's own example of a program that starts another. When the computer uploads a sketch, it sends a reset, the bootloader takes the new sketch over the serial line and writes it into the program memory, and then it hands over to the sketch. If nothing arrives, it hands over to the sketch already there. The sketch never sees the loader, and the loader can be replaced without the sketch knowing.

### The loader's wait

The Uno's bootloader is Optiboot, the loader that the Arduino AVR Boards package, version 1.8.8, puts on the Uno. The image the package ships for the Uno shows, in its listing, the flash code and the timer count that the package's build settings give: a Timer 1 prescaler of {{ w.prescaler }}, and {{ w.flashes }} flashes.

The wait from the release of the reset runs in four steps. The chip waits its start-up delay, {{ w.delay }}, which the sheet gives for the crystal setting the Uno's fuses select. The loader then toggles the board's LED {{ w.toggles }} times, {{ w.flash }} apart: {{ w.flashes }} flashes, {{ w.start }} in all, so the flashes end {{ w.flashes_end }} after the release. The loader waits for a host with its watchdog set to {{ w.watchdog }}. No character arrives, so the watchdog resets the chip at {{ w.reset_at }}. The chip waits its delay again, because a watchdog reset is followed by the same delay, and the loader hands over at once, since a watchdog reset is not a button press. The sketch's first edge comes {{ w.total }} after the release.

{{ figure("numbers-starting-timeline", "The loader's wait on one time line from the release of the reset: the chip's delay, the LED's six toggles, the watchdog's second in which the loader waits for a host, the watchdog reset and its delay, and the sketch's first edge. Worked from the sheets and the loader's source, not measured.") }}

The chip's figures are typical: the watchdog's {{ w.watchdog }} is the sheet's typical time-out at 5.0 V, and the delay is the sheet's figure at 5.0 V. The loader's comment beside its watchdog setting says 500 ms; that comment is out of date, and the setting is the one that runs.

This is the figure for Optiboot. Many Nano boards carry an older loader, ATmegaBOOT, which the Arduino tools offer as the Nano's Old Bootloader option, and it waits a different time. This section does not time it. The measurement below tells a reader which loader their board has: a first edge near {{ w.total }} is Optiboot's wait.

### Measure it

This section is NOT RUN: we have not measured it on a board. You need the board with program_loop, which {{ ref("numbers/program", "A program is numbers too") }} prints, its USB cable, a USB power bank, both probes, and a computer for loading.

1. Load program_loop from the computer as {{ ref("practice/sketches", "Load a sketch") }} says, with every probe off the board. Unplug the board from the computer ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}). While the board has no power, put both ground clips on GND, channel 1 on the pin marked RESET and channel 2 on D9. Then plug the board into the power bank.
2. Set both channels to DC coupling and 2 V per division, and move their zeros apart, so that the 0 to 5 V swing of each pin fits. Set the trigger to the edge type, the rising edge of channel 1, as {{ ref("scope-trigger/edge", "The edge trigger") }} describes, so that the release of the button starts the picture. While nobody presses the button, channel 1's trace stands high: put the level half way between its zero and that trace.
3. Set the trigger mode to Single ({{ ref("scope-trigger/modes", "Auto, Normal and Single") }}), then the pretrigger to {{ w.pretrigger }} ({{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}), and then the time per division to {{ w.span }}. The whole wait now fits on the screen after the trigger point. Single comes first, because in Auto the picture rolls at a setting as slow as this, and {{ ref("scope-controls/roll", "Roll") }} has no trigger point to move.
4. If the top line reads {{ says("SINGLE") }} or {{ says("STOP") }}, press {{ key("HOLD") }}. When it reads {{ says("SGL WAIT") }}, wait two seconds more, so that the part of the picture before the trigger point is taken.
5. Press the reset button, hold it for a moment, and let it go. Count the board's LED flashes by eye: {{ w.flashes }} of them, before the sketch starts. The picture is complete when the top line reads {{ says("SINGLE") }}.
6. Put time cursor A on the rising edge of channel 1 at the release, and time cursor B on the first rising edge of channel 2 ({{ ref("scope-measure/cursors", "Cursors") }}). Read the time between them, {{ says("dT") }}. That is the loader's wait.
7. Set the trigger mode back to Auto. Unplug the power bank, and then take both probes and their ground clips off.

**Check.** The wait should be about {{ w.total }}: two start-up delays of {{ w.delay }}, the {{ w.flashes }} flashes ({{ w.start }}) and the watchdog's {{ w.watchdog }}. The sheet's figures are typical, so the reading may differ from that by their tolerances, which the sheet gives only as typical. If the first edge comes earlier than {{ w.start }}, the sketch did not start after the watchdog: check that program_loop is the sketch on the board and that the reset was pressed, and write the reading down.

### In the instrument

The optional wireless module ({{ ref("mods/wireless-load", "The optional wireless module") }}) has its own chip and its own start-up. This section does not describe either.

**Read more.** {{ book() }}.
