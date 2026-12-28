{#! sources: physics: a lithium-ion cell is charged in two stages, at a steady current until its end voltage is reached and then at that voltage until the current falls (the general method of charging such a cell; no published figure copied); through ex(), each with its page: ds-energizer-lithium (Energizer, Cylindrical Primary Lithium, Handbook and Application Manual, Form No. 12004-A), ds-panasonic-primary (Panasonic Energy, Safety Precautions and Usage Guidance, Primary Lithium Batteries, 31 July 2026), ds-panasonic-catalog (Panasonic Energy, product catalog, the file of April 2026), ds-ultralife-er14505 (Ultralife, UHE-ER14505-X, Technical Datasheet, UBM-0142 Rev: C); this manual: bench/supply, dmm-first/continuity, parts/cell (the example cell's charge: constant current, then constant voltage, to its maker's figure), safety/battery (charging the instrument's own battery; where a used one goes), opening/cell (where a used one goes), opening/cell-choice (the charge voltage a replacement must match); board: inside.cell and onboard("charger") (our print and the wiki's table, as the wiki gives them: wiki Mod-Battery-Charger, "confirm the fitted part"); circuits/parts.yml (no charger, no lithium cell in the kit: the power bank is not a kit part) !#}
{% set load = ex("load-220") %}
{% set el = ex("ds-energizer-lithium") %}{% set pp = ex("ds-panasonic-primary") %}{% set pc = ex("ds-panasonic-catalog") %}{% set ul = ex("ds-ultralife-er14505") %}
Some lithium cells are made to be charged again and again, and others are made to be used once. The instrument's cell
and the cells in a power bank are of the first kind, and their type is called **lithium-ion**. A lithium cell of the second kind is never charged,
in no charger and with no current, however small. So before anything is said about charging, this section says how the two
are told apart.

### Which lithium cells are charged, and which never

The word "lithium" on a cell does not say that it can be charged. Read everything printed on it:

| Printed on the cell | Charged? | Where that is written |
| --- | --- | --- |
| "Li-ion", "lithium-ion" or "rechargeable", with 3.6 V or 3.7 V | yes, but only in a charger made for its chemistry and its charge voltage | {{ ref("parts/cell", "Cells and batteries") }} |
| "Lithium" with {{ el.nominal }}, in size AA or AAA, without "rechargeable" | never | {{ el.charge }}: Energizer's handbook, page {{ el.charge_page }} |
| a name that begins with CR or BR, with {{ pc.cr_coin }}, such as CR2032 or CR123A | never | {{ pc.cr_br }}: Panasonic's catalog, from page {{ pc.cr_br_page }} on |
| a name that begins with ER, with {{ pc.er }}, such as ER14505 | never | {{ ul.kind }}: Ultralife's sheet for its ER14505-X, page {{ ul.kind_page }} |

The size does not tell the two kinds apart, and the voltage alone does not either. Panasonic makes a lithium cell of
{{ pc.cr_aa }} that is not rechargeable (page {{ pc.cr_aa_page }} of its catalog) and a lithium-ion cell of {{ pc.ur_aa }}
(page {{ pc.ur_aa_page }}), and both are about as big as an AA cell. Its flat coin cells of {{ pc.cr_coin }} are of both kinds: the
CR2032 (page {{ pc.cr_coin_page }}) is not rechargeable, the ML2020 (page {{ pc.ml_coin_page }}) is. The ER kind is the easiest to
mistake: an ER14505 has the size of an AA cell too, and its {{ pc.er }} (page {{ pc.er_page }}) is also the voltage of a lithium-ion cell.

So the rule goes the other way round: a cell is charged only when its print or its maker's data sheet says that it is
rechargeable, and only in a charger made for that kind of cell. When neither says so, or when the print cannot be read,
treat it as a cell that is used once: it is not charged.

The cell that came in the instrument is charged in the instrument, through its USB socket, because the instrument's manufacturer says so
({{ ref("safety/battery", "Charge it") }}).{% if board.inside is defined %} Its print alone does not settle it. Ours says {{ board.inside.cell.marking }}, and
neither "Li-ion" nor "rechargeable". The letters CR stand inside that name and do not begin it, so the third row of the
table does not speak of it.{% endif +%}

::: {.callout .safety}
Charging a lithium cell that is not rechargeable can cause {{ pp.charge }}: that is Panasonic's warning ({{ pp.document }}, page
{{ pp.charge_page }}). Take such a cell out when it is empty, and put a new one in. The old one goes to a battery collection point, with tape over both ends:
{% if board.inside is defined %}{{ ref("opening/cell", "Replace the cell") }}{% else %}{{ ref("safety/battery", "Replacing the battery") }}{% endif %} says why. Do not put one into a holder that a charger is wired
to, such as the one in the instrument.
:::

