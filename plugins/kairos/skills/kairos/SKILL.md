---
name: kairos
description: Edit and revise ophthalmic surgery videos, including cataract and IOL procedures, corneal surgery, vitrectomy, scleral buckling and combined cases. Use for teaching edits, step selection, FCPXML timelines, MP4 renders, captions, video descriptions, instrumental music or an introduction to Kairos.
---

# Kairos

## Choose the task

- **Introduction.** For a help request (`$kairos:kairos help` in Codex or `/kairos:kairos help` in Claude Code), a bare invocation without an active task or a question about getting started, use the introduction below. Answer specific questions directly.
- **Edit or revision.** Deliver an editable FCPXML timeline by default. Start every new or revised timeline at `00:00:00:00` and verify the exported project sequence has `tcStart="0s"`. Work offline without launching or controlling DaVinci Resolve. Read [timeline preparation and verification](references/timeline.md) before reviewing source frames, building a timeline or rendering. Render an MP4 only when explicitly requested for this edit, including previews and revisions.
- **Other deliverables.** Produce only the requested text, captions or soundtrack when no edit is requested. Generate music only on explicit request. An MP4 request alone does not imply music or burned-in text.

### Introduction for new users

Explain Kairos briefly in the user's language. For help alone, stay in chat without opening media, creating files or starting an edit. If the user also requests work, follow the explanation with that work.

1. Explain what to supply. For a first cut, provide the recordings and identify what viewers should learn. Mention optional details such as target length, playback speed, key moments and the operative account. For revisions, identify the reviewed version and give timestamps from it. A written account alone can support a description or provisional captions.
2. Contrast the two coverage choices below in plain language. Explain that FCPXML is an editable timeline that links to the original files. Keep those files available. An MP4 is a playable video. An SRT is a separate, editable subtitle file. Mention optional embedded captions and instrumental music.
3. Give one short, copyable example tailored to the user's case. If the procedure is unknown, use the current host’s invocation followed by a request such as `Edit this cataract recording into a three-minute teaching video. Focus on the capsular support decision. Include an MP4 with English captions.` Avoid presenting optional details as prerequisites.

## Select the surgical guide

Read the relevant sections before choosing shots or describing a maneuver. Classify the case by the work performed in this operation. Use the actual recording and case account to establish what happened. The guides are viewing aids, not mandatory sequences.

- [Anterior segment](references/anterior-segment.md) covers cataract, capsule and zonules, pupil and iris, anterior vitrectomy, IOL procedures and corneal surgery. An anterior vitrectomy or history of PPV alone does not make the current case combined.
- [Posterior segment](references/posterior-segment.md) covers pars plana vitrectomy (PPV), diabetic and macular dissection, retinal detachment and external buckling, including PPV with a buckle.
- **Both segments.** Read both guides for phacovitrectomy and any planned or unplanned work spanning both segments. Use one chronological log. Check for ports before phaco, the timing of IOL implantation, wound management, the switch to posterior viewing and any return to the anterior chamber. Follow a displaced implant or lens material across views. Allocate time according to the teaching aim, preserving decisions that affect visibility, support or the next approach.

## Review and select footage

Probe frame rate, frame count, timecode, audio and recording order. Align overlapping views by a shared event and show each action once unless a second view adds information. Use contact sheets for orientation, then review motion at native detail, including apparently stationary intervals. Track tissue and instrument tips through entry, contact, release and withdrawal. Examine brief events and joins frame by frame.

Log source ranges, visible actions, changes of plan and uncertainty. Keep recorded order, including returns to an earlier step. Distinguish visible findings from reported off-camera events. Never illustrate one action with a different maneuver. Preserve the reason for an operator change and the response when relevant.

**Standard mode** selects the shots that explain the teaching point. Establish the initial problem, the decision, the maneuver and the visible result. Keep routine steps when they help the viewer follow the case.

**Full mode** applies when the user requests every step. Review the entire recording. Keep a recognizable example of each distinct action, including brief access, inspection and closure steps. Preserve separate lesions, new tissue planes and changes of technique. Check both components and the transitions in combined surgery. Use the step coverage check in the timeline guide where applicable. Report any gaps, distinguishing missing footage from editorial omissions.

For new teaching edits, skip idle footage and start at 200% playback unless another speed is requested. Leave a few frames around each action. Return to real time if acceleration obscures a decisive moment and the speed is flexible. Sample the beginning, a representative middle and the end of long repetitive passes. Trim repetitions before shortening a change of technique, complication or result. Calculate runtime after retiming.

Review the footage beyond the proposed ending. For anterior segment cases, favor a brief sponge check of the incisions when it is visible and fits the pace. Show contact and withdrawal, then let the viewer see the eye clearly for a moment before cutting away. If the check is absent, obscured or repetitive, finish on the clearest completed action and final view available. A routine check usually needs no caption.

### Revisions and multiple lengths

Start from the latest approved cut or explicit cut list. Preserve unaffected tracks, transitions, retimes, titles, audio and the existing use of speech or captions. Apply new editing defaults only to new material. Flag a gap rather than silently restoring previously removed footage.

