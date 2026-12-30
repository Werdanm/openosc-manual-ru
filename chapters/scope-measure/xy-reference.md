{#! sources: wiki:Oscilloscope; zoyi:safety instructions (PDF p6); src:src/application/plot_actions.cpp; src:src/ui/scope/trace_move.cpp; src:src/ui/scope/control_groups.cpp; src:src/ui/scope/control_properties.cpp (Persistence, 0 ms); src:include/openosc/ui/scope/options.hpp (persistenceMs starts at 0); src:src/application/instruments/scope_keys.cpp (F4 and MENU while cursors are on); the figures of two sines, worked out here; locales/en.json !#}
Three views that are not about one waveform at one moment. The steps open {{ says("ANALYZE") }} with {{ key("F4") }}. If
{{ ref("scope-measure/cursors", "cursors") }} are on, {{ key("F4") }} selects the {{ says("Cursor") }} card instead: press
{{ key("MENU") }} then.

### XY mode

**For:** plotting one channel against the other instead of against time. Channel 1 moves the dot
left and right, channel 2 up and down. Used to compare two signals or to plot a component's behaviour.

Two sine waves of the same frequency draw a figure that shows how far apart in time they are: a line that climbs to the
right when they rise and fall together (one that drops to the right when one rises as the other falls), a slanted ellipse when one comes a little later, and at a quarter of a cycle an ellipse without a
slant. That one is a circle only when it is as wide as it is tall on the screen. The width follows channel 1's volts per
division, and the height channel 2's. So a flattened ellipse without a slant still means a quarter of a cycle.

Both probes' ground clips go on the circuit's ground, one identified common point, never on two different points. If
you do not know which point is the common, stop: see
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.

1. Switch on both channels.
2. Press {{ key("F4") }}, choose {{ says("Display") }}, then {{ says("View") }}.
3. Set {{ says("View") }} to {{ says("X-Y") }}.

Both channels must be on and visible, or you get {{ says("XY needs CH1 + CH2 enabled and visible") }}.
Switching to XY puts the trigger in Auto, turns persistence off and keeps the time per division at
100 ms or faster. {{ ref("scope-measure/cursors", "Cursors") }} do not work in this view. Set {{ says("View") }} back to
{{ says("Y-T") }} to return.

### Reference traces

**For:** keeping a copy of a good signal on screen to compare the next one with, for example before
and after you change a component.

1. Select the channel with {{ key("F1") }}, in the normal {{ says("Y-T") }} view.
2. Press {{ key("F4") }}, choose {{ says("Display") }}, then {{ says("History") }}.
3. Choose {{ says("Capture CH1 reference") }} (or CH2) and press {{ key("MENU") }}. A message says
   {{ says("CH1 reference captured") }}.
4. Close the panel. The copy stays on screen while the live trace carries on.

{{ says("Clear history and reference") }} in the same panel removes it. If the oscilloscope cannot take
a reference it says why, for example {{ says("Reference needs a visible Y-T channel") }}. Changing
between the normal grid and the square grid clears references too.

### Persistence

**For:** seeing the occasional odd shape that is too brief to notice. Old pictures stay and fade,
like the glow of an old screen.

1. Press {{ key("F4") }}, choose {{ says("Display") }}, then {{ says("History") }}.
2. Set {{ says("Persistence") }}: from 250 ms up to 10 000 ms, or {{ says("Infinite") }}. {{ says("0 ms") }}, where it starts, is off.
3. Close the panel.

Earlier pictures fade in three steps of brightness and disappear after the chosen time, in normal and
XY views. {{ key("HOLD") }} freezes what has accumulated. With {{ says("Infinite") }} the trail stays
until you choose {{ says("Clear history and reference") }}.

::: {.callout .try}
Set persistence to {{ says("Infinite") }} on the test signal, then move the trigger level out of the
wave so the picture drifts. The trail fills in all the positions it has passed through.
:::
