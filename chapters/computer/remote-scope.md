{#! sources: src:src/scpi/scope.cpp; src:src/scpi/channel.cpp; src:src/scpi/waveform.cpp; src:src/scpi/engine.cpp (Engine::dispatch); src:include/openosc/scpi/engine.hpp (a comment quoted); src:src/scpi/errors.cpp (the text of error -241); src:src/application/remote/menus.cpp (the MATH and FFT names; refusals); src:include/openosc/ui/scope/options.hpp; src:include/openosc/acquisition/probe_attenuation.hpp; src:include/openosc/acquisition/request.hpp; src:src/instrument/data_access.cpp; src:src/scpi/header.cpp; docs/SCOPE_MATH.md; docs/SCPI_DESKTOP.md; docs/SCOPE_TRIGGERS.md; wiki:SCPI-Reference; the table: tools/scpi.py !#}
{#! open: Read from the firmware's source by tools/scpi.py on every build; none of these commands was run against an instrument of ours. A reply that is a block says only that it is a block and how it begins; what its data is, where the source does not say, is not described. !#}
These are the oscilloscope's commands: the channels, the timebase, the trigger, the acquisition, and the waveform, spectrum and Bode data that a computer reads. How a name is written and shortened, what a query and a set are, and where the rows come from is in {{ ref("computer/remote-system", "How to read a table") }}; how to send a command, in {{ ref("computer/remote", "How the computer connects") }}. Most answer only while the oscilloscope is showing, unless parallel mode is on ({{ ref("computer/remote#parallel", "Parallel mode") }}): **Answers in** says which. We have run none of the commands against an instrument.

Some replies are **blocks**: a reply that begins with `#`, then one digit that says how many digits the length has, then the length, then the data. A row says so when the source does.

{{ scpi_table("scope") }}

The errors in the rows are explained under the table in {{ ref("computer/remote-system", "Status, system, settings, files and menus") }}.

### How much a waveform reply holds

`WAV:POIN n` limits how many places along the record `WAV:DATA?` and `WAV:FRAM?` send, not how many values. `n` is 0, for every
sample, or at least 100. The chosen part of the record is cut into at most `n` equal pieces, called **buckets** (the last may
be shorter), and `WAV:POIN:MODE` says what comes for each:

| Mode | Values for each bucket | Bytes for each bucket |
|---|---|---|
| `STR` | 1: its first sample | 1 |
| `PEAK` | 2: the lowest and the highest sample | 2 |
| `MEAN` | 3: the lowest, the highest and the average | 4: one, one and two |

So `WAV:POIN 300` in the mode `MEAN` brings up to 900 values, 1200 bytes, for a channel. With `WAV:POIN 0` every mode sends one byte
for each sample. Take 128 from a single byte to get the sample as a signed number. The average is already signed, 256 times as
large, and its low byte comes first. In the preamble (`WAV:PRE?`) the second number is 0, 1 or 2 for the three modes, and the third is the number of
buckets that you get.

`WAV:VIEW?` and `WAV:ENV?` take a number of buckets of their own and always send pairs, as `PEAK` does: `WAV:VIEW?` from the
part between `WAV:STAR` and `WAV:STOP`, `WAV:ENV?` from the whole record.

`BODE:DATA?` answers with a block as well: a line with the four fields of `BODE:STAT?`, then 16 bytes for each measured point, 4 each
for frequency, gain, phase and flags, the low byte first.

### A current probe on a channel

A clamp with a voltage output on a scope input reads in amperes once the channel knows what it is
({{ ref("scope-measure/current-probe", "Current on the oscilloscope with a clamp") }}). From the computer:

1. Send `CHAN1:UNIT AMP`. It does what **Type** in the Channel menu does. `CHAN1:UNIT?` answers `AMP` or `VOLT`.
2. Send the clamp's sensitivity as amperes for each volt: `CHAN1:PROB 10` for 100 mV/A, `100` for 10 mV/A, `1000` for 1 mV/A.
3. Afterwards, send `CHAN1:UNIT VOLT` before you put a voltage probe back on, then the probe's own ratio, `CHAN1:PROB 1` or
   `CHAN1:PROB 10`: until you do, the channel multiplies by the clamp's number, and the volts can be wrong.

On such a channel the scale, the range, the offset, the trigger level when this channel is the source, the decoder's
thresholds for its line and the waveform data are in amperes. These commands accept `A`, `MA` and `UA`, refuse `V`, `MV`
and `UV`, and read a number without a unit as amperes. A reply keeps its form and does not say which unit it is in: where
a description says volts, the number is amperes, so ask `CHAN1:UNIT?`. A new `CHAN1:PROB` also converts a trace that
is held on the screen, and a file saved from it uses the new ratio. The Bode analyzer, the gain calibration and the channel
match measure volts, and refuse a current probe.

OpenOSC Panel, the project's browser program, does not ask for the type (we read version 0.58.1): it labels such a channel
in volts although the numbers are amperes. Check **Type** on the instrument. We have not tried any of this on an instrument.

### A filtered channel

A {{ ref("scope-controls/filter", "Filter a channel") }} setting changes what the screen draws. A program does not see it:
the waveform data, `WAV:MEAS?` and a saved waveform are unfiltered, and no command sets a channel's filter.

### MATH and the FFT readout

The rows of the Display menu are set from the computer with `DISPlay:CONTrol`, or `DISP:CONT`, the name of the row and a
number, the place of a choice counted from 0. It answers in the oscilloscope profile, and in parallel mode. What the choices do is in
{{ ref("scope-measure/math-functions", "MATH: multiply, integrate and filter") }} and
{{ ref("scope-measure/fft-levels", "Levels and distortion in a spectrum") }}. Version {{ version }} has these rows for them:

| Row | Choices |
| --- | --- |
| `MATH` | 0 Off, 1 `CH1+CH2`, 2 `CH1-CH2`, 3 `CH1×CH2`, 4 `CH1÷CH2`, 5 Integral, 6 Derivative, 7 Low-pass, 8 High-pass, 9 Notch 50 Hz, 10 Notch 60 Hz, 11 Average |
| `MATHINPUT` | 0 CH1, 1 CH2, for the operations from 5 up, which take one channel |
| `MATHCUTOFF` | 0 to 15, from 10 Hz to 1 MHz in steps of 1, 2, 5, for Low-pass and High-pass; 6 is 1 kHz |
| `MATHPOINTS` | 0 to 9, from 2 to 1024 points, each twice the one before, for Average; 3 is 16 |
| `MATHCOUPLING` | 0 DC, 1 Remove DC, for every operation |
| `FFTSCALE` | 0 Linear, 1 dBFS, 2 dBV, 3 dBu |
| `FFTTHD` | 0 Off, 1 THD, 2 THD+N, 3 SINAD |

Set `MATH` first: `MATHINPUT`, `MATHCUTOFF` and `MATHPOINTS` exist only with an operation that uses them, and otherwise the
answer is error -224. `DISP:CONT? MATH` reads the choice, with its name, and `DISP:CONT:OPT? MATH` lists all the names. For a 1 kHz
low-pass on CH1, with CH1 on, send `DISP:CONT MATH,7`, then `DISP:CONT MATHINPUT,0`, then `DISP:CONT MATHCUTOFF,6`.

`WAV:SPEC:DIST?`, in the table above, answers with one line even when the readout on the screen is off:
`revision,thd,harmonic,thdn,sinad,noise_dbfs,noise_vrms,band_hz,band_low_hz`.

- `revision` is the number that `WAV:SPEC?` gives for the same spectrum. If the two differ, the spectrum changed in between.
- `thd` and `thdn` are percentages. `harmonic` is the highest harmonic that `thd` counts, from 2 to 5.
- `sinad` is in dB.
- `noise_dbfs`, in dBFS, and `noise_vrms`, in volts RMS at the probe tip (amperes on a current probe's channel), are given
  only when no tone is found.
  `noise_vrms` also needs a calibrated channel.
- `band_hz` and `band_low_hz` are the highest and the lowest frequency counted, in Hz.

A figure that is not available reads `NAN`, except `harmonic`, which reads 0. With no usable spectrum on the screen the
answer is error -221. We have not tried any of this on an instrument.
