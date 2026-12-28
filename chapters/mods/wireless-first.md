{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (step 4 of the C3 steps; the module may sleep until the instrument wakes it; "Update the module over Wi-Fi": GPIO7; the photograph of the S3: where its pads 7, GND, 3V3 and 5V lie); src:src/esp32/README.md (line 291: GPIO7; line 299: the address; lines 78 to 84; line 65); src:src/esp32/sdkconfig.defaults (BOOTLOADER_FACTORY_RESET, pin 7, OTA_DATA_ERASE, 1 second); src:src/esp32/main/ota/recovery.cpp (forcedRecovery, finish; the button Start module application); src:src/esp32/main/main.cpp (app_main, lines 543 to 548: when the module sleeps at start-up; standalone; run); src:src/esp32/main/sleep_timer.hpp (the two minutes); src:include/openosc/companion/protocol.hpp (the default password); src:src/esp32/main/network_identity.cpp (the password rule); src:src/esp32/README.md (Web interface language; the transports; Bluetooth LE); issue:674 (two owners' tests with GPIO7); release:v0.24.7 (the Panel's version) !#}
{#! open: The test of the module on its own: not done by us. The steps are the README's paragraph on GPIO7 and our reading of the module's source; one owner did it many times with a C3 (issue 674), and no source reports it with an S3. !#}
The file is written, and the module is still alone, with no wire to the instrument. Find out here whether it works: a module
that fails on the table is easy to load again, and one that is soldered in is not.

### Why the module stays alone while its USB cable is in

The wiki's rule is: "Never plug a USB cable into the SuperMini while it is connected to the instrument." It gives no reason. Ours
is this. The module's supply pad and its GND pad are wired to the instrument's own supply and ground, and the
instrument's ground is not isolated from its measurement inputs ({{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}).
A computer plugged into the module's socket would join its own supply and ground to them.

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
   **3V3** and **5V** in the other row.
3. Join 7 to GND with a thin insulated wire: hook one bare end through the hole of each pad, and hold it with tape. The end at GND
   must touch neither 3V3 nor 5V, or it shorts the module's supply. Look with the magnifying glass.
4. Put the USB cable in, from a computer or a USB charger. Wait ten seconds.
5. On a phone or a computer, look for a Wi-Fi network named `OpenOSC-` and six characters. Join it with the password
   **12345678**. The phone may say that the network has no internet: stay on it.
6. Open `http://192.168.4.1/` in a browser. The page of the module's Recovery opens, in English.
7. Lift the wire off pad 7 and tape its loose end down, clear of the module. Leave its other end where it is.
8. Press **Start module application** on the page. Do not leave this step out. A start with 7 at ground makes the module forget which
   program to run, and it starts in Recovery every time until this button is pressed. A module soldered in that state does not
   answer the instrument.
9. The network goes and comes back with the same name. Join it again and open the same address: the page now has more on it, with
   **Services** and the update page. That is the module's application.
10. Wait. With no instrument to talk to, the application goes to sleep after two minutes, and the network disappears. That
    is right.
11. Take the USB cable out, then the wire.

If no network appears at step 5, look at the wire first: a poor joint to GND gives the same picture. Then load the file
again and repeat the test. If the network still does not come, do not solder this module in.

GPIO5 joined to ground in the same way starts the application by itself, as a programmer: a network, and no web page. The test
with GPIO7 tells you more.

### Change the password at once

After the full image, the module's network has the password **12345678** (`src/esp32/README.md`, line 79). Anyone who can join
the network can reach the web page, which opens without a login. Change it as soon as the module runs in the instrument, before you
use the network for anything else. The new password has 8 to 63 characters, and the steps are in
{{ ref("settings/wireless-module", "Who can reach it") }}.

### What the module's web page offers {.checks}

The page can be read in English, German, Spanish, French, Italian, Russian, Ukrainian or Simplified Chinese: choose in
its header, and the module keeps the choice. The module's
files carry **OpenOSC Panel** 0.58.1, a page that controls the instrument: turn on
{{ says("Wi-Fi SCPI") }} under {{ says("Wi-Fi options") }} on the instrument, then open **OpenOSC Panel** in the web
page. The Panel follows the language you chose in the web page, unless you pick another with its own globe button. It fetches a translation
from the internet once, so on the module's own network it can stay in English. Your own programs reach the remote commands at TCP port 5025 of the {{ says("IPv4 address") }}.

**Bluetooth LE** stays off until you turn it on under {{ says("Bluetooth") }}, and the module keeps that choice too.
Pairing asks for the {{ says("BLE PIN") }}.

### Sleep and waking {.checks}

Wired to the instrument, the module sleeps when it is idle. {{ says("Sleep when idle") }} offers {{ says("Never") }}, 1, 5, 15 or 30
minutes, and the default is 15 minutes. The countdown starts again after the last client disconnects, or after an action in the
Wireless Module menu. A device joined to its network, a Bluetooth LE link, or an open SCPI or web connection keeps it awake
(`src/esp32/README.md`, line 82). To wake it, choose {{ says("Power") }} in {{ menu("Settings", "Wireless Module") }}.

Two things end that at once. The instrument, when you switch it off, asks the module to sleep. And a module that has
heard nothing from the instrument for two minutes sleeps by itself, whatever the setting says and whoever is joined to
it. Only its Development Mode, or an update in progress, keeps it awake.

### When the computer does not see the module {.checks}

Check that the cable carries data, not power only. Then repeat the BOOT and RESET steps of
{{ ref("mods/wireless-load", "Load the module before it is wired") }}: a sleeping module shows no serial port, and those steps wake it.
