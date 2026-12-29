{#! sources: datasheet:Energizer, Product Datasheet Energizer E91, Form No. E91NA0323, March 2023, p1 (nominal voltage 1.5 volts, designation IEC-LR6, nominal IR 150 to 300 milliohms fresh, the capacity chart is for a continuous discharge to 0.8 volts at 21 °C); datasheet:Panasonic, Product Safety Data Sheet, Nickel-metal Hydride Battery, Ref. No. PNH-PSDS-17E1, effective 1 January 2020, p1 (stacked cells may short), p2 (do not mix types, insert correctly), p3 (nominal voltage 1.2 V for the BK-3MCC and its family); datasheet:Panasonic, Specifications for NCR18650BF, file NCR18650BF_Spec_(4.10V)_171106, November 2017, p1 (nominal voltage 3.6 V, rated capacity 3200 mAh, CC-CV charge to 4.20 V, charge 10 to 45 °C, dimensions); datasheet:Panasonic Energy, CR2032 CR Coin-type Lithium Battery, as of February 2026, p1 (nominal voltage 3 V, nominal capacity 225 mAh, 20.0 mm by 3.2 mm); physics: voltage of cells in series adds, and the current of a cell into a path is its voltage over the resistance of the path plus its own; this manual: bench/supply (how the battery is connected), opening/cell-choice, opening/cell-damaged, opening/cell, safety/battery, electricity/short-open, dmm-first/battery, dmm-tools/statistics, dmm-functions/current (the charge counter); board:inside.cell (marking, size, nominal_marking, rest_v_seen with its state; photographs inside-cell-holder, inside-cell-holder-empty); course/datasheets.yml (energizer_lithium p3 and p16, panasonic_catalog p42, ultralife_er14505 p1); power/charging; course/examples.yml (ohm-loop-10k, aa-short-150m, aa-short-300m, block-9v); figure cell-pair !#}
{% set load = ex("ohm-loop-10k") %}
{% set r150 = ex("aa-short-150m") %}
{% set r300 = ex("aa-short-300m") %}
{% set blk = ex("block-9v") %}
{% set el = ex("ds-energizer-lithium") %}{% set pc = ex("ds-panasonic-catalog") %}{% set ul = ex("ds-ultralife-er14505") %}
### What it does

A **cell** is one chemical unit that turns stored chemical energy into a voltage between its two ends. A **battery** is several cells joined to give more voltage or more current. The cell's chemistry sets its voltage; its size sets how long it lasts.

Cells joined end to end, plus to minus, add their voltages. A 9 V block is usually {{ blk.count }} small cells of {{ blk.each }} in series: {{ blk.total }}.

### What it looks like

{{ figure("cell-pair", "An AA cell, a 9 V battery, a cylindrical lithium cell and a coin cell, drawn beside the symbols of a cell and of a battery.") }}

An **AA cell** is a cylinder with a flat minus end and a small plus button. A **coin cell** is a flat disc, plus on the face. A **cylindrical lithium cell** looks like a long AA: the instrument's is an 18650, 18 mm across and 65 mm long by its name. The 9 V block has two snap terminals, and a clip with a red and a black wire fits it.

### Its symbol

A cell is drawn as a long line and a short line, close together: the long line is the plus end. A battery is several of them in a row, and a drawing may draw one battery symbol for a block. Drawings are read in {{ ref("electricity/drawings", "How a circuit drawing is read") }}.

### How it is specified, and what may replace it

A cell is specified by its chemistry and nominal voltage, its size, and its capacity.

| Kind | Rechargeable | Nominal voltage | Source |
| --- | --- | --- | --- |
| Alkaline (IEC LR6, the AA) | no | 1.5 V | Energizer E91, p1 |
| Nickel-metal hydride | yes | 1.2 V | Panasonic PNH-PSDS-17E1, p3 |
| Lithium-ion (an 18650) | yes | 3.6 V | Panasonic NCR18650BF, p1 |
| Lithium coin (CR2032) | no | 3 V | Panasonic CR2032, p1 |
| Lithium, size AA or AAA | no | {{ el.nominal }} | Energizer, lithium handbook, p{{ el.nominal_page }} and p{{ el.charge_page }} |
| Lithium with a name that begins with ER (ER14505, size AA) | no | {{ pc.er }} | Panasonic catalog, p{{ pc.er_page }}; Ultralife ER14505-X, p{{ ul.kind_page }} |

The word "lithium" alone does not say that a cell can be charged, and a cell that cannot is never put in a charger:
{{ ref("power/charging", "Which lithium cells are charged, and which never") }} tells the kinds apart.

A lithium iron phosphate cell has a lower voltage than a lithium-ion cell{% if board.inside is defined %} ({{ ref("opening/cell-choice", "Choose a cell, and check the charger") }}){% endif %}. The **nominal voltage** is the voltage the maker names the cell by; the real voltage moves with charge and load.

The **capacity**, in milliamp-hours (mAh), says how much charge the cell delivers: 1000 mAh is 1000 mA for an hour, or 100 mA for ten, down to a stated end voltage. It depends on the load, so a sheet says under what: the NCR18650BF is rated 3200 mAh at 20 °C, the CR2032 225 mAh. The meter's charge counter counts in the same unit ({{ ref("dmm-functions/current", "Current") }}).

A replacement needs the same chemistry and nominal voltage, the same size and the same way round. Its capacity may be larger: it only lasts longer. A rechargeable one needs a charger made for its chemistry and charge voltage: the NCR18650BF is charged at constant current and then constant voltage to 4.20 V, between 10 and 45 °C (p1). Do not mix types, and fit it the right way round (Panasonic PNH-PSDS-17E1, p2).

### How it fails, and how the instrument shows it

- **Flat.** Its voltage sags under load, and its inner resistance rises. On DC volts a flat cell reads low, and lower again under a load.
- **Leaking or swollen.** Switch the device off, and leave the cell where it is until you have read how it comes out and what to have ready. A swollen cell can sit tight in its holder, and pulling hard at it or prying it with metal can tear it open. The steps are in {% if board.inside is defined %}{{ ref("opening/cell-damaged", "A damaged cell") }}{% else %}{{ ref("safety/battery", "Battery and charging") }}{% endif %}.
- **Shorted.** Loose cells jumbled together can short each other, which heats them (Panasonic PNH-PSDS-17E1, p1).

### Inner resistance

A cell has resistance of its own, which the current into a short passes through ({{ ref("electricity/short-open", "A short circuit and an open circuit") }}). Energizer gives a fresh AA 150 to 300 milliohms (E91, p1). In a dead short that resistance is most of what is in the loop, so the current is about the cell's own voltage divided by its own resistance. With the nominal {{ r150.volts }} and the sheet's two figures that is {{ r300.current }} to {{ r150.current }}, and the heat, {{ r300.power }} to {{ r150.power }}, is made mostly inside the cell. We worked these out and have not measured them. They show how large such a current is, and they are not its limits: the real one moves with the cell's charge, its temperature and its age, a fresh cell starts above its nominal voltage, and the wire of the short adds a resistance of its own. A lithium-ion cell holds much more energy than an AA, and its sheet limits how it may be charged (p1).

### Where it sits in the instrument

{% if board.inside is defined %}One 18650 lithium-ion cell sits in a holder on the battery side of the board, printed {{ board.inside.cell.marking }}, with its nominal voltage given as {{ board.inside.cell.nominal_marking }}.
{{ photo("inside-cell-holder", "The cell in its holder on one ZT-706S, board " ~ board.inside.board.revision ~ ", with the print on its sleeve.") }}
We read {{ board.inside.cell.rest_v_seen }} across it once, with a second meter: {{ board.inside.cell.rest_v_seen_state }}. {{ ref("opening/cell", "Replace the cell") }}, {{ ref("opening/cell-choice", "Choose a cell, and check the charger") }} and {{ ref("opening/cell-damaged", "A damaged cell") }} say how it is changed, chosen and got rid of. {% endif %}{{ ref("safety/battery", "Battery and charging") }} says how it is charged.

### Measure it

You need the test leads, the kit's 9 V battery, a 10 kΩ resistor and a breadboard.

1. With the clip off the block, or with one cell left out of each holder, push the battery's red wire into one row, the plus row, and its black wire into another, the ground row. Then connect the battery: press the clip on, or put the cells back ({{ ref("bench/supply", "Power for a circuit") }}).
2. With both leads lifted, select DC volts, as in {{ ref("dmm-first/battery", "Measure a battery") }}, and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Touch the black lead to the ground row first, then the red lead to the plus row. Write the reading down, and lift both leads.
3. Disconnect the battery, and touch the same two rows again, the black lead first: close to 0 V. Lift both leads. Push the resistor in, one leg in the plus row and the other in the ground row. Then connect the battery again. The load is {{ load.current }} at the battery's voltage.
4. Touch the black lead to the ground row, then the red lead to the plus row, and read again. Lift both leads and disconnect the battery.

**Check.** A fresh alkaline battery reads a little over its nominal voltage when unloaded. Under the load it reads a little lower, never higher; with this load it may hardly move, which is a result too ({{ ref("dmm-tools/statistics", "Statistics and the trend chart") }}).

**Read more.** {{ book() }}.
