---
name: kairos
description: Edit and revise ophthalmic surgery videos, including cataract and IOL procedures, corneal surgery, vitrectomy, scleral buckling and combined cases. Use for teaching edits, step selection, FCPXML timelines, MP4 renders, Instagram Reels, thumbnail screenshots, captions, video descriptions, optional 3D animations of specific surgical steps, instrumental music or an introduction to Kairos.
---

# Kairos

## Choose the task

- **Introduction.** For a help request (`$kairos:kairos help` in Codex or `/kairos:kairos help` in Claude Code), a bare invocation without an active task or a question about getting started, use the introduction below. Answer specific questions directly.
- **New edit.** Use the two stages below. Keep the work and deliverables in the local workspace, off the source volume. Read [timeline preparation and verification](references/timeline.md) before reviewing source frames, building a timeline or rendering. Work offline without launching or controlling DaVinci Resolve.
- **Revision.** Use the latest reviewed version. During review, return the revised draft. For an already finished case, update the affected deliverables in place, preserving approved choices. A change to the cut or subtitle wording reopens review of those changes unless the user directs you to finish them.
- **Final approval.** When the user accepts the finished edit, follow [cleanup after final approval](references/finishing.md#cleanup-after-final-approval) for that case and version. Do this even if the approval arrives in a later message.
- **Reel only.** Follow the [Reel guide](references/reels.md). Work from the supplied video or approved timeline and generate just the requested highlight.
- **Thumbnail only.** Follow [thumbnail selection](references/finishing.md#thumbnail-selection) using the specified video. Ask for the moment if missing. For an existing delivery, add or update just the PNG without re-rendering the video.
- **Specific requests.** Respect narrower requests such as just an SRT, a clean timeline, a soundtrack, a preview or a particular export. Do not expand these into a full edit. Explicit instructions about outputs or skipping review take precedence.

## Optional 3D animations

Keep animations off by default, including in full mode. Animate only the specific steps the user requests or explicitly accepts for this case. If the microscope view hides a useful teaching point, you may briefly suggest a named maneuver and explain what a 3D view would reveal. Continue the ordinary edit without waiting for a response. If the user asks for 3D without specifying steps, ask which to illustrate and offer concrete candidates. Skip this question when the steps are already clear.

For requested animations, follow the [3D animation guide](references/animation.md). Map the selected moments during draft review. Composite the insets during finishing or as a revision of an approved video. Keep the standard review and delivery workflow intact.

## Two-stage editing workflow

### 1. Draft the cut and subtitles, then stop

Build a clean editable FCPXML with straight cuts and the intended retimes. Start every new or revised project at `00:00:00:00` and verify `tcStart="0s"`. Write the synchronized UTF-8 SRT. Keep these two draft files together in a local review folder outside the final delivery. Verify source ranges, duration, clinical sequence and subtitle timing. Present links, runtime, a concise account of the cut and the numbered subtitle text with timestamps for feedback. For batches, provide a readable numbered review per case.

**Ask about the thumbnail and Reel together during draft review.** Suggest a sharp frame and one short sequence with edited times and a reason for each. Ask “Which moment should I use for the thumbnail, and which part should the Reel highlight?” Accept a time, range, named maneuver, delegation or opt-out independently. Ask only for missing choices. Group them by case for batches. If draft review is skipped, ask at finishing. See [Reel selection and framing](references/reels.md).

**Stop for the user's review of both picture and subtitles.** Save the cut list and review state in the work area. Apply feedback against the displayed cue numbers and version, then return the revised draft. Do not start finishing, generate music or render a final MP4 during review. A requested review preview stays separate. Silence, feedback on one cue or a runtime target alone does not approve the draft.

### 2. Finish the approved version

Proceed when the user approves the cut and subtitles or explicitly says to finish that version. Track approvals per case. Do not repeat the checkpoint for a version already approved. Read [finishing and delivery](references/finishing.md). Preserve the approved frames, retimes, runtime and cue text. For the main video, add the 1.005× zoom, short cross-dissolves, fast fades from and to black, burned-in captions, upper-right credit and original music at −10 dB. Render and verify the MP4.

Extract the [chosen thumbnail](references/finishing.md#thumbnail-selection) from the finished MP4. Generate a [vertical Reel](references/reels.md) of the chosen highlight by default. Start the Reel at full picture brightness with no visual fade-in. Keep the closing picture fade and both audio fades. Deliver **seven files in a local subfolder named `kairos`** per case and length, for example `outputs/<case>/kairos/`. Include an editable `.fcpxml`, stereo music `.wav`, editable `.srt`, finished `.mp4`, `.md` with the title and description, a full-resolution `.png` screenshot and a separate `<stem>_Reel.mp4`. Keep drafts, intermediate files and checks elsewhere. Link the folder, main video, Reel and thumbnail and report the frame time. Report any limitations or requested exceptions.

### After delivery

Keep working files available for revisions until the user explicitly approves the finished video. Approving the draft, saying “finish this version,” receiving a render or requesting changes leaves cleanup pending. A revision needs approval of the revised export.

**On final approval, clean up by default without a separate confirmation.** Follow the [cleanup checks](references/finishing.md#cleanup-after-final-approval). Keep only the verified delivery package for that case and move its superseded local files to Trash. Honor requests to retain additional material. Preserve originals, shared files and other cases.

At the end of a completed edit, you may ask one brief question if a correction or teaching choice would help future edits. Name the technique and the exact lesson you propose to add to the [library](references/techniques/index.md). Skip routine prompts, repeated suggestions and intermediate drafts. Deliver the work regardless of the answer. Save a lesson only when the user explicitly requests or accepts it. Approval of a video alone covers that video.

### Introduction for new users

Explain Kairos briefly in the user's language. For help alone, stay in chat without opening media, creating files or starting an edit. If the user also requests work, follow the explanation with that work.

1. Explain what to supply. For a first cut, provide the recordings and identify what viewers should learn. Mention optional details such as target length, playback speed, key moments and the operative account. For revisions, identify the reviewed version and give timestamps from it. A written account alone can support a description or provisional captions.
2. Explain the two coverage choices below and the review checkpoint. Mention that users can request a synchronized 3D inset for a specific maneuver. First the user reviews an editable timeline and separate subtitles. Ask the user to select a thumbnail moment and a Reel highlight during review. After approval, the `kairos` folder adds the scored, captioned MP4, WAV, Markdown listing, PNG thumbnail and 9:16 Reel. The timeline links to the originals, so keep them available. Explain that accepting the finished video triggers cleanup of local drafts and working files.
3. Give one short, copyable example tailored to the user's case. If the procedure is unknown, use the current host’s invocation followed by a request such as `Edit this cataract recording into a three-minute teaching video. Focus on the capsular support decision.` Avoid presenting optional details as prerequisites.

## Select the surgical guide

Read the relevant sections before choosing shots or describing a maneuver. Classify the case by the work performed in this operation. Use the actual recording and case account to establish what happened. The guides are viewing aids, not mandatory sequences.

- [Anterior segment](references/anterior-segment.md) covers cataract, capsule and zonules, pupil and iris, anterior vitrectomy, IOL procedures and corneal surgery. An anterior vitrectomy or history of PPV alone does not make the current case combined.
- [Posterior segment](references/posterior-segment.md) covers pars plana vitrectomy (PPV), diabetic and macular dissection, retinal detachment and external buckling, including PPV with a buckle.
- **Both segments.** Read both guides for phacovitrectomy and any planned or unplanned work spanning both segments. Use one chronological log. Check for ports before phaco, the timing of IOL implantation, wound management, the switch to posterior viewing and any return to the anterior chamber. Follow a displaced implant or lens material across views. Allocate time according to the teaching aim, preserving decisions that affect visibility, support or the next approach.

### Procedure and technique library

Check the [technique library](references/techniques/index.md) for a matching procedure. Read only the sections that apply to the recorded technique. Use the current footage, operative account and user corrections to decide what applies. Library entries never activate animation automatically.

## Review and select footage

Probe frame rate, frame count, timecode, audio and recording order. Align overlapping views by a shared event and show each action once unless a second view adds information. Use contact sheets for orientation, then review motion at native detail, including apparently stationary intervals. Track tissue and instrument tips through entry, contact, release and withdrawal. Examine brief events and joins frame by frame.

Log source ranges, visible actions, changes of plan and uncertainty. Keep recorded order, including returns to an earlier step. Distinguish visible findings from reported off-camera events. Never illustrate one action with a different maneuver. Preserve the reason for an operator change and the response when relevant.

**Standard mode** selects the shots that explain the teaching point. Establish the initial problem, the decision, the maneuver and the visible result. Keep routine steps when they help the viewer follow the case.

**Full mode** applies when the user requests every step. Review the entire recording. Keep a recognizable example of each distinct action, including brief access, inspection and closure steps. Preserve separate lesions, new tissue planes and changes of technique. Check both components and the transitions in combined surgery. Use the step coverage check in the timeline guide where applicable. Report any gaps, distinguishing missing footage from editorial omissions.

For new teaching edits, skip idle footage and start at 200% playback unless another speed is requested. Leave a few frames around each action. Return to real time if acceleration obscures a decisive moment and the speed is flexible. Sample the beginning, a representative middle and the end of long repetitive passes. Trim repetitions before shortening a change of technique, complication or result. Calculate runtime after retiming.

Review the footage beyond the proposed ending. For anterior segment cases, favor a brief sponge check of the incisions when it is visible and fits the pace. Show contact and withdrawal, then let the viewer see the eye clearly for a moment before cutting away. If the check is absent, obscured or repetitive, finish on the clearest completed action and final view available. A routine check usually needs no caption.

### Revisions and multiple lengths

Start from the latest approved cut or explicit cut list. Preserve unaffected tracks, transitions, retimes, titles, audio and the existing use of speech or captions. Apply new editing defaults only to new material. Flag a gap rather than silently restoring previously removed footage.

When a user supplies a newer manual timeline, use its cuts and retimes as the baseline. Compare it with the last review, preserve omissions and map the requested changes by source frame. Read the current SRT and Markdown before writing. Retain the user’s wording, title, credit and deletions across exports. Check cue placement by text or stable identifier after renumbering. Track the thumbnail, Reel and any insets by maneuver so revisions preserve their intended frames.

Before cutting, locate each quoted line and timestamp in the reviewed version. Map it to the relevant source frames when available. Record what to keep, reword or remove. Removing a repeated caption does not imply cutting the shot. For each runtime, map retained moments to the revised timeline, retime cues and review the corrected passages and adjacent cuts.

## Clinical accuracy and imaging

Use the latest confirmed case details consistently in clip names, titles, captions, narration and listings, including the Reel. Flag conflicts between the account, file names and footage. Verify laterality and orientation before labeling a side. Do not infer agent identity, concentration, gauge, implant model, suture material or settings from color or habit. Keep postoperative outcomes distinct from intraoperative appearances.

If similar passes remain ambiguous and the distinction affects the edit, show a small labeled selection with original recording times and ask the surgeon to identify the relevant one. Record the choice and map it into the cut. For rotation, establish the viewpoint and any mirroring before labeling direction. Check corrections in the footage, inset, captions, listing and Reel together.

Use only the requested original clinical images. Confirm modality, eye and visit from the supplied information. Distinguish color fundus images from autofluorescence and anterior segment OCT from retinal OCT. Fit each complete image proportionally without retouching or cropping. Place labels in the margins when possible. Keep visual acuity in the supplied notation and associate it with the correct visit.

For each version, search for superseded terms, including spelling and subscript variants. Inspect any rendered frames for obsolete burned-in text, duplicate captions and incorrect image labels.

## Titles, descriptions and captions

The full text package includes a title, a listing description and an SRT. For narrower requests, provide only the requested items. Default to US English for an ophthalmology audience unless the user specifies otherwise. Match the supplied voice. Use concise clinical prose for routine actions, “I” for a personal decision and “we” to walk a colleague through a maneuver when appropriate. Keep documented uncertainty and candid observations. Do not invent intent, operator names or affiliations.

### Titles and descriptions

Read [local publishing preferences](references/finishing.md#local-publishing-preferences) before drafting the listing. Prefer a short, natural, sentence-case title naming the procedure. Add the diagnosis or specific challenge when it helps identify the case. Avoid implying that a complication occurred when the surgeon prevented it. Use a familiar abbreviation, device name or combined procedure when it helps identify the case. Preserve supplied titles unless a change is requested. Use “Resident case” when training is central and append `(#N)` for a known series number.

Open with the finding or history that explains the clinical problem. A sentence may suffice for a simple demonstration. For a complex case, follow the decisions and operative course in order. Include documented complications, conversions or outcomes. For a full YouTube listing, put supplied operator credits on a separate line and preserve relevant links, chapters and music credits. Update chapter times when the edit changes.

### Subtitles

Leave the opening gap free of alignment placeholders. For a new SRT, start the first cue at `00:00:01,500` relative to the timeline start. Open with one or two short cues explaining the presentation unless already shown or directed otherwise. Preserve existing timing on unchanged passages of a revision.

End every new or revised main subtitle track with one standalone cue reading “Thank you for watching!” Show it for two seconds, starting five seconds before the edited video ends and ending three seconds before it ends. Leave the final three seconds free of subtitles. Recalculate the timing for each cut after any runtime change. Move an overlapping preceding cue earlier while keeping it aligned with the action. Verify that the sign-off appears only once.

Write as a colleague explaining the case. Use verbs and familiar terms such as “rhexis,” “I/A” and “ILM.” Connect the visible reason for a decision to what happens next. “The hyaloid is still attached here” can orient the viewer before a subtle release. Name a relevant instrument change at its first confirmed use. Leave clear stretches of surgery between cues and omit repeated explanations. One caption can cover a sequence of related actions. Preserve each distinct visual step even when combining cues.

- **With a finished cut or timeline and sources**, align cues to the visible action across retimes, cuts and dissolves. Use elapsed time from the first timeline frame.
- **With timed notes**, follow the stated timebase and disclose when alignment rests on those notes alone.
- **With prose alone**, use any supplied phase timings or estimate reading time in narrative order. Name the draft `*_provisional.srt` and explain that alignment remains to be checked.

Write UTF-8 SubRip with sequential cue numbers, `HH:MM:SS,mmm --> HH:MM:SS,mmm` intervals and blank lines between cues. Break naturally into one or two lines. After the first cue's start, align new boundaries to known timeline frames before rounding to milliseconds. Check reading time, positive duration, order, overlap and bounds. For automatic alignment in Resolve, right-click the imported SRT in the Media Pool and choose **Insert Selected Subtitles to Timeline Using Timecode**. Dragging the SRT to frame zero moves the first cue there and loses the opening gap.

For the finished export, use the same cues for the MP4 and a separately editable SRT. Check contrast, outlines, subscripts and placement throughout each cue, especially at view changes. Keep the instrument tips and guide-specific landmarks visible. Adjust the timing or position if needed. Flag any positioning that must be set after SRT import.

## Instrumental soundtrack

For approved edits and standalone music requests, reuse an approved track when available. Otherwise, unless directed differently, create an original synthwave instrumental with the energy of a neon-lit 1980s arcade chase. Use heavy synth bass, punchy gated drums, playful retro leads and a continuous driving beat. Leave short gaps between lead phrases while the bass and drums keep moving. Vary the riffs, arpeggios and drum fills without mid-track drops or quiet resets, including at joins. Save the resolution and fade for the end.

Match the requested duration or the final edited runtime. Align musical phrases to named moments where natural without changing the picture edit.

Use the host’s music generation tool when available. Keep identifying details and clinical media out of music prompts. Deliver one stereo WAV at its original mix level aligned to timeline start. Apply the −10 dB gain once in each playback path, never twice. For consecutive pieces, match levels, join at a phrase boundary and account for overlap in the total length. Check the transition and ending in the final mix, including the MP4 if rendered.
