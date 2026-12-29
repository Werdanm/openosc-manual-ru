{#! sources: board:inside (parts, processor: lead1_marks, lead1_where, lead1_count, lead1_not, lead1_agrees, lead1_measured); photograph 4086 (first set, read by the project lead); web:STMicroelectronics, STM32H7B0xB data sheet DS13196 Rev 7, Table 7 (pin/ball definition, LQFP100 column) and Table 127 (LQFP100 mechanical data: the leads 0.50 mm apart); board:inside (pins: the VSS and VDD leads; measured.spring_to_generator_ground; connectors: gen-signal, gen-ground) !#}
{% set cpu = board.inside.parts | selectattr("id", "equalto", "processor") | first %}
{% set pins = board.inside.pins %}
The processor is the chip that runs the firmware. On our board it is the large square part on the display side, beside the
display's connector. Its package, the plastic body with its leads, is the 100-lead one that the firmware's build names (STM32H7B0VBT6); on our photograph below we counted 25 leads on each of the three sides that it shows whole, and the display's flat cable covers part of the fourth. A lead is one of the metal legs that come out of the body, and it is the
only place where a wire can touch the chip inside. The leads are numbered from 1 to 100 round the package. Lead 1 is the
one the numbering starts from, and it is called pin 1 in most data sheets. A data sheet is the maker's own document for a
part: for the processor it is ST's data sheet DS13196, and its Table 7 gives the number of each lead for each package.

We found lead 1 by its marks, and we have not checked any lead with a meter. This section says what we saw and how the count
goes from there.

### The three marks

Lead 1 is at one corner of the package. Three things mark that corner. We saw the first two on photograph 4086, of the
side of the board where the processor sits, and again on the instrument. We saw the third on the instrument; it is not
clear on the photograph.

{% for mark in cpu.lead1_marks +%}
{{ loop.index }}. {{ mark[0] | upper }}{{ mark[1:] }}.
{% endfor %}

{{ photo("part-processor", "A photograph of the processor of one ZT-706S, board marked " ~ board.inside.board.revision ~ ". Mark 1 is beside the white dot printed on the board, mark 2 beside the small round dent in the package's face, both at the same corner; mark 3 is beside the can printed 25.000 MHZ, upside down in the picture; mark 4 is beside the larger, shallower round mark at the opposite corner, which is not the mark of lead 1.") }}

The count starts from the corner that has the dot and the dent. {{ cpu.lead1_not[0] | upper }}{{ cpu.lead1_not[1:] }}
is not a mark of lead 1: do not count from it.

### The count

Lead 1 is {{ cpu.lead1_where }}. A crystal is a small
quartz part that sets the pace of a clock; the can is its metal housing, and the print on it is its frequency,
25 megahertz, which is the one that the firmware counts on for the processor. Count from lead 1 {{ cpu.lead1_count }}; anticlockwise is the direction in which a clock's hands do not
turn. Leads 1 to 25 are the first side of the package, so the next side starts with lead 26, and the corners of the package are leads 25/26, 50/51, 75/76 and 100 (the last lead before lead 1).

{{ package("Drawing of the processor's package, seen from above and turned as in photograph 4086. Lead 1 is filled. The three marks at its corner are labelled, the larger mark at the opposite corner is marked as not lead 1, the corner numbers 1, 25, 26, 50, 51, 75, 76 and 100 are shown, and the arrow shows the count. The lead numbers are those of ST's data sheet DS13196 for the 100-lead package; the drawing is ours and is made from the marks. No lead was tied to anything by a meter, so lead 1 is found by its marks and is not checked with a meter.") }}

### Why we think the count is right

The can lies beside the middle of that first row. The data sheet gives leads 12 and 13 to the processor's oscillator for a crystal
outside the chip, and those leads are in the middle of the first row. That agrees with the count but does not prove it: it is a
place that fits, not a track that we followed.

### What is not checked

{% if not cpu.lead1_measured %}No lead was confirmed with a meter.{% endif %} The lead numbers here, and in the table
that follows, are the data sheet's for the 100-lead package. The top of the chip is blank, so the count rests on the three marks above.

### How the count can be checked

We have not made this check. The processor is on the display side, so the board has to come out of the case: read {{ ref("opening/before#when", "When the board is worth opening") }}
first. You need a second meter with a clip on its black lead and a fine tip on its red one. By the data sheet's drawing of the package the leads are about half a
millimetre apart. Work under a good light, and do not press a lead sideways: it bends. {% set vss = pins | selectattr("name", "equalto", "VSS") | first %}{% set vdd = pins | selectattr("name", "equalto", "VDD") | first %}{% set first = vss.lead[0] %}{% set nb = first - 1 +%}

1. Take the board out, as {{ ref("opening/board", "Take the board out") }} says. Its first steps switch the instrument off, take out the USB cable
   and every lead, and take the cell out. Lay the board with its display side up, and move the display off the processor as far as the flat cable
   goes by itself, without pulling or folding it.
2. Set the second meter to DC volts, its black lead in the COM jack and its red lead in the jack for volts. Clip the black lead to the board's ground{% if board.inside.measured.spring_to_generator_ground is sameas true %}: the
   generator's ground terminal, the ring with a round hole at the edge of the board, not the flat tab beside it. On ours the ring beeped to the cell's minus{% endif %}
   ({{ ref("opening/live-ground", "Where the black lead goes") }}).
3. Touch the red tip to each lead that you are going to test: the data sheet's five ground leads, {{ vss.lead | join(", ") }}, and lead {{ nb }}, next to the first of them. Touch
   lead {{ vdd.lead[0] }} too, a supply lead: the board's capacitors can hold a voltage there after the cell is out, which spoils a continuity reading. Each
   must read close to 0 V; if one reads more, wait until it has fallen. {{ ref("dmm-first/resistor#no-voltage", "Check that no voltage is left") }}
   says how to know that the 0 V is real.
4. Set the meter to continuity, which beeps when its two probes are joined, and touch the red tip to the black clip. It must beep.
5. Touch the red tip to each of the five ground leads in turn. If the count is right, each of them beeps. Keep the tip off the metal shield beside
   the last row. In our picture the flat cable covers lead {{ vss.lead[2] }}: leave out a lead that you cannot reach. Leads {{ first }} and {{ vss.lead[1] }} count most: from a wrong corner neither
   falls on a ground lead, but two of the other three still do.
6. Touch lead {{ nb }}. It should not beep: {% for p in pins if p.lead == nb %}{{ p.name }}{% endfor %} is not a ground lead, and the firmware does not
   use it. If it beeps, the tip may be touching lead {{ first }} as well: try again. If it still beeps, the board may join it to
   ground for a reason of its own.
7. If lead {{ first }} is silent, touch leads {{ nb }} and {{ first + 1 }}. The one that beeps is the real lead {{ first }}, and your count is one lead off. If neither beeps, go back to the three marks.

Each lead has a name as well as a number: {{ ref("inside/leads", "The processor's leads") }} gives it, with what the lead does on
the board.
