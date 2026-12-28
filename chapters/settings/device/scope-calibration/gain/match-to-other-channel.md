{#! fingerprint: 318e938aa58daf3a !#}
{#! sources: src:src/ui/settings/catalog.cpp; src:src/application/gain_match.cpp; src:src/instrument/zero_calibration.cpp; src:locales/en.json; wiki:Calibration !#}
Match to other channel makes the channel you chose read the same as the other channel, on one shared
signal. The two channels can differ slightly in gain. This row corrects the gain of the chosen channel so
the two agree.

**What it does not do.** It does not set an absolute voltage. It matches the channels to each other. For
an absolute gain, use {{ menu("Device", "Scope calibration", "Gain", "Start measurement") }} with a known
voltage.

**What it changes.** The gain of the chosen channel, for the V/div both channels are set to on the oscilloscope,
saved in `scope_gain.json` when you save the match. The V/div row of this page is not used. To match another range, set
both channels to it, use a square wave whose height fits it, and match again.

**Before you start.**

- Select the oscilloscope as the instrument. Otherwise the screen says {{ says("Select Scope first") }}.
- Enable RUN, and finish any other operation first. Otherwise the screen says
  {{ says("Enable RUN and finish other operations") }}.
- Connect both ground clips to the ground of one stable square wave, one and the same point, then both probe tips to its
  signal. With a source of your own, you must first know which point its ground is, that the source is separated from
  mains, and that the most it can give is within {{ ref("safety/limits", "What the inputs can take") }}. Otherwise leave
  it unconnected: see {{ ref("safety/usb-not-isolated", "The USB port is not isolated") }}.
- While the oscilloscope is in use and the generator output is off, the instrument puts a 1 kHz square on the
  generator's signal terminal, unless {{ ref("settings/device/power/generator/generator-reference", "1 kHz reference") }} is
  switched off.
- Set the same probe ratio on both channels.
- Set Type to Voltage on both, in each channel's panel. With a current probe on either one, the screen says
  {{ says("Not for a current probe: set Type to Voltage") }}.
- Turn both channels on, set DC coupling and the same V/div on both. The match is refused in Roll, and when
  the channels use different ranges or AC coupling. There is no Roll at a time per division faster than
  {{ constant("roll.from_ms_per_div") }} ms.

1. Hold {{ key("MENU") }} to open Settings.
2. Choose {{ menu("Device", "Scope calibration", "Gain", "Match to other channel") }}, on the {{ row_page("settings/device/scope-calibration/gain/match-to-other-channel") }} page of its list, and press
   {{ key("MENU") }}. The match page opens with the title {{ says("MATCH CHANNEL GAIN") }}.
3. Follow the rows on the match page. It measures the signal, and then shows the new correction and how
   far the two channels differ near their edges. If it says {{ says("Under 60 codes: lower V/div") }} or
   {{ says("Input at the ADC limit: raise V/div") }}, the wave does not fit this range: change its height, or choose another
   range on both channels, and measure again. With equal probe ratios, use {{ says("Swap probes") }} too: you exchange the
   two probes' plugs at the inputs, as in {{ ref("calibration/match", "Match the two channels") }}.
4. Save the correction if the result is right. Choose Cancel to leave it as it was. Then take both tips off the signal, and
   the ground clips last.

**How to undo it.** Choose {{ menu("Device", "Scope calibration", "Gain", "Use factory gain") }}. It switches
off every gain correction, on both channels and every range, not only this one. For the full procedure, see
{{ ref("calibration/match", "Match the two channels") }}.
