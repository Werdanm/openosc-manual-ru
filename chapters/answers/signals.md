{#! sources: course/examples.yml (q-wave, q-duty), worked by tools/course.py; this manual: the chapter Signals !#}
{% set w = ex("q-wave") %}{% set d = ex("q-duty") %}
The questions are in {{ ref("signals/try", "Things to try and to work out") }}.

### Work it out

1. **{{ w.peak_to_peak }}, {{ w.period }}, {{ w.rms }}.** Peak to peak is twice the peak for a sine; the period is one
   over the frequency; the RMS of a sine is its peak divided by the square root of two.
2. **Each pulse lasts a tenth of the period of {{ d.period }}, and the wave averages {{ d.average }}.** The average of a
   square from zero is its high level times its duty.
3. **The meter shows the RMS,** the steady voltage that heats a resistor as much, which for a sine is a little more than
   a third of the peak to peak. The oscilloscope's peak to peak is the whole height of the wave.

### Try it

These are what the parts' figures and the instrument's data lead us to expect, not readings of ours, unless an
answer says we read it.

4. The two should agree to within the half division you can read by eye. One period of a 1 kHz wave lasts one millisecond; the reference's own
   frequency is nominal{% if board.observed is defined and board.observed.probe_reference is defined %}, and on one
   ZT-706S we read {{ board.observed.probe_reference.readout_frequency }} on the frequency readout{% endif %}.
5. The tip on its own ground clip should give the smallest trace: the instrument's own noise. The tip held in the
   fingers should give a larger and regular one: your body picks up what is around it, mostly from the mains wiring of
   the room, and the tip passes it on. Hold a bare tip only under the conditions of the question: the instrument
   on {% if board.inside is defined %}its cell{% else %}its own power{% endif %}, the USB cable out, and nothing else
   connected. Everywhere else the fingers stay behind the collar of the probe
   ({{ ref("safety/limits", "Before every measurement") }}).