Before cutting, locate each quoted line and timestamp in the reviewed version. Map it to the relevant source frames when available. Record what to keep, reword or remove. Removing a repeated caption does not imply cutting the shot. For each runtime, map retained moments to the revised timeline, retime cues and review the corrected passages and adjacent cuts.

## Clinical accuracy and imaging

Use the latest confirmed case details consistently in clip names, titles, captions, narration and listings. Flag conflicts between the account, file names and footage. Verify laterality and orientation before labeling a side. Do not infer agent identity, concentration, gauge, implant model, suture material or settings from color or habit. Keep postoperative outcomes distinct from intraoperative appearances.

Use only the requested original clinical images. Confirm modality, eye and visit from the supplied information. Distinguish color fundus images from autofluorescence and anterior segment OCT from retinal OCT. Fit each complete image proportionally without retouching or cropping. Place labels in the margins when possible. Keep visual acuity in the supplied notation and associate it with the correct visit.

For each version, search for superseded terms, including spelling and subscript variants. Inspect any rendered frames for obsolete burned-in text, duplicate captions and incorrect image labels.

## Titles, descriptions and captions

The full text package includes a title, a listing description and an SRT. For narrower requests, provide only the requested items. Default to US English for an ophthalmology audience unless the user specifies otherwise. Match the supplied voice. Use concise clinical prose for routine actions, “I” for a personal decision and “we” to walk a colleague through a maneuver when appropriate. Keep documented uncertainty and candid observations. Do not invent intent, operator names or affiliations.

### Titles and descriptions

Lead with the diagnosis or pair it with the defining maneuver, as in “An encircling band for retinal dialysis.” Use a familiar abbreviation, device name or combined procedure when it helps identify the case. Preserve supplied titles unless a change is requested. Use “Resident case” when training is central and append `(#N)` for a known series number.

Open with the finding or history that explains the clinical problem. A sentence may suffice for a simple demonstration. For a complex case, follow the decisions and operative course in order. Include documented complications, conversions or outcomes. For a full YouTube listing, put supplied operator credits on a separate line and preserve relevant links, chapters and music credits. Update chapter times when the edit changes.

### Subtitles

Leave the opening gap free of alignment placeholders. For a new SRT, start the first cue at `00:00:01,500` relative to the timeline start. Open with one or two short cues explaining the presentation unless already shown or directed otherwise. Preserve existing timing on unchanged passages of a revision.

End every new or revised subtitle track with one standalone cue reading “Thank you for watching!” Show it for two seconds, starting five seconds before the edited video ends and ending three seconds before it ends. Leave the final three seconds free of subtitles. Recalculate the timing for each cut after any runtime change. Move an overlapping preceding cue earlier while keeping it aligned with the action. Verify that the sign-off appears only once.

Write as a colleague explaining the case. Use verbs and familiar terms such as “rhexis,” “I/A” and “ILM.” Connect the visible reason for a decision to what happens next. “The hyaloid is still attached here” can orient the viewer before a subtle release. Name a relevant instrument change at its first confirmed use. Leave clear stretches of surgery between cues and omit repeated explanations.

- **With a finished cut or timeline and sources**, align cues to the visible action across retimes, cuts and dissolves. Use elapsed time from the first timeline frame.
- **With timed notes**, follow the stated timebase and disclose when alignment rests on those notes alone.
- **With prose alone**, use any supplied phase timings or estimate reading time in narrative order. Name the draft `*_provisional.srt` and explain that alignment remains to be checked.

Write UTF-8 SubRip with sequential cue numbers, `HH:MM:SS,mmm --> HH:MM:SS,mmm` intervals and blank lines between cues. Break naturally into one or two lines. After the first cue's start, align new boundaries to known timeline frames before rounding to milliseconds. Check reading time, positive duration, order, overlap and bounds. For automatic alignment in Resolve, right-click the imported SRT in the Media Pool and choose **Insert Selected Subtitles to Timeline Using Timecode**. Dragging the SRT to frame zero moves the first cue there and loses the opening gap.

When embedding captions, use the same cues for the MP4 and a separately editable SRT. Check contrast, outlines, subscripts and placement throughout each cue, especially at view changes. Keep the instrument tips and guide-specific landmarks visible. Adjust the timing or position if needed. Flag any positioning that must be set after SRT import.

## Instrumental soundtrack

When the user requests music without specifying a style, create an original synthwave instrumental with the energy of a neon-lit 1980s arcade chase. Use heavy synth bass, punchy gated drums, playful retro leads and a continuous driving beat. Leave short gaps between lead phrases while the bass and drums keep moving. Vary the riffs, arpeggios and drum fills without mid-track drops or quiet resets, including at joins. Save the resolution and fade for the end.

Match the requested duration or the final edited runtime. Align musical phrases to named moments where natural without changing the picture edit.

Deliver a stereo WAV aligned to timeline start unless otherwise specified. For consecutive pieces, match levels, join at a phrase boundary and account for overlap in the total length. Check the transition and ending in the final mix, including the MP4 if rendered.
