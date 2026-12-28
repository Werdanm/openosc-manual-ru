{#! sources: datasheet:Texas Instruments, LM358 and family, SLOS068AB, revised October 2024 (p1 the parts it covers and the note on testing; p3 pins; p4 absolute maximum ratings and their note; p5 recommended operating conditions; p10 electrical characteristics of the LM358; p22 typical curves; p25 description; p27 application; p32 mechanical information), through ex("ds-lm358"); datasheet:Texas Instruments, NE555 and family, SLFS022K, revised March 2026 (p1 the description and the note on testing; p3 pins; p4 absolute maximum ratings, their note, and recommended conditions; p5 electrical characteristics; p8 typical curves; p10 block diagram; p14 applications; p20 mechanical information), through ex("ds-ne555"); circuits/parts.yml (u-opamp, u-timer: the comment that other makers' parts differ); this manual: practice/opamp (the circuit, its bias level at pins 3 and 1, steps 1 to 9), chips/pins, chips/packages, chips/inside, dmm-functions/dc-voltage, dmm-first/battery (the three checks), bench/safe; board:inside (the processor's lead1_agrees, in chips/pins); figure datasheet-anatomy; the layout read here is our drawing of the order of these two sheets, none of their pages copied !#}
{% set l = ex("ds-lm358") %}
{% set n = ex("ds-ne555") %}
{% set c = circuits["opamp"].facts %}
A **data sheet** is the maker's own statement of what a part is, what it will take and what it will do. It is where a figure comes from: a figure remembered from a book or read on a shop's page is second-hand. This section reads two sheets, the LM358's ({{ l.document }}) and the NE555's ({{ n.document }}). Both parts are in the kit. The page numbers are the sheets' own.

### Read it in this order

{{ figure("datasheet-anatomy", "A page drawn as seven labelled boxes, top to bottom, in the order this section reads them: title and part numbers; pin table and package; absolute maximum ratings; recommended operating conditions; electrical characteristics; typical curves; package drawing. Our layout, with no maker's content.") }}

1. **The first page** (the LM358's page {{ l.sec_first_page }}). What the part is for, and which part numbers the sheet covers. One sheet covers a family: the LM358's covers the LM158, LM258, LM358 and LM2904 and their variants. Find the table for the name on your part: the LM358's figures are on page {{ l.ib_page }}, and the LM358B has a table of its own earlier.
2. **Pins and package** (the LM358's page {{ l.pins_page }}, the NE555's {{ n.pins_page }}). Which lead is which, seen from above. {{ ref("chips/pins", "How the leads of a chip are counted") }} says how to count.
3. **Absolute maximum ratings** (the LM358's page {{ l.vs_max_page }}, the NE555's {{ n.vcc_max_page }}). Limits never to pass. Beyond one of them the part may be damaged for good. They are not a range to work in, and not a promise that the part works, or lasts, up to them. The LM358's supply: {{ l.vs_max }} ({{ l.vs_max_condition }}). The NE555's: {{ n.vcc_max }}.
4. **Recommended operating conditions** (the LM358's page {{ l.vs_rec_page }}, the NE555's {{ n.vcc_rec_page }}). Where the part is specified to work: the LM358's supply, {{ l.vs_rec }}; the NE555's, {{ n.vcc_rec }}. A supply above the recommended range and under the absolute maximum is no place to work: the note under the maximum ratings of both sheets says that the part is not promised to work there, and that its reliability can suffer.
5. **Electrical characteristics** (the LM358's page {{ l.ib_page }}, the NE555's {{ n.thres_5v_page }}). Rows of figures, each with its conditions. The next part reads them.
6. **Typical curves** (the LM358's page {{ l.sec_curves_page }}, the NE555's {{ n.sec_curves_page }}). The shape of a behaviour under stated conditions. A curve is not a limit.
7. **Description and applications** (the LM358's pages {{ l.sec_desc_page }} and {{ l.sec_app_page }}, the NE555's {{ n.block_page }} and {{ n.sec_app_page }}). A block drawing of the inside ({{ ref("chips/inside", "What is inside a chip") }}) and how the maker uses the part.
8. **The package drawing** (the LM358's page {{ l.sec_package_page }}, the NE555's {{ n.sec_package_page }}). Dimensions and lead pitch ({{ ref("chips/packages", "Packages") }}).

### Typical, minimum, maximum, and the conditions

A row of the electrical table has up to three figures. The **typical** is what a part usually does in the sheet's test. The **minimum** and the **maximum** are the limits the maker states. The LM358's input bias current is {{ l.ib }} ({{ l.ib_condition }}). Design for the stated limit, not for the typical: a circuit that needs the typical fails on a part at the limit.

Some rows give only a typical value. The LM358's gain-bandwidth product is {{ l.gbw }} ({{ l.gbw_condition }}), with no limit given, so it is a guide. Both sheets' first pages say that, outside military-standard parts, the maker does not necessarily test every parameter.

Every figure has its conditions, and a figure without them says nothing. The NE555's threshold level is {{ n.thres_5v }} for {{ n.thres_5v_condition }}, and {{ n.thres_15v }} for {{ n.thres_15v_condition }}: one pin, two supplies, two figures, each {{ n.thres_share }}, as the sheet's description says (page {{ n.thres_share_page }}).

Our kit's parts name no maker we know. These are Texas Instruments' figures, and another maker's part of the same number can differ.

### Measure it

One figure of the LM358's sheet, on the bench. The op-amp circuit of {{ ref("practice/opamp", "An op-amp amplifier") }} holds its plus input at half the supply, its bias level. The sheet says where an input may sit: {{ l.vcm_rec }} ({{ l.vcm_rec_condition }}, page {{ l.vcm_rec_page }}). The measurement checks the circuit's level against it.

1. Build that circuit, with the battery connected last, and stop there. The generator's signal lead stays off: this section reads steady levels only.
2. If the oscilloscope is showing, press {{ key("MODE") }} for the multimeter. With both leads lifted, plug the black lead into COM and the red lead into VΩHz, select DC volts, and check {{ says("DC") }}, {{ says("V") }} and {{ says("COM+V") }}. Touch the black lead to the ground row first, then the red lead to the row of pin 8. Write the reading down. Move the red lead to the row of pin 3, and write it down. Move it to the row of pin 1, and write it down. Lift both leads, and disconnect the battery.

**Check.** Pin 8 reads the battery's voltage, inside the supply range of item 4 above. Pin 3 reads about half of it, {{ c.bias }}, and is inside the sheet's range, {{ l.vcm_rec }} ({{ l.vcm_rec_condition }}). Pin 1 reads about the same as pin 3: for steady levels the amplifier's gain is one. If pin 8 reads close to 0 V, the supply does not reach it: the battery is not connected or is flat, or one of its wires is not on its row. Lift both leads and disconnect the battery before you look. Whether the chip's own bias current moves pin 3, we have not measured. C2 can stay charged: before you take anything apart, follow {{ ref("practice/opamp", "Before you change anything") }}.

### In the instrument

{% if board.inside is defined %}We used the processor's data sheet once, to check our count of its leads against the crystal's place ({{ ref("chips/pins", "How the leads of a chip are counted") }}). {% endif %}We do not know which sheets belong to the small parts that carry only a short code, because a code is not always a part number.

**Read more.** {{ book() }}.
