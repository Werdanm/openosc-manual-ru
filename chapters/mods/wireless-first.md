{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (step 4 of the C3 steps; the module may sleep until the instrument wakes it; "Update the module over Wi-Fi": GPIO7; the photograph of the S3: where its pads 7, GND, 3V3 and 5V lie); src:src/esp32/README.md (line 291: GPIO7; line 299: the address; line 65); src:src/esp32/sdkconfig.defaults (BOOTLOADER_FACTORY_RESET, pin 7, OTA_DATA_ERASE, 1 second); src:src/esp32/main/ota/recovery.cpp (forcedRecovery, finish; the button Start module application); src:src/esp32/main/main.cpp (app_main, lines 543 to 548: when the module sleeps at start-up; standalone; run); src:src/esp32/main/sleep_timer.hpp (the two minutes); src:include/openosc/companion/protocol.hpp (the default password); issue:674 (two owners' tests with GPIO7); src:src/esp32/partitions.csv (Recovery is the factory program: it starts whenever no other is chosen); web:Nologo, ESP32-S3 SuperMini, www.nologo.tech, the circuit dated 10/08/2024, read on 2026-12-28 (B+ on the BAT leg of a TP4054, fed from the USB socket); board:observed.probe_reference !#}
{#! open: The test of the module on its own: not done by us. The steps are the README's paragraph on GPIO7 and our reading of the module's source; one owner did it many times with a C3 (issue 674), and no source reports it with an S3. That the module starts in Recovery a second time without the wire (steps 5 and 6) is our reading of sdkconfig.defaults, partitions.csv and recovery.cpp. !#}
The file is written, and the module is still alone, with no wire to the instrument. Find out here whether it works: a module
that fails on the table is easy to load again, and one that is soldered in is not.

### Why the module stays alone while its USB cable is in

The wiki's rule is: "Never plug a USB cable into the SuperMini while it is connected to the instrument." It gives no reason. Ours
is this. The module's supply pad and its GND pad are wired to the instrument's own supply and ground, and the
instrument's ground is not isolated from its measurement inputs ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}).
A computer plugged into the module's socket would join its own supply and ground to them. On an ESP32-S3 with a pad **B+** there
is one more reason. In the circuit that one maker of the board, Nologo, publishes, a charger chip sends its current out at B+ while a cable is in the
module's socket. Wired to the instrument, it would push that current towards the instrument's cell, past the instrument's own charger.

### How you know the load worked

First, esptool's own output. It names the chip it found, and it verifies what it wrote. The chip named must be the one your
file is for.

After that the module shows nothing by itself, and that is no fault. Its program goes back to sleep at once unless the
instrument woke it (`src/esp32/main/main.cpp`, lines 543 to 548). So a missing network, or a serial port that has gone from
the computer, says nothing about the load.

### Test the module on its own

The module holds a second program, its **Recovery**, which starts when the pin GPIO7 is joined to ground as the module gets
its power. Recovery makes a Wi-Fi network of its own and can then start the module's application, so one test covers the
radio and both programs. The pin and the page are the project's, the order of the steps is ours, and we have not done them. One owner did them many times
with an ESP32-C3 (issue 674). We found no report with an ESP32-S3.

1. Take the USB cable out of the module.
2. Find the pads **7** and **GND**. On the S3 board in the wiki's photograph, 7 is the last pad of its row, and GND lies between
   **3V3** and **5V** in the other row.{% if board.inside is defined %} The drawing under {{ ref("mods/wireless-fit", "Which way round the module lies") }} names every pad.{% endif +%}
3. Join 7 to GND with a thin insulated wire: hook one bare end through the hole of each pad, and hold it with tape. The end at GND
   must touch neither 3V3 nor 5V, or it shorts the module's supply. Look with the magnifying glass.
4. Put the USB cable in, from a computer or a USB charger, and wait ten seconds. This start makes the module forget which
   program to run. From now on it starts in Recovery every time, until step 9.
5. Take the USB cable out again, and then the wire, both ends. Nothing is touched while the module has power.
6. Put the USB cable back in. The module starts in its Recovery, now without the wire.
7. On a phone or a computer, look for a Wi-Fi network named `OpenOSC-` and six characters. Join it with the password
   **12345678**. The phone may say that the network has no internet: stay on it.
8. Open `http://192.168.4.1/` in a browser. The page of the module's Recovery opens, in English: its heading ends in
   **Recovery**.
9. Press **Start module application** on the page. Do not leave this step out: a module soldered in while it still starts in
   Recovery does not answer the instrument.
10. The network goes and comes back with the same name. Join it again and open the same address: the page now has more on it, with
    **Services** and the update page. That is the module's application.
11. Wait. With no instrument to talk to, the application goes to sleep after two minutes, and the network disappears. That
    is right.
12. Take the USB cable out. It does not go in again once the module is wired.

If no network appears at step 7, look at the wire first: a poor joint to GND gives the same picture. Do steps 1 to 6 once more.
If there is still none, load the file again and repeat the test. If the network still does not come, do not solder this module in.

GPIO5 joined to ground in the same way starts the application by itself, as a programmer: a network, and no web page. The test
with GPIO7 tells you more.

{% if board.inside is defined %}
### Before you open the case: three readings

The module has passed, and the next section opens the instrument. While it is still closed, take the reading that you will
compare with at the end. Put a probe on the instrument's own test signal
({{ ref("scope-first/first-signal", "Put a signal on the screen") }}) and read its frequency and its peak-to-peak height. Do it
three times, a minute apart, and write all three down: how far they differ among themselves is the spread that a later reading
may have too. One ZT-706S gave {{ board.observed.probe_reference.readout_frequency }} and
{{ board.observed.probe_reference.readout_peak_to_peak }}, with the probe switch at
{{ board.observed.probe_reference.probe_switch }} and the channel set to match. Note your probe, its switch and the volts and
time per division as well: the reading at the end is taken with the same ones.

{% endif +%}
### When the computer does not see the module {.checks}

Check that the cable carries data, not power only. Then repeat the BOOT and RESET steps of
{{ ref("mods/wireless-load", "Load the module before it is wired") }}: a sleeping module shows no serial port, and those steps wake it.
