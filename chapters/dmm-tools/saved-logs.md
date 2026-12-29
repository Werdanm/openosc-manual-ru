{#! sources: docs/DMM_SESSION_LOGGING.md; docs/DMM_CURRENT_LOOP.md; src:src/application/instruments/meter_log.cpp; src:src/data/recorders.cpp; src:src/measurement/dmm/session.cpp; src:include/openosc/measurement/dmm/session.hpp; src:src/application/remote/menus.cpp !#}
{#! open: The lists and the trend view of a saved session are described from the firmware's source and documentation. The emulator cannot reach the logging pages, so there is no picture of them made from an instrument. !#}
The files that {{ ref("dmm-tools/logging", "Logging to a file") }} writes are kept on the instrument. You can open them and
delete them there: a session shows as a curve, a per-packet file as a list of readings. Two lists hold them: {{ menu("Measurement", "Logging", "Saved sessions") }}
for the **SES** files of the session log, and {{ menu("Measurement", "Logging", "DMM CSV logs") }} for the **DMM** files of the
per-packet logger.

### Saved sessions

The list shows the newest session first. Each row gives the session's mode and its length, or the word {{ says("unfinished") }}
for a session that ended without its end line. An unfinished session can still be opened.

Select a session with Up or Down, then press {{ key("MENU") }}, Right or {{ key("F1") }} to open it. An opened session shows
a trend, with these keys:

| Key | Trend |
| --- | --- |
| Left and Right | Move the cursor. Hold to move faster. Past an edge the view pans. |
| Up and Down | Zoom in and out about the cursor. {{ key("F1") }} and {{ key("F2") }} also zoom. |
| {{ key("F3") }} | Show the whole session. |
| {{ key("F4") }} | Back to the list. |
| {{ key("MODE") }} | Tap for the oscilloscope, hold for the generator. |

The trend shows the mode, the function, the length and the number of records above the plot. Its plot draws each pixel
column from that column's minimum to its maximum, so a one-reading spike or drop stays visible at any zoom. A gap where
the session has no value shows as a mark on the baseline, and an overload shows at the top. Below the plot are the
window's start and end times, the zoom factor, and a bar that shows where the window lies in the session. The cursor's
time, and the minimum, maximum and average of its column, are shown as you move it.

### DMM CSV logs

The list shows the newest file number first. Select a file, then open it as above. Each row shows the time elapsed since
the first reading, the reading, and its unit. An **H** marks a held reading and an **R** marks a relative reading. The unit
can change within one file.

Use Up and Down for one reading, {{ key("F1") }} and {{ key("F2") }} or Left and Right for a page, and hold Left or Right for
larger steps. {{ key("F3") }} jumps to the last reading, then back to the first, and {{ key("F4") }} returns to the list.

The viewer opens the original ten-column files, the files with four current-loop columns, and the newest ones, which add two
temperature columns. A loop row
shows the percentage recorded with it, even if you have changed the scale since. The loop columns are described in
{{ ref("dmm-functions/current-loop-settings", "The CSV columns") }}.

### Deleting

In either list, {{ key("F3") }} deletes the selected file, and {{ key("F2") }} clears all the completed files of that
type. Both ask for confirmation, with **Cancel** selected. Stop the recording of that type first. Clearing keeps unfinished
files, and {{ key("F4") }} stops a clearing that is under way; files already deleted stay deleted. You can also clear each
type under {{ menu("Settings", "Files & USB", "Clear files") }}.

If the screen says {{ says("Cannot delete log") }}, the drive may be read-only:
{{ ref("troubleshooting/read-only", "The drive is read-only, or files are gone") }}. A file that answers {{ says("Invalid DMM CSV") }}
when you open it has no header line of the meter, or no row that can be read.

### What a session file holds

A session file, `SESnnnnn.CSV`, is plain text. The instrument does not show its rows: copy it to a computer to read them
({{ ref("files", "Screenshots and saved data") }}). It begins with a few lines that start with `#`. They give the mode, the interval or
the event band, the function, and the board. For a temperature they also name the thermocouple type or the platinum sensor,
and, except under the meter's own REL, the {{ says("Temp offset") }} as `temp_offset_c`. The values in the file include that
offset: subtract it to get the reading before it. The table follows, with this header:

```{.wide}
index,start_s,end_s,status,trigger,readings,first,last,min,max,avg,overloads
```

In interval mode the **trigger** column is empty. In event mode it says why a row began: `start`, `deviation`, `resume`
or `state`. Each row's **status** says what the meter received:

| Status | Meaning |
| --- | --- |
| `ok` | At least one valid reading. Only `ok` rows have values. |
| `overload` | Overload readings only. |
| `no_reading` | A blank reading, dashes, or a display the meter cannot read. |
| `held` | The meter's own HOLD froze the reading. |
| `other_function` | Another function or quantity, another thermocouple type, sensor or temperature offset, or the meter's own REL changed. |
| `no_data` | No reading to count: none arrived, or only the false readings of a change of range or unsettled resistance readings. |

The last line, `# end=...`, is the session's summary: how it ended, its elapsed time, and the counts of rows, readings and
overloads. A file without that line is unfinished. A session's times count from its start, so add the start time yourself
if you need the clock time.
