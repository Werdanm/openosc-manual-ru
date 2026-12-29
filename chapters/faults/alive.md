{#! sources: src:src/main.cpp (lines 21-25: holding F2 as the instrument switches on starts Recovery); src:src/display/panel.cpp:21-48 and src:src/main.cpp:45-48 (the processor drives the screen one way and reads nothing back from it: the start of the display can fail only on the processor's own display clock or display controller, so Recovery goes on to its menu and its USB drive with a dead screen, cable or backlight); src:src/usb/device.cpp:12-31 (starting the USB drive does not wait for a computer: USB DISK AVAILABLE is shown with no cable too); src:src/recovery/controller.cpp:56-63 (USB DISK AVAILABLE or USB DISK START FAILED when the storage is ready, STORAGE NOT AVAILABLE or the storage's own error when it is not; the drive starts as the main menu appears); src:locales/en.json (USB Remote: hold MENU to exit; Bad settings archived; defaults written; Bad settings archived; backup copy restored); src:include/openosc/generator/waveform.hpp (the 1 kHz reference: half of each cycle high, 3.0 V at the module's factory setting); board:observed.storage_page (read once on one ZT-706S); board:generator_terminals (signal and ground); src:src/recovery/screens.cpp:27 (Recovery's main menu: NOR:, the chip's ID and its size); src:src/acquisition/frontend.cpp and src:src/platform/control_latch.cpp (the processor sends the control word that sets the ranges and the meter's supply, another one for each of the two screens; the relays were heard, which bit drives which is not traced) !#}
This section answers one question: is the processor running? The processor is the chip that runs the instrument's programs. Each part starts from a symptom and gives one check with the case closed.

"The good instrument" is a second meter or oscilloscope that you know works. The order of work is in {{ ref("faults/order", "Two instruments, and the order of work") }}.

These checks switch the instrument on again and again, and one puts a USB cable in it. So first take every lead off the circuit, the generator's signal lead before the others: {{ ref("safety/usb-not-isolated#before-cable", "What to do") }}.

### The first check: Recovery

Recovery is a small program in the instrument for installing firmware. It starts when you hold {{ key("F2") }} as the instrument switches on. If Recovery starts, the processor is running: Recovery runs on the same processor, but it does not depend on the installed firmware or its settings.

1. Switch the instrument off. Hold {{ key("F2") }} and switch it on. Keep the key held until the Recovery screen appears.
2. Read the status line at the bottom of the screen.
   - {{ says("USB DISK AVAILABLE") }} means Recovery started, read the storage, and started the USB drive.
   - {{ says("USB DISK START FAILED") }} means Recovery started and read the storage, but the USB drive did not start.
   - {{ says("USB READ ONLY. CHECK FAT") }} means Recovery started, read the storage and started the drive, but the file system did not pass its check, so the computer can read it and not write to it ({{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }}).
   - {{ says("STORAGE NOT AVAILABLE") }}, or another message about the storage in that place, means Recovery started but could not read the storage, the flash chip that holds the instrument's files.
3. Switch off again.

If no clear picture appears, one of the next two parts applies: the first when the backlight is on, the second when the screen is dark.

### The picture is dark or garbled, but the backlight is on

The backlight is the light behind the screen.

1. Switch on holding {{ key("F2") }}, as in the first check.
2. If Recovery shows a clear picture, the screen works. That points to the installed firmware or its settings. Install the firmware again, as in {{ ref("install/firmware", "Install the firmware") }}.
3. If Recovery is dark or garbled too, the suspects are the screen, its flat cable (the ribbon that joins the screen to the board) and the lines that drive it. With the case closed there is no further check. {{ ref("faults/order#ends", "Where the checks end") }} says what you can look at inside, and what would be exchanged.

The known-good value is the picture that Recovery draws. It comes from the firmware.

### The screen is dark, but the instrument seems to run

Press {{ key("MODE") }}. On our instrument small clicks come from inside the case as the function changes. A relay is a
small switch that a coil moves with an electric current, and the clicks are relays changing over: a sign that the
instrument is running its program. The check that needs no screen at all is Recovery's USB drive:

1. With every lead off the circuit, connect the instrument to a computer with a USB cable that carries data.
2. Switch the instrument off. Hold {{ key("F2") }} and switch it on, and keep the key held for a few seconds.
3. Watch the screen and the computer. Recovery starts its USB drive as soon as its menu is ready, whether or not the
   screen shows it. If a new drive appears on the computer and the screen stays dark, the processor runs and has read the
   storage, and the suspects are the screen, its flat cable and its backlight: {{ ref("faults/order#ends", "Where the checks end") }}.
   If the screen shows Recovery's menu, it works, and the part above applies.
4. If no drive appears, try the cable and the port on another device first. If they are good, a missing drive still does
   not say which part has failed: the processor may not run, the storage may not be read, or only the USB side may have
   failed. Recovery has a line for each of the last two, and the dark screen hides it.
5. The clicks tell more. Take the USB cable out, switch off, and switch on without {{ key("F2") }}. Press {{ key("MODE") }}
   a few times on the unit, then on the good instrument. Only the processor reads the key and changes the function, so if
   the unit's relays click too, its processor runs. Then something else has failed besides the screen: the storage, the USB
   side, or the {{ key("F2") }} key, without which Recovery does not start. We heard the clicks on one instrument, and have
   not compared two.
6. If you hear nothing, that alone proves nothing. Go on with {{ ref("faults/power", "Power, start and charging") }}. If that
   finds no fault either, the board's supply or the processor is the suspect: {{ ref("faults/order#ends", "Where the checks end") }}.

The known-good value is the firmware's: once it has read the storage, Recovery tries to start the drive. So a drive that
appears is proof, and a missing one is not. The check of the check is the cable: a cable and a port that show another USB
drive on the same computer.

### One key does nothing, and the others work

1. Press the dead key again, then a key that you know works.
2. If every key does nothing, read the top of the screen. If it says {{ says("USB Remote: hold MENU to exit") }}, the computer controls the instrument over USB, and its keys are not read. Remote is that mode. Hold {{ key("MENU") }} to leave it. If it does not say that, start Recovery, as in the first check, and press {{ key("↑") }} and {{ key("↓") }}. If they move the marker there, the keys work: install the firmware again ({{ ref("install/firmware", "Install the firmware") }}). If Recovery does not start or its marker stays, the keypad or the way from it to the processor is the suspect: {{ ref("faults/order#ends", "Where the checks end") }}.
3. If only one key does nothing, its contact on the rubber keypad or its place on the board is the suspect. {{ ref("faults/order#ends", "Where the checks end") }} says what to look at inside.

The known-good value is the message text that the firmware shows.

### The settings are lost, or the screen says Bad settings archived

The settings are kept in the instrument's storage, a flash chip: a memory that keeps its contents with no power. Check the storage page: {{ menu("Settings", "Device", "Storage") }}.

1. Read the line for External NOR. NOR is one kind of flash memory. On our instrument it reads {{ board.observed.storage_page.external_nor }}. Read the JEDEC line: it is what the chip sends back when it is asked to identify itself, and ours reads {{ board.observed.storage_page.jedec }}.
2. We read those two figures once, on one instrument, and we have not matched them to a marking on its chip. Read them on your own instrument. The wiki gives 16 MiB for the instrument as it is sold. A larger chip that has been fitted ({{ ref("mods/flash-change", "Change the storage chip") }}) shows its own size. The JEDEC line is the chip's answer to being asked who it is. It is not a test of the chip.
3. If the storage page is right, the chip answers, its size is the one it reports, the file system mounts ({{ says("FAT: Mounted") }}) and its free space can be counted. That does not show that a write holds or that a file reads back whole, so a right page does not clear the chip: {{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }} has the check of the files. {{ says("Bad settings archived; defaults written") }} means the instrument could not read its settings file and wrote the defaults. {{ says("Bad settings archived; backup copy restored") }} means it put back the copy it keeps.
4. If the storage page is wrong, or the chip is not found, start Recovery: its main menu shows the same ID and size after {{ says("NOR:") }}. If they are right there, install the firmware again. If they are wrong there too, the chip or the way to it is the suspect. {{ ref("mods/flash-change", "Finding the chip") }} says how to find it on the open board by continuity, and what a new one must match.
