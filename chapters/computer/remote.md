{#! sources: wiki:USB-and-Remote-Mode; wiki:SCPI-Reference (the identity, parallel mode); src:src/application/remote/mode.cpp; src:include/openosc/usb/clock_policy.hpp; src:src/scpi/common.cpp; src:src/scpi/system.cpp; src:docs/SCPI_DESKTOP.md (identity and profile; released waveform records, error -230); locales/en.json !#}
**SCPI** (Standard Commands for Programmable Instruments) is a plain-text language that a computer uses to talk to an
instrument. A program sends a line such as `*IDN?` and the instrument answers with `OpenOSC`, a profile name, its serial
number and its firmware version. Commands can set a range, read a measurement, start a capture or save a file, so a computer can
do the job of the front panel. You do not need to know SCPI to use the instrument; this page is for when you want a
computer to drive it.

**You need:** the {{ board.label }}, a USB data cable, and a computer. The connection and its choices are in
{{ ref("computer/usb-modes", "USB modes") }}.

::: {.callout .safety}
Remote control does not change the USB isolation rule. While the instrument is on a computer, the ground clips of both
probes are joined to the computer's USB ground. Take every lead off the circuit before the cable goes in
({{ ref("safety/usb-not-isolated#before-cable", "What to do") }}). To measure with the cable in, put them back only on a circuit
whose common you know, which is separated from mains and which nothing else earths at another point:
{{ ref("safety/usb-not-isolated#what-to-do", "What to do") }} has the steps.
:::

### How the computer connects

On current operating systems the instrument appears as a USB instrument with two interfaces. The **USBTMC** interface
carries SCPI and binary waveforms, and is used by programs built on a VISA library. The **CDC** interface is a virtual
serial port that carries the same SCPI commands as text. The serial port needs no driver on current systems. To send a
command by hand, see {{ ref("computer/remote-commands", "The first command, in a terminal program") }}.

::: {.callout .jargon}
**VISA** is a standard library that programs use to talk to instruments over USB, Ethernet or serial links. **USBTMC** is
the USB class that VISA uses for instruments. You need it only if the program you use asks for it.
:::

Plug the cable straight into the computer, because USB hubs are a known cause of disconnects. The screen in use sets the
**profile**, the identity that the instrument reports: the oscilloscope profile or the multimeter profile. Switching between the
two reconnects the USB link, unless parallel mode is on (below): reopen the connection and check the answer to `*IDN?`.

### The name it gives

The profile name is not the model of your instrument. It is `DS1052` for the oscilloscope profile and `XDM1041` for the
multimeter profile, names that existing programs recognise. To read the model and the firmware version, send
`SYST:CAP?` and look for `MODEL=` and `FW=` in the answer. `SYST:PROF?` answers with the profile name alone. A saved setting,
`SYST:SET "usb.legacy_identity",OFF`, makes `*IDN?` put the model (`ZT706S` or `ZT703S`) where the profile name was; a program
written for the profile names may then not recognise the instrument, and `ON` brings them back.

{{ place("parallel") }}A program can also turn on **parallel mode** with `SYST:PAR ON`. The oscilloscope, the multimeter and the
generator are then served in one connection: changing screens does not reconnect it, and `SYST:PROF?` keeps the profile name
that was in force when parallel mode was turned on. `SYST:PAR?` answers `1` or `0`, and `SYST:PAR OFF` turns it off.
Then the identity follows the screen again, which can reconnect the link.

Parallel mode changes the instrument too. Outside it, the oscilloscope captures nothing while the meter is on the screen.
In it, both keep running, and the oscilloscope captures as its run and trigger state allow. The 1 kHz reference can then be on
the generator's terminal with the meter on the screen, too
({{ ref("generator/background", "The probe reference square wave") }}). The screen does not show whether parallel mode is on. Parallel mode is off after every start of the instrument, and only a program turns it on.

### Using the instrument while a computer reads

Outside Remote mode (below), the keys keep working while a program reads waveforms, measurements or pictures from the
instrument. A record that a program is still reading is held in memory, and when something done on the instrument needs that
memory, the instrument takes it back. The program is told: a reply not yet complete is filled out with zeros, or comes as
`NAN`, and `SYST:ERR?` reports error -230: ask for that reading again.

### Remote mode

The computer can take control of the instrument. Choose {{ menu("Settings", "Files & USB", "USB", "USB Remote") }}, or send
`SYST:REM ON`. The instrument refuses while the Recorder is open, or while a screenshot or a waveform is still
being saved. In Remote:

- the computer has control, and the local keys are locked;
- the screen stays on and keeps showing live data;
- the performance profile that runs stays as it is, because USB data works at every profile. A program may change the
  profile with `SYST:CLOC:MODE` ({{ ref("computer/remote-system", "Remote commands: system, status, files and menus") }}).

To leave Remote, hold {{ key("MENU") }} until the notice reads {{ says("USB Remote off") }}, or send `SYST:REM OFF`. That
hold only leaves Remote. It does not open Settings, as a held {{ key("MENU") }} does on a local screen: for Settings, let
go and hold it again. Holding {{ key("REL") }} still switches the instrument off, so do not use that key to leave. After
power-on the instrument is always in local mode.

The commands, in four tables, and the programs that other people have made to drive the instrument are in
{{ ref("computer/remote-commands", "The commands, and the programs that use them") }}.

::: {.callout .try}
Connect the instrument to a computer, with no lead on any circuit. If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter. Open its port in a terminal program ({{ ref("computer/remote-commands", "The first command, in a terminal program") }}) and
send `SYST:PAR?`. If the answer is `1`, a program has left parallel mode on: send `SYST:PAR OFF`, and reopen the connection if
it drops. Now send `SYST:PROF?`. The answer should be `XDM1041`. Press {{ key("MODE") }} for the oscilloscope screen, reconnect,
and send `SYST:PROF?` again: it should now say `DS1052`.
:::
