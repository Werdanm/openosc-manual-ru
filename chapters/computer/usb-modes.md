{#! sources: wiki:USB-and-Remote-Mode; src:src/application/usb_auto.cpp; src:include/openosc/usb/auto_policy.hpp; src:include/openosc/settings/preferences.hpp; src:include/openosc/usb/clock_policy.hpp; src:src/application/run_mode_actions.cpp; locales/en.json !#}
The {{ board.label }} can be connected to a computer by its USB port. The USB port does two jobs: it carries power, and
it can carry data, so that a computer program can control the instrument and read its measurements. The **USB
controller** setting decides whether the data side is switched on, and when.

**You need:** the {{ board.label }}, a USB data cable, and a computer. Before you plug the cable in, take every lead off the
circuit ({{ ref("safety/usb-not-isolated#before-cable", "What to do") }}), and read the warning below.

::: {.callout .safety}
**The USB port is not isolated from the measurement inputs.** While the instrument is connected to a computer, the ground clips
of both probes are joined to the computer's USB ground. Measuring a circuit with another ground potential, such as
mains-powered equipment, a car or anything not floating, can short that potential through the instrument and the computer: it
can damage both and is dangerous. Unplugging the USB cable, running on battery or using a USB isolator only takes the
computer out of that path: the ground clips of both probes and the generator's ground stay joined to each other. None of
them shows that a circuit is separated from mains. If you do not know which point is the circuit's common, or do not know
that it is separated from mains, do not connect.

Something else may already join a point of the circuit to earth, the earth contact of a mains socket: the same or another
computer, a bench supply, a second oscilloscope.
Look for it before you clip on. With the cable in, your ground clips join the circuit's common to the computer's ground. If
another point of the circuit is already earthed, that shorts the two points: unplug the cable, or take the other connection away.

The reasons, and the order of the steps, are in {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
:::

### The three choices

Open {{ menu("Settings", "Files & USB", "USB", "USB controller") }}. The row offers three choices:

| Choice | What it does | When to use it |
|------------|----------------------------------------------|----------------------------------------|
| **Enabled** | USB data is on, in every performance profile. | The default. Use it when a program on the computer must reach the instrument. |
| **Disabled** | The application's USB data controller is off. The cable still connects power and ground, so Disabled does not isolate the instrument: the ground clips of both probes stay joined to the computer's USB ground. | When you want the USB data link off, for example to stop a program reaching the instrument. |
| **Auto** | The instrument switches the data controller on when a computer is there, and off when none is. | When you connect to a computer now and then and do not want the controller running in between. |

USB data works in every performance profile. When the profile changes, the instrument drops off the computer once and
comes back: open the connection again in your program. {{ ref("scope-controls/performance", "Performance profiles") }}
describes the profiles. The project says it tested this on a ZT703S; we have not tried it on an instrument.

### How Auto decides

Auto tries to connect at start-up, and again whenever USB power appears. The timings below are the ones the firmware
uses:

- If no computer answers within five seconds of the controller joining the bus, the controller turns itself off.
- While USB power stays present after a failed attempt, the controller retries after thirty seconds, then after sixty seconds,
  then every two minutes.
- Once a computer is found, Auto keeps the link on while USB power is present, including when the computer sleeps.
- When both the computer's activity and the USB power are gone for five seconds, the controller switches off.

::: {.callout .tip}
If a computer cannot see the instrument on Auto, choose **Enabled**. It keeps the data side on, and it is the simplest
choice for a computer that stays connected. It cannot cure a cable that has no data wires.
:::

The screen confirms each change with a short message: {{ says("USB controller enabled") }},
{{ says("USB controller off") }}, or {{ says("USB controller Auto") }}.

### Before an older firmware

Auto appeared in a later firmware. If you have been using Auto and want to load an older version, first choose
**Enabled** or **Disabled** and save it, so the older firmware starts with a choice it knows. The project's downgrade
notes give the full steps.

### What can go wrong {.checks}

- **The computer does not see the instrument.** Check the cable carries data, not only power. Plug it straight into a port on
  the computer, because disconnects are known through USB hubs. Then, on Auto, choose Enabled.
- **The connection drops now and then.** Use a direct port, not a hub. On Auto, the controller can switch off when both the
  computer and the power are gone for five seconds; that is the intended behaviour, not a fault. Above 200 MHz the
  processor takes its current in larger steps, which can upset the link; the firmware works against this while a
  computer is there. If the link still drops in a faster profile, choose 200/100 and see whether it stops.
- **The screen says {{ says("Enable USB controller first") }} when you choose USB Remote.** The controller is Disabled, so
  there is no link to take control over. Choose **Enabled** in the USB controller row, then choose USB Remote again.
- **The screen says {{ says("USB Auto: no computer found") }} when you choose USB Remote.** The controller is on Auto and has
  switched itself off, because no computer answered. Take the leads off the circuit first. If no computer is connected,
  connect one. If one is, use a cable that you know carries data, in a port on the computer itself: pulling the cable out and
  plugging it in again starts a new attempt at once. Or choose **Enabled**, which goes on waiting for the computer.
- **You are about to measure a circuit that may not be floating.** Do not connect until you know its common, what already
  earths it, and that it is separated from mains: see {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
  Unplugging the cable tells you none of the three.

::: {.callout .try}
With no lead on any circuit, connect the instrument to a computer with the USB controller on Enabled. Check that the computer lists the instrument. Then set
the choice to Disabled, and check that the computer no longer lists it, while the instrument still charges. Set the choice back
to Enabled before you leave.
:::

For what a computer does once it is connected, see {{ ref("computer/remote", "Remote control") }}.
