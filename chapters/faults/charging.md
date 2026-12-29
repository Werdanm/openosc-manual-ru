{#! sources: board:inside (cell, measured); src:include/openosc/power/battery.hpp; src:src/ui/components/battery_indicator.cpp; src:include/openosc/ui/components/battery_indicator.hpp:10-16 (while charging, Percent shows a number only at 100); src:include/openosc/power/battery.hpp:127 (while charging the percentage is held at 99 from the next average of 2 s on); src:src/application/power_policy.cpp; src:src/platform/battery_monitor.cpp; wiki:Mod-Battery-Charger !#}
Charging does not show, or never ends. The good instrument and the unit are explained in {{ ref("faults/order", "Two instruments, and the order of work") }}.

With the USB cable in, the battery indicator shows charging while the external-power line is high and the charge-status line is not: the figure reads {{ says("CHG") }} when the display is set to volts or percent, and the icon, which is the default, shows an empty bar and a plus. When the status line goes high with the cable in, the firmware takes the charge as full: {{ says("CHG") }} gives way to a figure, or the plus goes and the bars come back. In the first seconds after you plug in a full cell, Percent can still show 100 %.

Full is the charger's own line. It is never a voltage, so it does not tell you what the cell was charged to. If our part is the ME4086, its sheet has the line high when the charge is complete, and also on a temperature fault and in sleep (Micro One's sheet, page 12, Table 1), so a stop in charging does not show that the cell reached its end voltage. We have not traced that this part drives the instrument's line.

### Charging does not show

1. Take every lead off the circuit, on both instruments ({{ ref("safety/usb-not-isolated#before-cable", "What to do") }}).
2. With both cases closed and neither cell full, plug the good instrument and then the unit into the same charger with the same cable. Each should soon show {{ says("CHG") }}, or the plus in the icon. If one does and the other does not, the difference is in that instrument.
3. Take the unit's cell out and measure it as {{ ref("opening/charger-test", "Put the cell on the meter") }} says. A cell under 2.5 V has been emptied too far: it is not charged again, but replaced ({{ ref("faults/power", "The unit is dead") }}). At 0 V a protection circuit under the sleeve may have cut the cell off. The meter cannot tell that from an empty cell, so replace it too.

### Charging never ends, or ends too soon

Take every lead off the circuit before the cable goes in, as above. Do not let the unit run to an end that you do not know: a charger that goes too high looks the same as one that does not stop. {{ ref("opening/charger-test", "The charge in steps") }} has a stop for both, and the good instrument is the second meter. The table there says what each reading means. A figure above {{ board.inside.cell.charger_kind_threshold }} comes from a charger that goes higher than a cell for 4.20 V may: one made for 4.35 V, or one that no longer holds its voltage. Do not charge such a cell in that instrument again.

- **The battery figure stops rising and the indicator still shows charging.** The charger holds its voltage and does not report the end. Take the cable out and measure the cell: the reading is the charger's own voltage, or a little under it. The running instrument may be the reason, because a charger ends when the current is small, and the instrument draws some. If the cell reads no more than its data sheet allows, plug the cable in again with the unit switched off, and watch the red light in the power key: it flashes or goes out when the battery is full (the manufacturer's manual, page 29).
- **The figure stays low and hardly rises.** Charge the unit's cell in the good instrument for ten minutes. If the figure rises there, the unit's charger or its way to the cell is the suspect. If it does not, it is the cell.
- **The back of the case gets hot.** Take the cable out and read {{ ref("opening/cell-hot", "A cell that is hot, smoking or hissing") }}.

A reading of {{ says("CHG") }} with no cable is reported: the source records that the external-power line, which it says is "not proven VBUS", can stay high after the cable is pulled, as it did on a ZT-703S. We have not charged a cell to its end on our board with this method. If a unit does that, {{ says("CHG") }} is no sign of a charge: go by the cell on the meter.
