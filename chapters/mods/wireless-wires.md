{#! sources: wiki:Mod-ESP32-C3-Wireless-Module (the two wiring tables, as the page stood on 28 December 2026; "What you need"); wiki:Hardware-Mods; src:src/esp32/README.md (the wiring table); issue:674 (the author's words on 3V3; the large iron); issue:326 (4.2 V with a charger in, a ZT-703S; almost 4.7 V while charging); web:Nologo, ESP32-S3 SuperMini and ESP32-C3 SuperMini, www.nologo.tech (3.3 V to 6 V at B+ and at the pad 5V; read 2026-12-28 and 2026-12-29); src:include/openosc/board/capabilities.hpp (diodeTones); board:inside (the print on the pads) !#}
{#! open: The four connections: the two tables are the project's. Nothing here was done on an instrument of ours. The supply pad is called VIN in the wiki's S3 table and VDD in its C3 table and in the README. !#}
{% if board.inside is defined %}
This section gives the wires as the project gives them. We have soldered none of them to the board we took apart. The holes they go to are in {{ ref("mods/wireless-holes", "The four holes for the module") }}.
{% else %}
This section gives the wires as the project gives them. We have not opened a ZT-703S, so we say nothing of where they go on its board.
{% endif +%}

### The four connections

Four wires join the module to the instrument. These are the project's two tables, which it gives for both instruments.{% if board.inside is defined %} The rows stand in the order in which our board prints the names, from the top: TMS, TCK, VIN, GND.{% endif +%}

| What the wire carries | ESP32-S3 | ESP32-C3 | Pad the wiki names | Lead of the processor |
|:-----------|:--------|:----------|:---------|:------|
| The module sends | GPIO12 | GPIO3 | TMS (SWDIO) | PA13 |
| The instrument sends, and wakes the module | GPIO13 | GPIO4 | TCK (SWCLK) | PA14 |
| Power for the module | B+, never 3V3, and only for a voltage inside the range of your module's B+ | 3V3 only for 3.0 V to 3.6 V, so never straight from a cell; 5V only inside the range given for your module | VIN (S3 table), VDD (C3 table) | none |
| Ground | GND | GND | GND | none |

{{ wireless("wires", "The four wires as the project's two tables join them, drawn from the project's README and its wiki page. It shows the joins and what each supply pad may be given, and says nothing of where the pads lie. We have wired none of them.") }}

::: {.callout .jargon}
A **pad** is a patch of bare metal on a circuit board where a wire or a part is soldered. A **lead** of the processor is one of the metal legs of its package; the firmware names each by a letter and a number, such as PA13.{% if board.inside is defined %} {{ ref("inside/leads", "The processor's leads") }} lists them all.{% endif +%}
:::

TMS and TCK are the names the wiki gives to the processor's two programming wires, and SWDIO and SWCLK are the processor maker's names for the same two. The supply is the connection on which the sources differ: the S3 table brings it to a pad called VIN, the C3 table to one called VDD, and the C3's own supply must stay between 3.0 V and 3.6 V. {% if board.inside is defined %}{{ ref("mods/wireless-supply", "What the supply hole carries") }} sets out what the sources give for its voltage and how you measure it on yours.{% else %}The wiki's first rule is to measure that voltage against ground, with the module disconnected and the instrument on, before you connect anything. The sources disagree. On the battery they give figures from 3.0 V to 3.874 V. With a USB charger in it can be more: 4.2 V on one ZT-703S, and "almost 4.7V while charging" from an owner who names no model (issue 326). So a reading on the battery is not the highest that the module gets: the pad that you wire must take from {{ constant("battery.low_mv") / 1000 }} V to at least 4.7 V.{% endif %} {% if board.inside is defined %}The wiki wires a fifth lead, GPIO1, to the ZT-703S's own buzzer for its diode tones, which exist on that model alone. We do not give it.{% else %}The wiki wires a fifth lead, GPIO1, through an optocoupler and two resistors to the ZT-703S's own buzzer driver, for the diode tones that exist on that model alone. It is a second modification, of a circuit we have not opened, and we do not give it.{% endif +%}

### One power input only

The wiki's rule for both chips is to connect only one power input: wire one supply pad of the module and no other. For the S3 it says to use B+ as the module's only power input. The README's table gives 3V3 for both chips, for a supply of "about 3.0 V". Do not follow it with an S3. Owners of both models read more than that on the supply pad, and the project's author wrote to one with a ZT-706S: "Do not connect the 3.8 V you measured directly to 3V3" (issue 674). {% if board.inside is defined %}So on an S3 the pads **3V3** and **5V** stay without solder and without a wire. {{ ref("mods/wireless-fit", "Which way round the module lies") }} says why the 3V3 pad needs care on this board.{% else %}So on an S3 the pads 3V3 and 5V stay without solder and without a wire.{% endif +%}

### What you need

- A Wireless Module with an ESP32-S3 or ESP32-C3 chip and at least 4 MB of flash, the memory that keeps its contents with the power off.{% if board.inside is defined %} For a ZT-706S, buy an **ESP32-S3 SuperMini with a pad printed B+**, and look for that pad in the seller's picture: the supply goes there. Ask for the voltage range of B+ before you buy. It must reach from {{ constant("battery.low_mv") / 1000 }} V to at least 4.7 V, and {{ ref("mods/wireless-route", "The range of B+: find yours") }} says why, which maker gives one, and what to do when nobody does.{% else %} Before you buy, ask for the voltage range of the pad that its supply goes to. It must reach from {{ constant("battery.low_mv") / 1000 }} V to at least 4.7 V. One maker, Nologo, gives 3.3 V to 6 V for the pad B+ of its ESP32-S3 SuperMini and for the pad 5V of its ESP32-C3 SuperMini (www.nologo.tech, read on 28 and 29 December 2026). If nobody gives you a range for the module you have, take one whose maker does.{% endif +%}
- A USB data cable, for loading the module before it is wired.
- A computer with Python 3.10 or newer, for loading it ({{ ref("mods/wireless-load", "Load the module before it is wired") }}).
- A soldering iron with a fine tip, thin solder with flux inside, and a braid or a pump that takes solder away. One ZT-706S owner bridged two small pads beside the holes with "a relatively large soldering iron" (issue 674).
- Insulated wire in four colours, thin enough to go into the holes, a cutter and a stripper for it, and tweezers.
- Polyimide tape. It stands the iron's heat, where ordinary tape melts. It holds the module, and it keeps bare metal apart.
- A second meter, with continuity, ohms and DC volts, a clip for its black lead, and sleeving for its red tip.{% if board.inside is defined %} It needs a diode test as well if nobody gives you the range of B+.{% endif +%}
- A magnifying glass and a good lamp, to look at the joints.
- A phone or a computer with Wi-Fi, to see the module's network.
{% if board.inside is defined %}
- The tools of {{ ref("opening/before", "Before you open it") }}, to open the case.
{% endif +%}

::: {.callout .jargon}
**Soldering** joins two metal parts with solder, a metal that melts at a low temperature. The hot tip of the soldering iron heats the parts, the solder melts, runs between them and sets as a joint. **Flux** is a cleaning agent, usually inside the solder wire, that lets the solder spread over the metal.
:::

With these on the table, go on with {{ ref("mods/wireless-load", "Load the module before it is wired") }}.

