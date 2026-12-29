{#! sources: circuits/parts.yml (bt-9v, a-nano, hook-leads, cellholders); the owner's notes of 2026-12-10 (the AA and AAA holders with wire leads, joined in series; that most homes keep AA and AAA cells for remote controls, flashlights and toys, and can fill the holders from a drawer); course/datasheets.yml panasonic_alkaline (Panasonic's Alkaline Batteries for Professionals Handbook, 2019: the 1 kHz impedances on pp. 15, 18, 27 and the 9 V battery's six cells on p. 12) and course/examples.yml six-aa-z, six-aaa-z, block-z; Energizer's bulletin "Battery Internal Resistance" v1.1.0 (the 1 kHz impedance is less than the total effective resistance); datasheet:Energizer 522, Form 522GL1019 (no resistance figure, so Panasonic's figures are used for all three); course/datasheets.yml uno_r3_usb (Arduino A000066 schematic, UNO-TH_Rev3e) and nano_usb (Arduino A000005 schematic, NanoV3.3); DECISIONS.md P2, R7, R22; course/examples.yml block-9v, cells-nimh, cells-liion (the nominal voltages of parts/cell's table); this manual: practice/building, dmm-first/battery, parts/cell, power/rails, safety/usb-not-isolated, generator/background !#}
{% set z = ex("ds-panasonic-alkaline") %}{% set za = ex("six-aa-z") %}{% set zb = ex("six-aaa-z") %}{% set zk = ex("block-z") %}
{% set six = ex("block-9v") %}{% set nimh = ex("cells-nimh") %}{% set liion = ex("cells-liion") %}
{% set u = ex("ds-uno-r3-usb") %}{% set n = ex("ds-nano-usb") %}
A circuit needs a source of power, and every circuit in this manual uses one of three: a 9 V battery, a USB power bank
for the small computer board, or the instrument's own generator. None needs mains, and nothing from a wall socket
belongs on a breadboard. This section says how each one is connected, and how you check the battery before you rely
on it.

### The 9 V battery

The 9 V battery takes either of two forms, and this part means either when it says "the 9 V battery". The first is six
AA or AAA cells in series, in plain holders with wire leads: a holder of four and a holder of two, for example, or two
holders of three. Join the holders plus to minus, so that the six cells are in one chain: the minus wire of one holder
and the plus wire of the next go into one row of the breadboard that nothing else uses. Put the chain's two end wires
into the long rails at the edge of the breadboard: the wire from the plus end into the rail you use as +9 V, the wire from
the minus end into the rail you use as ground. Most homes can fill the holders from a drawer. The second form
is a 9 V block, which snaps into a clip with two wires.

Read the voltage printed on the cells before you fill the holders. Take six of one kind and one age, each
marked {{ six.each }}: together {{ six.total }}. Rechargeable nickel-metal hydride cells are marked {{ nimh.each }}: six give {{ nimh.total }}, and the
voltages and currents that this part works out for {{ six.total }} come out lower with them. Leave out every cell that is marked
with any other voltage. Some lithium-ion cells have the size of an AA cell and a nominal voltage of {{ liion.each }}
({{ ref("parts/cell", "Cells and batteries") }}): six of those would put {{ liion.total }} on circuits built for {{ six.total }}. An
electrolytic capacitor of the kit may be marked for less than that.

{{ figure("battery-clip", "The 9 V block on the breadboard. The clip's red wire goes to the rail you use as +9 V, its black wire to the ground rail.") }}

The clip's red wire is the block's plus side and the black wire its minus side. Its two wire ends go into the same
two rails, the red one into +9 V and the black one into ground. Use the same two rails every time, with either form.

While you build, the battery is **open**: the clip is off the block, or one cell is out of each holder. A full holder is a
battery by itself, and its two bare wire ends short it if they touch. While the battery is open, its two wires go into the
rails, or into the rows a step names. To connect the battery then means to press the clip onto the block, or to put the
cells back, each the way round that its holder shows. To disconnect it means to take the clip off, or one cell out; the
wires may stay where they are. Before you move one of its wires, open it fully: the clip off, or a cell out of each
holder. In this way no bare wire end hangs in the air with a battery behind it.

When a step names the battery's red wire and its black wire, it means its plus wire and its minus wire: on the holders,
the wires from the plus end and from the minus end, whatever their colour.

A battery is rarely exactly 9 V. A new one reads a little more, and the reading falls as it is used. Measure it
before you build, as under "Measure it" at the end of this section, and again when a circuit behaves
strangely: a flat battery is the most common fault of all.

What a short can draw from the supply is why two rules come first: look for a short before the supply goes on, and
connect it last ({{ ref("bench/safe", "Stay safe while you build") }}). One maker, Panasonic, gives the same figure for
all three forms in its handbook for alkaline batteries: the impedance of a fresh cell or battery measured at 1 kHz,
{{ z.z_lr6 }} for an AA cell (page {{ z.z_lr6_page }}), {{ z.z_lr03 }} for an AAA cell (page {{ z.z_lr03_page }}) and
{{ z.z_6lr61 }} for a 9 V block (page {{ z.z_6lr61_page }}). Worked from those, six AA cells could put about
{{ za.current }} into a dead short, six AAA cells about {{ zb.current }}, and a block about {{ zk.current }}.
None of the three is a short-circuit rating: they are worked from average figures, and only compare the three forms.
Energizer's bulletin on internal resistance says that an impedance measured at 1 kHz is typically less than the whole
resistance of the same battery, so we expect the real currents to be smaller. By Panasonic's figures the six cells can put
more into a short than the block can, so the two rules weigh more with them; the rules are the same for both. A 9 V block
itself holds {{ z.block_cells }}, as the same handbook says (page {{ z.block_cells_page }}).

### The USB power bank

The small computer board runs from a USB power bank while you measure, not from a computer. The instrument's USB
port is not isolated from its inputs, and neither is a computer's: read
{{ ref("safety/usb-not-isolated", "The USB port is not isolated") }} before a computer is connected to anything on
the breadboard. {{ ref("practice/building", "The small computer board") }} says how the board sits beside or in the
breadboard.

The power bank runs the small computer board through the board's USB socket; it does not feed the breadboard's rails.
Between that socket and the board's 5 V rail, each of Arduino's own two boards carries a resettable fuse. On the Uno
R3 its schematic shows a fuse, {{ u.fuse }}, on the USB supply, and then a transistor switch, {{ u.switch }}, to the
5 V rail. On the Nano its schematic shows a fuse, {{ n.fuse }}, and then a diode, {{ n.diode }}. Neither schematic
gives a limit for what the board's 5V pin may give or take. A compatible board is another design: its own
schematic says what it carries.

### The instrument's generator

The generator is a source too: it makes the signal that many circuits are fed with. How its leads are connected, and
why its signal lead goes on last, is in {{ ref("practice/building", "Connect the generator") }}. While the
oscilloscope is in use and the generator's output is off, the instrument puts a 1 kHz square on the generator's
signal terminal, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is switched off.
So switching the output off does not take that source away: unclip the signal lead.

### The order

The supply goes on after the wiring is finished, and the generator's signal lead goes on last of all, as steps 5 to 8
of {{ ref("practice/building", "Build it") }} say. A supply comes off before a part or a wire is changed, as
{{ ref("bench/safe", "Stay safe while you build") }} says.

### Measure it

1. Build nothing yet. Leave the clip off the block, or leave one cell out of each holder and join the holders into one
   chain as above. Put the two end wires into the two rails, and check that they touch nothing else. Then press the clip
   onto the block, or put the cells back.
2. If the oscilloscope is showing, press {{ key("MODE") }} for the meter. With both meter leads in the air and the red
   lead in **VΩHz**, select DC volts and check it as in {{ ref("dmm-first/battery#check", "Measure a battery") }}.
3. Touch the black lead to the bare end of the wire in the ground rail first, then the red lead to the bare end of the
   wire in the +9 V rail. Read the voltage, then lift both leads.

A reading close to nine volts, with no minus sign, shows that the battery is there and that its wires are in the rails you
meant. Six nickel-metal hydride cells read lower, nearer {{ nimh.total }}. The reading does not show how much is left in the
battery: a worn one can read close to nine volts while only the meter is on it, and drop when a circuit draws current.
{{ ref("power/rails", "A supply rail") }} reads it with a load.

A minus sign means the red and black wires are the other way round: open the battery and put them right. A reading far
below nine volts means a flat battery, a cell that is loose or the wrong way round in its holder, or a clip that is not
pressed onto the block. If a circuit is already on the rails, disconnect the battery at once: a short pulls the voltage
down too.

**Read more.** {{ book() }}.
