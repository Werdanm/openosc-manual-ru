{#! sources: wiki:Oscilloscope; wiki:Signal-Generator; zoyi:probe (ZT-706S manual, PDF p13-14); zoyi:probe (ZT-703S manual, PDF p13-14); src:include/openosc/settings/instrument_preferences.hpp; src:src/ui/editors/channel_editor.cpp; src:include/openosc/generator/module_output.hpp; locales/en.json; board:probe (the leaflet of the P2060 probe) !#}
A probe is the cable with a tip that carries the signal from your circuit to the instrument. The probe
has a small switch on its body with two positions, **X1** and **X10**. The switch sets how much
the probe shrinks the signal before it reaches the instrument. The instrument must be told the same number, so
that its volts per division are right.

**What it is for.** Making the volts on the screen match the volts at the probe tip.

**When would I use it?** Every time you change the switch on the probe, and once when you first connect a
probe. You also need it when a voltage reading looks ten times too big or too small.

::: {.callout .safety}
Keep your fingers behind the protective collar on the probe body. Do not touch the metal parts on the top of the probe
when it is connected to a high-voltage source.
The limits for the probe are in {{ ref("safety/limits", "What the inputs can take") }}.
:::

### Set the probe ratio

The instrument starts each channel at {{ says("1:1") }}, which is the same as X1. The list offers 1:1, 10:1, 20:1, 50:1,
100:1, 200:1, 500:1, 1000:1 and 10000:1. The Position card on the screen shows the current ratio with a lower
case x: {{ says("x1") }} for 1:1, and {{ says("x10") }} for 10:1.

These are the choices for a voltage probe. In the channel panel, the row {{ says("Type") }} above {{ says("Probe") }}
reads {{ says("Voltage") }} then. {{ says("Current") }} is for a current clamp: the list then holds the clamp's scales
and the channel reads amperes, as in {{ ref("scope-measure/current-probe", "Current on the oscilloscope with a clamp") }}.

1. Look at the switch on the probe. Note whether it is at **X1** or **X10**.
2. Hold {{ key("F1") }} for a moment. By default this opens the probe list for the selected channel directly. The
   same list opens from {{ key("MENU") }} on the scale, then the channel panel, then the {{ says("Probe") }} row, or from
   {{ key("F2") }} in the channel panel.
3. Choose the ratio that matches the switch: {{ says("1:1") }} for X1, or {{ says("10:1") }} for X10. Use {{ key("↑") }} or
   {{ key("↓") }} to move through the list.
4. Press {{ key("MENU") }} to keep it. If the channel panel is still open, press {{ key("F4") }} to close it.
5. Look at the Position card, under {{ key("F2") }}. It reads {{ says("CH1 DC x1") }} for 1:1. For 10:1 it
   reads the same with {{ says("x10") }}.

::: {.callout .jargon}
**X1** and **X10** name the two positions of the probe's switch. In X1 the probe passes the signal as it
is. In X10 it makes the signal one tenth as large before it reaches the input. A {{ says("10:1") }} ratio in the
instrument tells the readings to allow for that.
:::

The manufacturer's manual gives one reason for using X10: to use the full bandwidth of the oscilloscope, set the
switch to 10, or use a probe with a higher specification. The X10 range also takes a higher input voltage, as the probe's limits show.

::: {.callout .why}
If the probe switch is at X10 and the instrument is at 1:1, every voltage reading is ten times too small. The
instrument reads one tenth of the voltage at the tip and does not know it. Time and frequency readings do not change.
{% if board.observed is defined and board.observed.probe_reference is defined %}
On one ZT-706S the instrument's test signal, nominally 3.0 V high, read as {{ board.observed.probe_reference.screen_read }}: the probe's
switch was at {{ board.observed.probe_reference.probe_switch }} and the channel at {{ board.observed.probe_reference.channel_setting }}.
{% endif %}
:::

### Compensate the probe

The manufacturer's manual recommends this check when you first connect a probe to the oscilloscope. A probe that is
not adjusted to the channel distorts fast edges and may give measurement errors. The check uses the instrument's own
1 kHz square wave. If {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off, set your
generator to a 1 kHz square wave, as in {{ ref("generator/what-for", "What a signal generator is for") }}.

1. Set the probe's switch to X10 and the channel to 10:1. {% if board.probe is defined %}The adjustment is for the X10 position, says the leaflet of
   the {{ board.probe.model }} probe, the one in the box of the {{ board.label }} we photographed.{% else %}OpenOSC's documentation gives this square
   wave for adjusting a probe at X10.{% endif +%}
2. Check in the channel panel that {{ says("Filter") }} is {{ says("Off") }}. A low-pass filter rounds the corners too, and it
   stays set after a restart and after Auto Setup ({{ ref("scope-controls/filter", "Filter a channel") }}).
3. Connect the probe to channel 1 and to the square wave, as in
   {{ ref("scope-first/first-signal", "Put a signal on the screen") }}. The ground clip stays free, away from anything metal.
4. Press {{ key("AUTO") }}: a tap on the Quick setting, the default, or a hold of two seconds on Classic. See
   {{ ref("scope-first/auto-setup", "Let Auto Setup do the work") }}.
5. Look at the top corners of the square wave. The manufacturer's manual names three results. With **Compensation
   Normal** the top is flat up to the corners. With **Overcompensation** it overshoots at the corners. With
   **Undercompensation** the corners are rounded.
6. If the top is not flat, turn the trimmer, the probe's small adjusting screw, a little. Use the adjustment rod that comes
   with the probe, or a non-metal rod of the same kind. Look at the picture again, and go on until the top is flat. The
   trimmer is in the body of the plug that goes into the instrument{% if board.probe is not defined %}, as the manufacturer's manual draws it{% endif %}.

### When it goes wrong

- **The voltage reading is ten times too big or too small.** Check the probe switch first. Then check the Position
  card. The two must match.
- **The corners of the square wave are not flat.** Switch the channel's {{ says("Filter") }} off. If they stay that way,
  compensate the probe, as above.
- **The channel reads in amperes.** {{ says("Type") }} is {{ says("Current") }}. Set it to {{ says("Voltage") }}, then check
  {{ says("Probe") }}: it can be left at 10:1, 100:1 or 1000:1.

::: {.callout .try}
Set the instrument to 10:1 with the probe switch at X10. Look at the Position card and the picture. Then
set the instrument back to 1:1 and look again. The same signal's voltage now reads ten times smaller on the screen.
Put the instrument back to 10:1 before you finish, so that it matches the switch.
:::
