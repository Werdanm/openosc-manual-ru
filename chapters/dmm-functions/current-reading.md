{#! sources: wiki:Multimeter; src:include/openosc/measurement/dmm/charge.hpp; src:src/ui/screens/meter_screen.cpp; zoyi:current (ZT-706S manual, PDF pp29-30; ZT-703S manual, PDF pp29-30) !#}
This section follows {{ ref("dmm-functions/current", "Current") }}, where the meter goes into the loop. Here is what its
reading shows, what the charge counter adds up, and what to do when something goes wrong.

### What the screen shows while you measure

The number is the current in the loop, with a sign: a minus sign means the current runs the other way through the
meter. The top left shows {{ says("DC") }} for a steady current and {{ says("AC") }} for a changing one. Pressing
{{ key("F3") }} or {{ key("F4") }} again moves between DC and AC in the same group, as {{ ref("dmm-functions/current", "Current") }} describes.

### The charge counter

For DC current, the meter can add up the charge that has passed. Select DC amps or DC milliamps, and the counter
shows the total under the digits. Small totals are in **mAh** (milliamp-hours), and larger ones in **Ah**
(amp-hours). A negative current takes charge away from the total. The counter starts again when you change to another
function, and it keeps its total when you change the range.

The total tells you how much charge has passed through the circuit. You can compare it with the capacity printed on a
battery to estimate how much of that capacity the circuit has used. The counter pauses while the meter reads an
overload, an invalid reading, or a gap of more than two seconds in the readings, and it keeps the total it had. It also leaves
out the false readings that the meter can send while it changes range, as
{{ ref("dmm-tools/statistics", "Statistics and the trend chart") }} explains.

### What can go wrong

- **The LED stays dark.** The loop is open somewhere, the LED is the wrong way round, or the battery is flat. Disconnect the
  battery first, then check each connection and the LED's direction, and connect it again. If it still stays dark, disconnect the battery again,
  take the meter out, join its gap with a wire, and connect the battery. An LED that lights now points to the meter's part of
  the loop: a lead, the jack, or a blown fuse behind it ({{ ref("safety/current-jacks#fuse", "If a fuse has blown") }}).
- **{{ says("OL") }} on the screen.** The current is more than the range can show. Disconnect the battery before you move any
  lead. Then compare the largest current you expect, with the surge at switch-on, with the marking at the jack you use:
  {{ board.markings.ma_jack }} at the **mA** jack, {{ board.markings.a_jack }} at the **10A** jack. If it could reach the
  **mA** marking, use the **10A** jack; if it could reach that one too, do not measure it with this meter
  ({{ ref("safety/current-jacks", "The current jacks") }}). Only when it stays well below, choose a higher range or
  {{ says("AUTO") }}, before you connect the battery again
  ({{ ref("dmm-tools/ranges", "When the range is overloaded") }}). A higher range never raises what the jack can take.
- **The reading is zero while current flows, or far higher than you expect.** The probes are not in series with the loop. With
  both on the same wire they read zero. Across a part, the current goes through the meter instead of the part: across the
  1 kΩ resistor, nothing limits the LED's current any more. Across the battery, they make a short circuit through the meter,
  and the reading is zero once the fuse has blown. In each case disconnect the battery at once, before you move either lead.
  Then open the loop and put the meter in the gap, so that it is the only path across it. If the LED now stays dark, go
  through the first point of this list.
- **Overheating or a smell from the leads.** At once, switch off or disconnect the circuit's supply: disconnect the
  battery. Then, with the battery still disconnected, check the circuit and the jack.
