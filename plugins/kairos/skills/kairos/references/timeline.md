# Timeline preparation and verification

## Source cadence

Check the decoded cadence against frame timestamps, especially with interlaced microscope recordings. A stream labeled 50 fps may hold 50 fields paired into 25 frames per second. Verify the field order and actual duration, and express the cut list in decoded frames. For 1080i50 with 25 frame pairs per second, use a 25p timeline by default, describe the source as interlaced, and deinterlace before sampling for a progressive render. Check rapid instrument motion at joins for combing and field offsets.

## Cut lists and step coverage

Run the examples from the work folder, replacing `/path/to/scripts` with the scripts directory in this skill.

Keep the ordered cut list in `cuts.csv` with UTF-8 columns `source,in_frame,out_frame,speed_percent`. Paths are absolute or relative to the CSV. Use zero-based source frames with an exclusive out frame. For matching rates, choose boundaries that yield whole timeline frames at the requested speed. Keep a separate cut list for each runtime.

For a new single-track picture edit in full mode at matching frame rates with floor sampling, mark a short, defining source interval for each observed step during review, before trimming. In standard mode use this check for easily missed events as needed. Keep `steps.csv` in the work folder with UTF-8 columns `source,in_frame,out_frame,step`. Use the same path and frame conventions as the cut list. Give distinct events separate rows. To protect a single frame n, use [n,n+1). For a long action choose several short intervals if needed.

```sh
uv run /path/to/scripts/check_steps.py cuts.csv steps.csv
```

[check_steps.py](../scripts/check_steps.py) lists the first elapsed timeline frame sampling each interval and flags any interval lost to cutting or speed changes. Inspect the action at the edited speed around each marker. A sampled frame alone cannot establish readability, completeness or correct identification. Adjust the boundaries or speed and rerun after changes. If an authoritative cut or a hard limit precludes coverage, report the gap. For other timelines compare the actual source mapping and playback to the log manually.

## Build and check the timeline

Set `tcStart="0s"` on every exported project `sequence`, including revisions. The first timeline frame is `00:00:00:00`. When revising a nonzero start, subtract the old origin from positions in the project sequence’s timebase. Preserve relative timing, intentional opening gaps, source timecodes, clip-local offsets and retime maps. Keep SRT cues relative to frame zero.

Verify the exported file before delivery. The full cut-list check below includes this test. For timelines outside its scope, run the start check separately and verify the edit using the appropriate checks below.

```sh
uv run /path/to/scripts/check_fcpxml_retimes.py timeline.fcpxml --start-only
```

Default new timelines and MP4 renders to **1920 × 1080, progressive, square pixels (Full HD)** unless the user requests another resolution. Keep the chosen timeline frame rate. In FCPXML, point the project’s `sequence` at the timeline format and each `asset` at its native media format. Fit the source proportionally in the draft. Apply the finishing zoom to operative footage only after approval. Preserve the canvas of a supplied timeline when revising it unless a resize is requested.

Build the timeline from a frame-accurate cut list. Reference each original recording once as an FCPXML asset using its full file URL, and reuse that asset for every excerpt. Express frame durations and offsets as rational seconds. Encode speed changes as editable time maps and use the same source-to-timeline mapping for the MP4. Keep source audio when requested or meaningful.

Resolve the sequence format reference and verify its dimensions against the requested canvas. Validate the XML structure, asset references, source in/out points, speeds and total timeline duration offline. Inspect the source frames at the timeline joins. For each MP4, also verify its dimensions against the sequence, decode it to check the frame count and compare the joins with the intended source frames. State which checks ran.

### Resolve FCPXML speed changes

For new constant-speed cuts from zero-based recordings at the timeline frame rate, use the full-recording time map for Resolve. For source range `[a,b)`, full asset duration `L` (all in seconds) and speed factor `s` (2 for 200%), set `asset-clip start=a/s`, `duration=(b-a)/s`, and `offset` to the timeline position. Use exact fractions. An odd source frame at 200% needs a half-frame local start. Never round it.

At 1× omit the map. Otherwise use `timeMap frameSampling="floor"` with two linear `timept` pairs `(time,value) = (0,0), (L/s,L)`. Anchoring the map at the excerpt or reusing the unscaled source start can make Resolve show the beginning of the recording or double the intended source offset. Avoid both. At 25 fps, a 200% shot starting at source frame 11775 has `start="471/2s"` and must show source frame 11815 at clip frame 20.

For the draft and the finished timeline in this mode, run [scripts/check_fcpxml_retimes.py](../scripts/check_fcpxml_retimes.py) against the original cut list, using the CSV columns above. Fix any mismatch and recheck.

```sh
uv run /path/to/scripts/check_fcpxml_retimes.py timeline.fcpxml cuts.csv
```

For mixed rates, nonzero source timecode, speed ramps or layered picture edits, verify the actual mapping separately. Check connected audio, captions and secondary layers independently of the picture validator.

The checker accepts centered transitions between adjacent picture clips. It verifies handle bounds and preserves the cut positions. Check the actual dissolve, titles, audio and opening and closing fades separately using [finishing and delivery](finishing.md).