### How a lithium-ion cell is charged

A lithium-ion cell is charged in two stages. First the charger holds the current at a steady value while the cell's voltage
rises. When the voltage reaches the cell's end voltage, the charger holds that voltage, and the current falls. The
charge is done when the current has fallen to a small value. The end voltage is the cell's own, set by its maker.
{{ ref("parts/cell", "Cells and batteries") }} gives the charge of an example cell, from its maker's sheet.

{{ figure("cc-cv", "Current and voltage against time through the charge of a lithium-ion cell, in the two stages. The shape only: it is not a measurement, and no figure of any cell is read from it.") }}

### Why no cell is charged on the bench

This section charges no cell: the kit has none, and a charger is made for one chemistry and one charge voltage{% if board.inside is defined %}, as
{{ ref("opening/cell-choice", "Choose a cell, and check the charger") }} says{% endif %}.

::: {.callout .safety}
A lithium-ion cell that is overcharged, or charged when it is damaged, can vent and burn. The kit has no lithium cell, and
this section charges none. Leave a power bank closed: its cell is charged inside its case, by the bank's own charger.
:::

### What a power bank supplies

A USB power bank is a supply in one case: a lithium-ion cell, or several, its charger and a converter that gives a steady voltage at the
USB socket. The board runs from that voltage. We measure what the converter gives under the board, with the bank connected
last, and then with a load.

You need the board, the bank and its cable, two jumper wires, two clip leads from the kit, a resistor of {{ load.ohms }}
from the kit, and the meter. Two rows of the breadboard are used: the 5V row, joined to the board's 5V, and the GND row, joined
to its GND. The jumper wires come from the sockets of an Uno, or from the pins of a Nano, so the same steps work for both boards.

1. Lift both leads. Plug the black lead into COM and the red lead into VΩHz. Select DC volts, and check the three things, as
   in {{ ref("dmm-first/battery#check", "Measure a battery") }}.
2. With the bank's cable out of the board, run the jumper wires from the board's 5V to the 5V row and from its GND to the GND
   row. Hold the meter's tips on those two rows with clip leads, as
   {{ ref("bench/breadboard#clip-leads", "Hold the meter's tips with clip leads") }} explains: clip the black lead on the GND
   row first, then the red lead on the 5V row. Check that the 5V row reads close to 0 V.
3. Connect the bank to the board with its cable, last. Read the voltage of the 5V row. This is the converter's output
   with no load but the board's own.
4. Unplug the bank, and check that the 5V row reads close to 0 V. Put the resistor from the 5V row to the GND row. Connect the
   bank last, and read the voltage again. The resistor is the load.
5. Work out the current through the resistor: the second reading divided by its value, {{ load.ohms }}, which is about
   {{ load.current }} if the bank gives the voltage of the first reading. That is the added current only. The bank supplies it together with the board's own draw, which we hold no figure for, so the total the bank supplies is not known from these readings, and the kit has no way to measure it at the bank, since that current runs inside the USB cable and the kit has no breakout to open it. Read the figure printed on the bank for its output: that figure is the limit for the added current and the board's draw together. If the bank cannot hold its output, or switches itself off, the
   board stops and its power light goes out, as {{ ref("practice/sketches", "Load a sketch") }} warns. Unplug the bank then, and
   look for a leg or a wire that joins the 5V row to the GND row, as
   {{ ref("power/rails", "Measure it: the USB bank's 5 V") }} says, before you blame the bank. Write down the
   drop from the first reading to the second. How big a drop a bank may show is for you to judge; we do not name one. If you
   cannot read the figure printed on your bank, you cannot complete this check, and we cannot say what the current should be.
6. Unplug the bank, check that the 5V row reads close to 0 V, and take the resistor out.

### In the instrument

{% if board.inside is defined %}{% set cell = board.inside.cell %}Our cell is printed {{ cell.marking }}, with the maker's mark {{ cell.maker_marking }} on
its sleeve. We have not found a data sheet for it, and we have not measured its full-charge voltage, so this section
gives no end voltage for it. We read {{ cell.rest_v_seen }} across it once, with a second meter, out of the
instrument; we do not know how full it was, so that reading says nothing about the charger.

The part printed {{ onboard("charger").marking }} is {{ onboard("charger").where }}. The wiki's
Mod-Battery-Charger page, which calls itself work in progress, lists two charger parts: {{ onboard("charger").wiki_part }},
at {{ onboard("charger").wiki_charge_voltage }}, and {{ onboard("charger").wiki_other_part }}, at
{{ onboard("charger").wiki_other_charge_voltage }}. It says "confirm the fitted part", and it does not say which board
carries which. We have not confirmed which part our board carries, and we do not say it is a charger.
{% else %}We have not examined the inside of the ZT-703S.
{% endif +%}

**Read more.** {{ book() }}.
