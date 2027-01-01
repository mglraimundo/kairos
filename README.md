# Kairos

Kairos helps ophthalmologists turn surgical recordings into teaching videos with **Codex** or **Claude Code**. Give the agent the recordings and a teaching goal. It selects the operative moments, keeps the sequence in order and prepares an editable DaVinci Resolve timeline and subtitles for review. Once you approve them, Kairos finishes the video and a short vertical Reel.

> Edit this phacovitrectomy into a five-minute teaching video. Keep phaco brief. Show how the traction changes during segmentation and preserve the switch to bimanual dissection.

[Install in Codex](#codex) · [Install in Claude Code](#claude-code) · [First edit](#first-edit) · [Update](#updates)

## Installation

This repository is a custom plugin marketplace. Both clients use the [same skill](plugins/kairos/skills/kairos/SKILL.md). Choose your client and run its commands in a terminal with Git available. The first command registers this GitHub repository. The second installs Kairos for your user account.

### Codex

Use a version of the Codex CLI that supports `codex plugin marketplace`.

```sh
codex plugin marketplace add mglraimundo/kairos
codex plugin add kairos@kairos-marketplace
codex plugin list --marketplace kairos-marketplace
```

Check for **installed, enabled**. Start a new Codex session and enter this in the chat.

```text
$kairos:kairos help
```

In the desktop app, restart the app if the plugin has not appeared. If you have an older standalone copy, verify the plugin first, then move the old skill folder outside the skills directory to avoid duplicate entries. See [Codex plugins](https://learn.chatgpt.com/docs/plugins) and [repository marketplaces](https://developers.openai.com/plugins/build/plugins).

### Claude Code

Use the Claude Code CLI. These commands apply to Claude Code, including its interactive terminal.

```sh
claude plugin marketplace add mglraimundo/kairos
claude plugin install kairos@kairos-marketplace
claude plugin details kairos@kairos-marketplace
```

Start a new Claude Code session and enter this in the chat.

```text
/kairos:kairos help
```

The first `kairos` names the plugin and the second names its skill. See [Claude Code plugin installation](https://code.claude.com/docs/en/plugins/install) and [skill invocation](https://code.claude.com/docs/en/skills).

## First edit

Work in a separate case folder. Give the agent access to the relevant files and specify the recording order if it is unclear. Include your operative notes for details that are difficult to establish visually, such as a tamponade agent or the reason for a change in technique.

- **Standard** selects the moments needed to explain the main decision and its result.
- **Full** keeps a recognizable example of each distinct recorded action. Ask to “show every step” to use it.
- **Revision** starts from the cut you reviewed. Give timestamps from that version and distinguish changes to captions from changes to footage.

For a new teaching edit, Kairos starts at 2× playback and slows down brief decisive maneuvers when needed. Specify a different speed, duration or language in your request. For example, in Codex:

```text
$kairos:kairos Edit case-01.mp4 into a 3-minute cataract teaching video.
Keep the capsulorhexis rescue at normal speed. Show every step.
```

For a revision in Claude Code:

```text
/kairos:kairos Revise the attached cut. At 01:05 we are still segmenting.
Correct the caption and keep the shot. Show me the revised subtitles.
```

### Review and delivery

**First, review the edit.** Kairos provides a clean FCPXML timeline starting at `00:00:00:00`, a timed SRT and numbered captions for feedback. Refer to a cue number or timeline timestamp to revise the draft. In Resolve, right-click the imported SRT in the Media Pool and choose **Insert Selected Subtitles to Timeline Using Timecode**. Kairos waits for approval of the cut and subtitles before finishing.

**Then say “Finish this version.”** The main video gets a 1.005× zoom, short dissolves between shots and fast fades from and to black. It burns in captions over soft translucent black, places the approved name in the upper right and mixes original arcade synthwave at −10 dB. You can specify a different style, supply music, omit the credit or request individual outputs. Set a recurring credit by putting the exact display name on one line in `~/.config/kairos/credit.txt`.

During review, Kairos suggests a thumbnail frame and a [Reel highlight](plugins/kairos/skills/kairos/references/reels.md) and asks for any missing choices. Give a timestamp, a range in the edit or a maneuver. You can delegate either choice or skip either output. A Reel usually runs about 15 seconds. It opens at full brightness so the first frame can serve as a thumbnail. The picture fades out at the end and the music fades at both ends. Ask for a preview if you want to check the phone layout before delivery. Kairos exports files locally and does not post them.

For recurring listing preferences, optionally add `~/.config/kairos/publishing.json` with the fields `surgeon`, `affiliation`, `title_style` and `description_style` as text. The [local profile](plugins/kairos/skills/kairos/references/finishing.md#local-publishing-preferences) keeps the surgeon and hospital together in the Markdown while the video uses the display name. Case-specific instructions and your own edits take precedence.

Each finished case gets a local `kairos` subfolder with seven files by default.

| File | Contents |
| --- | --- |
| FCPXML | Editable timeline linked to the original recordings and delivered WAV. Keep those files available. |
| WAV | Full-length stereo instrumental at the original mix level. |
| SRT | Editable subtitles matching the burned-in cues. Avoid enabling duplicate captions when reopening the finished project. |
| MP4 | Finished 1080p video with captions and mixed music. |
| PNG | Full-resolution screenshot of the selected frame from the finished MP4, including any visible captions and 3D insets. |
| Markdown | Suggested title and description in US English with any confirmed surgeon credit. |
| `_Reel.mp4` | 1080 × 1920 highlight with the approved music and name. An approved animation can appear below the surgical view. |

See the [finishing guide](plugins/kairos/skills/kairos/references/finishing.md) for styling, music and delivery checks. Music generation depends on the tools available in your client.

### Cleanup after final approval

Kairos keeps working files while you review the finished video. Once you approve the final export, it verifies the delivery package, moves that case’s local drafts and working files to Trash, then checks the package again. The original recordings and other cases stay untouched. Ask to keep any extras, such as 3D scene files, before or when you approve the final edit.

### Optional 3D animations

Name the steps you want illustrated. Kairos can suggest an inset when the microscope view hides a tissue plane or instrument movement. It only animates steps you request or accept, even if you ask to show every step.

> Add synchronized 3D insets for keratome entry and nucleus delivery in this MSICS case. Show where the blade enters the anterior chamber and how the wound stretches around the nucleus.

The [animation guide](plugins/kairos/skills/kairos/references/animation.md) covers timing, anatomy and review. The insets appear in the rendered MP4. The standard FCPXML keeps the underlying surgery editable without the insets.

### Procedure and technique library

The [library](plugins/kairos/skills/kairos/references/techniques/index.md) groups editing and optional animation guidance by procedure and maneuver, including [ICL implantation](plugins/kairos/skills/kairos/references/techniques/icl.md), [MSICS](plugins/kairos/skills/kairos/references/techniques/msics.md) and [Morgagnian cataracts](plugins/kairos/skills/kairos/references/techniques/morgagnian.md). The [IOL optics guide](plugins/kairos/skills/kairos/references/techniques/iol-optics.md) covers the TECNIS PureSee posterior surface and a comparison of monofocal, trifocal and extended depth of focus lenses.

After delivering an edit, Kairos may ask whether to save a specific lesson for future cases. You decide which lessons to add.

### Tools and review

The plugin supplies editing instructions and Python checks for [timeline speed and source ranges](plugins/kairos/skills/kairos/scripts/check_fcpxml_retimes.py) and [coverage of marked steps](plugins/kairos/skills/kairos/scripts/check_steps.py). The [delivery checker](plugins/kairos/skills/kairos/scripts/check_delivery.py) distinguishes the two MP4s and supports older packages with `--no-reel` and `--no-thumbnail`. The basic checks use the Python standard library. Optional full video verification uses PyAV. The [timeline guide](plugins/kairos/skills/kairos/references/timeline.md) shows how to run them with [uv](https://docs.astral.sh/uv/).

For video work, use a client with file access, shell execution and image inspection. Have a media tool such as FFmpeg with ffprobe available. The plugin does not bundle codecs or a rendering engine. Resolve is only needed if you want to open the timeline there.

Review the [anterior](plugins/kairos/skills/kairos/references/anterior-segment.md) and [posterior](plugins/kairos/skills/kairos/references/posterior-segment.md) guides for examples of what the agent looks for. The operating team should verify clinical details, captions and the finished sequence before sharing.

**Clinical material** belongs outside this public repository. Use de-identified files in an environment approved for your work. Review your client's data handling before providing recordings, images or case notes. Do not post clinical material in issues or pull requests.

## Updates

Refresh the marketplace and the installed plugin, then start a new session.

**Codex**

```sh
codex plugin marketplace upgrade kairos-marketplace
codex plugin add kairos@kairos-marketplace
```

**Claude Code**

```sh
claude plugin marketplace update kairos-marketplace
claude plugin update kairos@kairos-marketplace
```
