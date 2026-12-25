<p align="center">
  <img src="assets/readme/studio-hero.jpg" alt="AI-generated illustration of a cinema camera, film slate and warm studio lighting" width="100%">
</p>

<h1 align="center">Film Studio Kit</h1>

<div align="center">

[![npm version](https://img.shields.io/npm/v/film-studio-kit?style=flat-square&color=38a89d)](https://www.npmjs.com/package/film-studio-kit)
[![Skills.sh](https://img.shields.io/badge/Skills.sh-film--director-17283e?style=flat-square)](https://skills.sh/sorenammd/film-studio-kit/film-director)
[![License: MIT](https://img.shields.io/badge/License-MIT-38a89d?style=flat-square)](LICENSE)
[![Node.js](https://img.shields.io/badge/Node.js-18%2B-43853d?style=flat-square)](https://nodejs.org/)
[![GitHub release](https://img.shields.io/github/v/release/sorenammd/film-studio-kit?style=flat-square)](https://github.com/sorenammd/film-studio-kit/releases)

**An open-source AI filmmaking preproduction studio for screenwriters, creators and video-generation agents.**

[Quick start](#quick-start) · [Platform installation](#platform-installation) · [Workflow](#how-it-works) · [Example](#see-a-complete-example) · [All 16 skills](#the-creative-team) · [Contribute](#contributing)

</div>

The studio header and storyboard are AI-generated promotional illustrations, not photographs of a real production.

> **Development status:** The main branch includes post-v0.3.0 audit and hardening changes. Published npm and GitHub release artifacts remain v0.3.0; rebuild from the current source to test the unreleased improvements.

## What is Film Studio Kit?

Film Studio Kit is a portable collection of Agent Skills that turns a rough idea into a coherent film production plan. Instead of asking a video model to invent an entire film in a single prompt, it gives your AI assistant the responsibilities of a small film studio: interviewing the writer, building the story, designing characters, planning shots, directing performances, organizing the edit and sound, and checking the handoff before generation.

It is designed for short films, narrative social content, cinematic ads, trailers, tutorials, documentaries, product demos and experiments. The **screenwriter remains the decision-maker**. The agent proposes ideas and asks for missing choices; it does not silently lock important creative decisions or spend generation credits.

| Traditional one-prompt workflow | Film Studio Kit |
|---|---|
| A loose idea becomes a long video prompt | A writer-approved brief becomes a structured production plan |
| Faces, voices, costumes and setting can drift | Stable character and asset IDs connect the same identities across shots |
| Camera, story, music and edit are improvised together | Each discipline has its own specialist guidance and shared constraints |
| Hard to inspect or revise after generation | A readable screenplay, shot/cue sheets and machine-readable manifest can be reviewed first |
| Model-specific limitations discovered late | Provider-aware handoff records capabilities, unresolved checks and fallback plans |

## Quick start

Install the self-contained **film-director** skill using the Skills.sh CLI:

```sh
npx skills add sorenammd/film-studio-kit --skill film-director
```

Or use the published npm installer:

```sh
npx film-studio-kit install codex
# Other local targets:
npx film-studio-kit install claude-code
npx film-studio-kit install antigravity
```

The Node CLI requires Node.js 18+ and has zero third-party runtime dependencies. No Python, API key, paid service or background daemon is required for normal skill installation. The agent itself is supplied by your chosen platform.

In the agent's chat, start with:

> Use **film-director**. Interview me as the screenwriter first. Turn my idea into a screenplay, character bible, shot list, art direction, sound and music plan, and validated production manifest. Ask me to approve important creative decisions. Do not generate video yet.

Give the agent your idea, script, or creative brief. Review the decisions it requests, revise the plan, then separately authorize generation with your chosen tool.

## Platform installation

Choose the method that matches your environment. All paths use the same self-contained core skill and specialist references.

| Platform | Recommended path | Package / guide |
|---|---|---|
| Claude chat | Upload standalone skill ZIP through Customize/Skills | [Skill ZIP](https://github.com/sorenammd/film-studio-kit/releases/download/v0.3.0/film-director-claude-chatgpt-v0.3.0.zip) |
| Claude Code | Native plugin or npm installer | [Installation guide](docs/platform-installation.md#native-claude-code-plugin) |
| Google Antigravity | Native plugin or npm installer | [Plugin ZIP](https://github.com/sorenammd/film-studio-kit/releases/download/v0.3.0/film-studio-kit-antigravity-plugin-v0.3.0.zip) |
| ChatGPT | Standalone skill or portable plugin ZIP, where imports are available | [Plugin ZIP](https://github.com/sorenammd/film-studio-kit/releases/download/v0.3.0/film-studio-kit-chatgpt-plugin-v0.3.0.zip) |
| Codex | Skills.sh or npm installer | [Installation guide](docs/platform-installation.md#chatgpt-and-codex) |

<details>
<summary><strong>Native Claude Code plugin</strong></summary>

```sh
claude plugin marketplace add sorenammd/film-studio-kit
claude plugin install film-studio-kit@film-studio-kit-marketplace
```

Invoke `/film-studio-kit:film-director` in Claude Code. In the interactive chat, use:

```text
/plugin install film-studio-kit@film-studio-kit-marketplace
```

</details>

<details>
<summary><strong>Native Antigravity plugin</strong></summary>

```sh
agy plugin install https://github.com/sorenammd/film-studio-kit
```

Invoke `/film-director`. If your client supports local plugin bundles, use the release ZIP.

</details>

<details>
<summary><strong>ChatGPT and Claude chat (ZIP import)</strong></summary>

Download the [standalone skill ZIP](https://github.com/sorenammd/film-studio-kit/releases/download/v0.3.0/film-director-claude-chatgpt-v0.3.0.zip) and upload via the available Skills interface. ChatGPT additionally has a [portable plugin ZIP](https://github.com/sorenammd/film-studio-kit/releases/download/v0.3.0/film-studio-kit-chatgpt-plugin-v0.3.0.zip) for private plugin import when supported. Account availability and organization policies vary. If imports are unavailable, see the manual fallback in the [installation guide](docs/platform-installation.md#manual-fallback-and-validation).

</details>

<details>
<summary><strong>Installer options and pinned release</strong></summary>

```sh
npx film-studio-kit install codex --project /path/to/project
npx film-studio-kit install claude-code --global
npx film-studio-kit install antigravity --dry-run
```

The installer refuses to overwrite existing skills and rejects symlink destinations. You can also use the exact published v0.3.0 tarball:

```sh
npx --yes --package=https://github.com/sorenammd/film-studio-kit/releases/download/v0.3.0/film-studio-kit-0.3.0.tgz film-studio-kit install codex
```

</details>

**Distribution status:** npm and Skills.sh are public. Native Claude Code and Antigravity plugin packages have passed their respective validators. ChatGPT and Claude chat ZIPs are available for supported imports; these are not official vendor marketplace listings or assurances that every account can import them. See the [full platform guide](docs/platform-installation.md) and [release downloads](https://github.com/sorenammd/film-studio-kit/releases).

## How it works

<img src="assets/readme/workflow.svg" alt="Six stages: writer intake, story, character continuity, direction, post and audio, and QA handoff" width="100%">

### 1. Interview the screenwriter

The agent asks for the information that actually changes the film:

- **Story:** concept, premise, genre, narrative form, tone, theme, conflict, hook and ending.
- **Audience and distribution:** Instagram Reels, YouTube Shorts, long-form YouTube, cinema, advertising or another format; target audience, aspect ratio, duration, language and captions.
- **Characters:** name, age, face, body, wardrobe, movement, motivation, voice, accent and emotional behavior. Reference assets require the appropriate permissions.
- **Art and production:** visual style, environment, color, lighting, budget, available media, generator constraints and timeline.

A missing mandatory choice is a question to ask or an explicit decision to delegate, not an excuse to invent a permanent character or change the genre.

### 2. Develop the story and visual identity

The director coordinates story architecture and screenplay writing, then develops character and visual bibles. Stable IDs link characters, locations, props and planned reference assets. Genre and platform influence the hook, rhythm, framing and payoff; trend recommendations must be dated and evidence-led rather than promises of virality.

### 3. Plan each shot and the finished edit

Cinematography and mise-en-scène define blocking, composition, lens intent, camera motion, performance and lighting. The storyboard and shot list establish coverage, continuity, durations and dependencies. Editing defines transitions, pacing, screen direction, captions and platform-safe variants.

### 4. Design the sound and original score

Plan dialogue, voice continuity, Foley, effects, atmospheres, silence, mix priority and time-coded cues. The music-supervision role creates briefs for original or properly authorized music, keeping the score subordinate to the story. No copyrighted track or recognizable melody is reconstructed.

### 5. Validate and hand off

The generation-handoff role translates the approved creative plan into provider-aware prompts and asset routes; the quality gate checks continuity and readiness. The writer reviews unresolved decisions, resources and restrictions. Actual video generation, voice synthesis, media uploads, publication and spending remain separate decisions.

## See a complete example

**The Morning Cup** is a fictional, original 15-second cozy-comedy mystery for vertical Instagram Reels. A paper star falls out of a tin, Mira follows the clue, and discovers her missing cup. The four AI-generated, photorealistic storyboard panels below visualize the written plan. They are promotional planning illustrations with portrait-oriented panels rather than final 9:16 frames; the staged star and character details are approximate. They are not produced video, approved character references, or a change to the example’s original stylized 3D art direction.

<img src="assets/readme/morning-cup-storyboard.jpg" alt="AI-generated photorealistic four-shot storyboard: paper star, barista noticing an empty hook, cup on shelf, barista smiling" width="100%">

| Time | Story function | Shot and sound |
|---|---|---|
| 0–4s | Hook | Close-up; tin click and paper rustle |
| 4–8s | Search | Medium close-up; pan right and subtle underscore |
| 8–12s | Reveal | Close-up; tilt toward the star and cup |
| 12–15s | Payoff | Held smile; original dialogue and caption |

Explore the actual example files:

- [Readable production plan](examples/coffee-mystery/production-plan.md)
- [JSON production manifest](examples/coffee-mystery/manifest.json)
- [Shot list CSV](examples/coffee-mystery/shot-list.csv)
- [Audio cue sheet CSV](examples/coffee-mystery/audio-cues.csv)
- [Quality gate receipt](examples/coffee-mystery/qa-receipt.md)

The example is a workshop draft: writer lock, assets and provider verification are unresolved. It demonstrates the output structure, not a claim that a film has been generated.

## The creative team

The kit contains **16 modular Agent Skills**. The portable `film-director` entry skill bundles the 15 specialist references so agents can load the relevant guidance when needed instead of carrying every role in their prompt at once.

| Department | Skill | Responsibility |
|---|---|---|
| Direction | [film-director](skills/film-director/SKILL.md) | Orchestrates shared decisions, stages and gates |
| Development | [film-brief-intake](skills/film-brief-intake/SKILL.md) | Writer interview, constraints and decision log |
| Development | [film-trend-research](skills/film-trend-research/SKILL.md) | Dated platform evidence and hypotheses |
| Development | [film-story-architecture](skills/film-story-architecture/SKILL.md) | Genre, hook, narrative form and payoff |
| Development | [film-character-continuity](skills/film-character-continuity/SKILL.md) | Stable identities, voices and reference assets |
| Development | [film-screenwriting](skills/film-screenwriting/SKILL.md) | Readable literary screenplay |
| Production | [film-art-direction](skills/film-art-direction/SKILL.md) | Visual bible, wardrobe, props and lighting |
| Production | [film-mise-en-scene](skills/film-mise-en-scene/SKILL.md) | Blocking, performance, space and staging |
| Production | [film-cinematography](skills/film-cinematography/SKILL.md) | Camera, focal intent, motion and coverage |
| Production | [film-storyboard](skills/film-storyboard/SKILL.md) | Panels, framing and keyframe dependencies |
| Post | [film-editing-rhythm](skills/film-editing-rhythm/SKILL.md) | Cut logic, timing, transitions and variants |
| Post | [film-sound-design](skills/film-sound-design/SKILL.md) | Dialogue, Foley, effects, ambience and mix |
| Post | [film-music-supervision](skills/film-music-supervision/SKILL.md) | Original score brief, timed cues and rights |
| Distribution | [film-platform-strategy](skills/film-platform-strategy/SKILL.md) | Format, safe zones, audience and variants |
| Delivery | [film-generation-handoff](skills/film-generation-handoff/SKILL.md) | Provider-aware prompts and asset routes |
| Delivery | [film-quality-gate](skills/film-quality-gate/SKILL.md) | Creative and technical readiness audit |

## Output contract

The goal is **two synchronized views of the same production**: a human-readable plan for creative review and a structured handoff for the next agent.

| Artifact | What it captures |
|---|---|
| [Writer intake](skills/film-director/assets/intake-questionnaire.md) | Author choices, delegated decisions and constraints |
| [Production plan](skills/film-director/assets/production-plan-template.md) | Screenplay, character bible, direction and editing |
| [Shot list](skills/film-director/assets/shot-list-template.csv) | IDs, timing, subjects, camera and asset dependencies |
| [Audio cue sheet](skills/film-director/assets/audio-cue-template.csv) | Timed dialogue, effects, ambience and music intentions |
| [Asset ledger](skills/film-director/assets/asset-ledger-template.csv) | Reference identity, availability, provenance and rights |
| [Production manifest](skills/film-director/assets/production-manifest.schema.json) | Machine-readable cross-referenced production contract |
| [QA receipt](skills/film-director/assets/qa-receipt-template.md) | Checks, blockers, unresolved issues and approval state |

Review the [handoff contract](skills/film-director/references/handoff-contract.md) for agent integration and [model adapter rules](skills/film-director/references/model-adapters.md) for provider-specific constraints.

## Validate a manifest

```sh
npx film-studio-kit validate path/to/manifest.json
```

From a repository checkout:

```sh
node skills/film-director/scripts/validate-manifest.mjs examples/coffee-mystery/manifest.json
npm test
```

For optional full JSON Schema checking with Python and `jsonschema` installed:

```sh
python skills/film-director/scripts/validate_manifest.py examples/coffee-mystery/manifest.json --schema
```

The Node validator checks bundled structural rules and semantic consistency; it is not a general JSON Schema engine, artistic review, legal clearance or permission to generate. If the runtime is unavailable, record validation as unrun.

## Repository structure

```text
film-studio-kit/
├── skills/
│   ├── film-director/        # Self-contained entry point
│   │   ├── SKILL.md
│   │   ├── assets/           # Schemas and templates
│   │   ├── references/       # Playbooks, adapters, 15 specialist roles
│   │   └── scripts/          # Manifest validators
│   └── film-*/              # 15 modular specialist source skills
├── bin/                     # Zero-dependency Node installer
├── examples/coffee-mystery/ # Complete fictional planning example
├── docs/                    # Platform installation guide
├── scripts/                 # Role synchronization and packaging
├── tests/                   # Positive and negative validation tests
└── assets/                  # Branding and cinematic README imagery
```

## Design principles and boundaries

- **Writer-owned:** obtain or explicitly delegate creative choices before locking them.
- **Continuity-aware:** stable character, shot and asset IDs keep planning consistent.
- **Provider-independent:** do not hard-code a mandatory video model; verify current capabilities before executing.
- **Credit-conscious:** work in stages, check assumptions and separate approval from generation.
- **Rights-conscious:** plan original or properly authorized assets and never assume a license.
- **Honest about uncertainty:** platform trends, model limits and availability change; the kit supplies a planning method, not a success guarantee.

This project does not generate or publish video, provide production-ready media assets, run a hosted studio, or require a subscription. The research reference snapshot is 2026-12-25; consult current primary documentation during real productions.

## Contributing

Contributions to genre playbooks, platform adapters, templates, examples, continuity checks and accessibility are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request.

When changing a modular specialist, synchronize the self-contained role references and run the test suite:

```sh
npm run sync-roles
npm test
```

For packaging and supported install targets, see [platform installation](docs/platform-installation.md). Keep examples fictional or properly authorized and never add private creative material without permission.

## License

[MIT](LICENSE) • Film Studio Kit is open-source and independent of the host platforms named in this documentation.

<p align="center"><strong>Plan the story. Direct every shot. Generate only what has been approved.</strong></p>
