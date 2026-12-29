{#! sources: board:inside; board:observed.storage_page; src:include/openosc/board/zt706s.hpp; src:include/openosc/board/capabilities.hpp; src:include/openosc/settings/run_mode.hpp; src:boards/zt706s.json; src:platformio.ini; src:src/platform/control_latch.cpp; src:src/platform/power.cpp; src:src/platform/board.cpp; src:src/platform/clocks.cpp; src:src/acquisition/frontend.cpp; src:include/openosc/acquisition/frontend.hpp; src:src/acquisition/capture.cpp; src:src/acquisition/adc_clock.cpp; src:src/acquisition/trigger_gate.cpp; src:src/measurement/dmm/uart_dma.cpp; src:include/openosc/measurement/dmm/packet.hpp; src:include/openosc/measurement/dmm/meter_commands.hpp; src:src/generator/module_output.cpp; src:include/openosc/generator/frame_codec.hpp; src:include/openosc/generator/module_link.hpp; src:docs/AWG.md; src:src/display/panel.cpp; src:include/openosc/display/display.hpp; src:src/platform/input.cpp; src:src/storage/spi_bus.cpp; src:src/storage/nor_probe.cpp; src:src/ui/settings/information.cpp; src:src/recovery/screens.cpp; src:src/platform/battery_monitor.cpp; src:include/openosc/power/battery.hpp; src:src/usb/pcd_init.cpp; wiki:Mod-FPGA-and-Fast-ADC; wiki:Mod-Larger-NOR-Flash; wiki:Supported-Devices !#}
This section is about how the parts are joined. It has two drawings, because we know the joints in two ways. The first shows what the firmware's source says the processor is joined to. The second, under {{ ref("inside/blocks", "The jack end") }}, shows the joints at the jack end of the board that we followed by eye on photographs or read with a second meter. Everything here about the board's wiring is about {{ board.inside.seen }}, whose board is marked {{ board.inside.board.revision }}. Another unit, or another board revision, may differ. Neither drawing is a schematic: they say which blocks are joined, and a schematic would say which lead of which part is joined to which.

### How to read the drawing

A block diagram shows what an instrument is made of and which parts talk to which, and leaves out how each part is built. Each box is a block: one part, or one job that several parts do together. A line is a connection that carries a signal, a voltage that changes in a pattern that the other end understands. The grey box is the processor, the chip that runs the firmware. It reaches the rest of the board through peripherals, circuits inside the chip that are each built for one kind of job, and each peripheral reaches the board through leads.

::: {.callout .jargon}
**Lead.** One of the metal legs of a chip, which English-language data sheets call a pin. The processor here has 100.
:::

::: {.callout .jargon}
**Peripheral.** A circuit inside the processor built for one job, such as a timer, a serial link or a converter. It is joined to the outside through one or more leads.
:::

A row in a box reads: the peripheral in bold, the leads it uses, then what it does there. A lead is named as the firmware names it, a letter for its group (its port) and a number, as in PB12, and then, in brackets, by the number that ST, the maker of the chip, gives it in the 100-lead package. The numbers run round the chip from lead 1 ({{ ref("inside/lead1", "Find lead 1 of the processor") }}). Words used in the rows are in the glossary.

::: {.callout .jargon}
**Pull-up.** A resistor inside the processor, joined between a lead and the supply, so that the lead reads high until something pulls it low. Twelve of the keys use it: the firmware takes their leads as pressed when they read low. The lead of REL and the power key has none, and reads high when the key is pressed.
:::

::: {.callout .jargon}
**Serial link.** A connection that sends the bits of a byte one after another. How many leads it takes depends on its kind. The links to the meter chip and to the generator module are of the kind called UART: two leads, one for each direction, and no clock, so both ends must be set to the same speed. The link to the external flash, SPI, has a clock lead as well, which tells the other end when to take each bit. The speed of a UART is given in baud, which here is bits a second: at 9600 baud a byte, with its start and stop bits, takes about a millisecond.
:::

How we know each line is in its style. In the first drawing every line is solid: the firmware's source states it, and an arrowhead shows which way the source moves data or drives the lead. No line of it was followed with a meter: it is what the firmware does that the drawing shows. One line ends in an open circle: the source drives that lead, PE10, and says itself that it does not know what the lead joins. A solid outline is a part that a source names by its type (the processor, the ADC, the meter chip); a dashed outline is a block that the source names only by what it does.

{{ blocks("Our own drawing of how the firmware connects the processor to the other blocks of a ZT-706S. Every line is what the firmware's source states, and none was followed with a meter. Not a schematic; the table in the next section names the leads and the files.") }}

### The jack end

The second drawing shows the meter's current path. Three of its joints were traced on photographs first: the two jacks to their fuses, and the bare wire ({{ ref("inside/traced", "What can be followed on the photographs") }}). The two that reach the COM jack cannot be followed there, and were found with a second meter. A double line was read on ohms with that meter, the cell out, and has its figure beside it. The dashed line, the bare wire, was traced and not read.

{{ current_path("The meter's current path at the jack end of one ZT-706S, board marked " ~ board.inside.board.revision ~ ": read with a second meter where the line is double, only traced on photographs where it is dashed. Not a schematic: what else is joined to these points is not shown.") }}

Other points were read on continuity, with the cell out; {{ board.inside.measured.continuity_how or "each once" }}. A beep means that the resistance between the two points is low. No beep means that it was above that meter's threshold, not that the two points are isolated. These joints are in neither drawing.

{% set joints = [("spring_to_shield", "the cell holder's spring and the shield"), ("spring_to_scope_ground", "the cell holder's spring and the ground of the oscilloscope's sockets"), ("spring_to_generator_ground", "the cell holder's spring and the generator's ground terminal"), ("spring_to_usb_shell", "the cell holder's spring and the USB socket's shell"), ("spring_to_jack_tabs", "the cell holder's spring and the tab of each of the four meter jacks"), ("spring_to_wire_end", "the cell holder's spring and the bare wire's upper end"), ("spring_to_fuse_clips", "the cell holder's spring and each clip of both fuses"), ("usb_shell_to_shield", "the USB socket's shell and the shield"), ("usb_shell_to_scope_ground", "the USB socket's shell and the ground of the oscilloscope's sockets"), ("usb_shell_to_generator_ground", "the USB socket's shell and the generator's ground terminal")] %}
{% for key, words in joints +%}
- {{ words }}: {{ "not measured" if board.inside.measured[key] is none else ("beep" if board.inside.measured[key] is sameas true else "no beep") }}
{% endfor %}
