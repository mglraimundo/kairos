# Optional 3D surgical animations

Use a short, synchronized 3D inset to explain a specific maneuver the user has selected. Limit the work to those steps. A request to show every surgical step concerns footage coverage. A previous case with animations does not opt another case in.

## Plan from the reviewed footage

- Identify what the viewer should see. For example, “A side view could show where the keratome leaves the tunnel. Would you like that inset?” Make suggestions selectively and continue any independent editing.
- Log the edited frame range and visible landmarks for each step. Match approach, first contact, change of plane, release and withdrawal to the actual footage after cuts and speed changes. Remap these events after revisions.
- Use the surgeon's account and the recording to establish orientation, instrument paths, tissue relationships and dimensions. Ask about consequential ambiguity before depicting it. Omit uncertain detail. Label a schematic view clearly and use approximate measurements only when supplied or confirmed for that case.
- Keep the draft timeline and SRT clean. If requested, put a short preview in the review area. An animation request alone does not approve the cut or captions.

## Build and composite

Model the relevant anatomy and instruments as separate 3D objects in a local renderer. Keyframe their movement relative to tissue landmarks. Maintain contact, depth, occlusion and tissue continuity as structures deform and recoil. Inspect the motion between keyframes for clipping, floating instruments and unintended gaps.

Use an overhead view to establish orientation and a section or oblique view to reveal depth. Keep the same landmarks identifiable across views. Use a compact dark panel, restrained color, a short step title and sparse labels. Place it in quiet space clear of the operative field, tips, subtitles, logo and credit throughout the maneuver. Fade it in and out briefly. Keep the surgical footage visible and the approved runtime unchanged.

Render at the timeline cadence with transparency or a mask. Composite from the clean picture or the last approved version without that inset. Replace superseded graphics at their source. Keep scene files, event timings and render scripts in the local work area for revisions.

## Example from one MSICS edit

These are case-specific choices. Use only the requested steps and adapt them to the recorded technique.

- **Tunnel construction.** Show the initial scleral outline, establishment of the lamellar plane, advance into clear cornea and enlargement of both side pockets. Reveal the final trapezoid. In this example the external and internal widths were approximately 7 and 9 mm, extending from 2 mm posterior to the limbus to 2 mm into clear cornea.
- **Anterior chamber entry.** Show the keratome advancing with small side-to-side movements within the tunnel. In section, mark the distal end of the corneal dissection. The tip reaches that endpoint before entering the chamber. Avoid depicting a separate puncture through the tunnel floor.
- **Bimanual nucleus rotation.** Track both instrument tips and their contact points as the nucleus rotates from the bag through the pupil into the anterior chamber. Show the change in depth and the final position.
- **Phaco sandwich.** Show the vectis beneath the nucleus and the Sinskey hook above it. Keep the lateral ends of the wound joined. The lips stretch locally around the advancing nucleus and settle back as it clears.

## Check and deliver

Review the animated passages in motion alongside the operation, then inspect critical contacts and adjacent cuts frame by frame. Check labels, anatomy, timing, legibility and clearance at export size. Verify that unaffected footage, cue timing, audio and duration are preserved. For a revision, provide a short review clip of the changed passages outside the delivery folder and keep the prior version recoverable.

For the standard five-file delivery, composite the animations into the MP4 and keep the FCPXML editable without them. State that distinction at handoff. If the user requests editable overlays, agree on the extra media to deliver and verify all links. When writing the Markdown description for an animated export, add one short sentence naming the illustrated steps. Omit that sentence from versions without animations.
