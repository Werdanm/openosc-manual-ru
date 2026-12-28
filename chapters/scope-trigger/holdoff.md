{#! sources: docs/SCOPE_TRIGGERS.md; src:src/acquisition/trigger_gate.cpp; src:include/openosc/acquisition/trigger_holdoff.hpp; src:src/acquisition/trigger_record.cpp; src:src/ui/editors/trigger_editor.cpp; src:include/openosc/ui/editors/trigger_editor.hpp; src:src/ui/editors/property_navigator.cpp; src:src/instrument/scope_capture.cpp; src:include/openosc/acquisition/request.hpp; src:include/openosc/acquisition/sample_plan.hpp; src:src/acquisition/auto_setup.cpp; locales/en.json; screenshot trig-holdoff !#}
{#! open: we have not tried Holdoff on an instrument; the worked example is arithmetic from the trigger guide and the source, not a measured signal !#}
Some signals come in **bursts**: a group of pulses close together, then a pause, then the next group.
A remote control sends like this, and so do many sensors. In {{ says("Normal") }} mode the trigger takes the first crossing
it meets once it is ready, and that can be the first pulse of one burst and the fifth of the next. The
picture then jumps from pulse to pulse, although the level and the edge are right.

**Holdoff** cures this. It is the shortest time from one trigger to the next. After a trigger, the
oscilloscope takes no other one until that time is over. If the time ends in the pause after a burst,
the next pulse it can take is the first pulse of the next burst.

We have not tried Holdoff on an instrument: this section comes from the firmware and its trigger guide.

### Choose the time

Two times matter:

- how long one burst lasts, from the start of its first pulse to the end of its last;
- how long it is from the start of one burst to the start of the next.

Choose a holdoff **longer than the first and shorter than the second**. If the pause is longer than the
burst, choose a time shorter than the pause too. The holdoff then ends in the pause whichever pulse
the trigger took first, and the next picture is right. With a holdoff only just shorter than the
second time, the picture can settle on a later pulse of the burst and stay there.

*Example:* a sensor sends 8 pulses, each 0.4 ms long, one every 0.5 ms, and repeats this burst every
20 ms. The eighth pulse starts $7 \times 0.5 = 3.5$ ms after the first, so the burst lasts 3.9 ms, and the pause
16.1 ms. The holdoff belongs between the two. Take 10 ms.

A trigger on pulse 1 shuts out the other seven pulses, the holdoff ends in the pause, and the next
trigger is pulse 1 of the next burst. If the trigger first takes pulse 5, which comes 2 ms after
pulse 1, the holdoff ends 12 ms after pulse 1, in the pause too.

### Set it up

1. Show the signal and set an {{ ref("scope-trigger/edge", "edge trigger") }} with the level halfway
   up a pulse. On the lit {{ says("Trigger") }} card, press {{ key("F3") }} until it shows {{ says("NORM") }}. {{ says("Auto") }}
   can draw a picture without a trigger, and does not go by the first crossing
   ({{ ref("scope-trigger/edge#crossing", "Which crossing counts") }}).
2. Find the two times. Press {{ key("F1") }} if the Scale card is not lit, then {{ key("←") }} or
   {{ key("→") }} until two bursts are on the screen. Press {{ key("HOLD") }}, and count the divisions
   or use {{ ref("scope-measure/cursors", "cursors") }}. Press {{ key("HOLD") }} again to run.
3. Set the time per division so that one burst fits on the screen. In the example that is 500 µs per
   division, or 5 ms across the ten divisions.
4. Check {{ row_path("panel/scope/acquisition/record-memory") }}
   ({{ ref("scope-controls/horizontal", "How much the instrument keeps") }} gives the keys). At 64K, the setting of a new
   instrument, the record is one screen long here. If it shows more, choose 64K: 512K can cover about eight screens,
   here 40 ms, and the oscilloscope is still busy when the next burst comes. Press {{ key("F4") }} until you are back
   on the picture.
5. If the {{ says("Trigger") }} card is not lit, press {{ key("F3") }} once. Then press {{ key("←") }}
   until the pretrigger is 10 %. A new instrument has 25 %: of the 5 ms, only 3.75 ms would come after
   the trigger, less than the 3.9 ms of the burst. With 10 %, it is 4.5 ms. See
   {{ ref("scope-trigger/pretrigger", "Seeing what happened before") }}.
6. Press {{ key("MENU") }}. The {{ says("TRIGGER") }} panel opens. Press {{ key("↓") }} until {{ says("Holdoff") }} is selected, right after
   {{ says(row_after("panel/scope/trigger/trigger-holdoff")) }}, and press {{ key("MENU") }}.
7. Choose the time. {{ key("←") }} and {{ key("→") }} move one step: 1, 1.2, 1.5, 2, 2.5, 3, 4 and so
   on up to 9, then ten times as much. {{ key("↑") }} and {{ key("↓") }} move four steps. For 10 ms,
   starting from {{ says("Off") }}: press {{ key("↑") }} until the row shows 9 ms (six presses: 200 µs, 500 µs,
   900 µs, 2 ms, 5 ms, 9 ms), then {{ key("→") }} once.
8. Press {{ key("MENU") }} to keep the value ({{ key("F4") }} brings the old one back). Then press
   {{ key("F4") }} to close the panel.

{{ shot("trig-holdoff", "The Holdoff row on the second page of the panel, here at 1.2 ms. This is a test picture.") }}

The badge at the top left reads {{ says("TRIG'D") }}, and in each picture the first pulse of a burst
stands at the trigger triangle at the top edge. The first pictures after you start the scope may still begin inside a burst. Later ones move to its
first pulse.

Holdoff goes from 100 µs to 10 s, and is {{ says("Off") }} on a new instrument. The row is there for every trigger type:
{{ choices("panel/scope/trigger/trigger-type") }}. The holdoff counts real time, whatever the time per
division.

### When it does not help

- **Too short.** Between two pictures the oscilloscope needs the time that the
  record covers, and a few milliseconds to start again. A holdoff
  shorter than that has no effect. If that time reaches into the next burst, shorten the record, as in step 4.
- **Too long.** A holdoff longer than the time between
  bursts skips bursts. It can also end inside a later burst, and the picture jumps again.
- **The bursts vary.** Choose a time longer than the longest burst and shorter than the shortest
  spacing from start to start. Where the pauses are longer than the bursts, keep it shorter than the shortest
  pause as well. If no time fits, Holdoff cannot hold every picture still.
- **{{ says("Single") }}.** A new start takes its first trigger at once: after
  {{ key("HOLD") }}, for a Single shot and after a changed setting. Holdoff does not make a Single
  begin at the first pulse.
- **Bursts far apart.** The badge can read {{ says("WAIT") }} between bursts, as it should.
- **Roll** has no trigger and ignores the holdoff. See
  {{ ref("scope-controls/roll", "Slow signals and Roll mode") }}. {{ key("AUTO") }} (Auto Setup) switches the holdoff off.

To switch it off yourself, open the {{ says("Holdoff") }} row again, press {{ key("↓") }} until it reads
{{ says("Off") }}, and press {{ key("MENU") }}.
