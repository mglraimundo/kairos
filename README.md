# Kairos

Kairos helps ophthalmologists turn surgical recordings into teaching videos with **Codex** or **Claude Code**. Give the agent the recordings and a teaching goal. It selects the operative moments, keeps the sequence in order and builds an editable FCPXML timeline for DaVinci Resolve.

> Edit this phacovitrectomy into a five-minute teaching video. Keep phaco brief. Show how the traction changes during segmentation and preserve the switch to bimanual dissection. Include an MP4 with English captions.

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
$kairos:kairos Edit case-01.mp4 into a 3-minute cataract teaching timeline.
Keep the capsulorhexis rescue at normal speed. Show every step.
```

For a revision in Claude Code:

```text
/kairos:kairos Revise the attached cut. At 01:05 we are still segmenting.
Correct the caption and keep the shot. Export a five-minute MP4 and an SRT.
```

### What you receive

| Output | When to request it |
| --- | --- |
| Editable FCPXML | Default for an edit. Every timeline starts at `00:00:00:00`. Keep source recordings and linked assets available for Resolve. |
| MP4 | Ask for a playable render. New edits default to 1920 × 1080 progressive. Specify burned-in captions if desired. |
| SRT | Ask for editable subtitles. In the Resolve Media Pool, right-click the imported SRT and choose **Insert Selected Subtitles to Timeline Using Timecode**. With notes alone, timing is provisional. |
| Title and description | Request separately or alongside the edit. The default audience is ophthalmologists and the default language is US English. |
| Instrumental music | Opt in for 1980s arcade synthwave with heavy synth bass, punchy gated drums, playful leads and a continuous beat, or request another style. Music generation depends on the tools available in your client. |

### Tools and review

The plugin supplies editing instructions and Python checks for [timeline speed and source ranges](plugins/kairos/skills/kairos/scripts/check_fcpxml_retimes.py) and [coverage of marked steps](plugins/kairos/skills/kairos/scripts/check_steps.py). The checks use the Python standard library. The [timeline guide](plugins/kairos/skills/kairos/references/timeline.md) shows how to run them with [uv](https://docs.astral.sh/uv/).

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
