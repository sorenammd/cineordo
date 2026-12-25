# Film Studio Kit 
**A portable, genre-aware AI film preproduction studio for screenwriters and video-generation agents.**

Film Studio Kit turns a writer's brief into a creative and technical handoff, without collapsing literature, directing and AI prompting into one oversized prompt.

## Install

```sh
npx skills add sorenammd/film-studio-kit --skill film-director
```

No Python or third-party runtime dependency is required. The Node.js CLI is published on [npm](https://www.npmjs.com/package/film-studio-kit). Install with `npx film-studio-kit install codex`, `npx film-studio-kit install antigravity`, or `npx film-studio-kit install claude-code`. The pinned GitHub release tarball also works:

```sh
npx --yes --package=https://github.com/sorenammd/film-studio-kit/releases/download/v0.3.0/film-studio-kit-0.3.0.tgz film-studio-kit install codex
```

## Platform support

| Platform | Release package |
|---|---|
| Claude chat | Standalone skill ZIP |
| Claude Code | Native marketplace plugin or npm/npx installer |
| Antigravity / Codex | Native Antigravity plugin, Skills.sh or npm/npx workspace installer |
| ChatGPT | Standalone skill ZIP or portable plugin ZIP, when supported |

See the [installation guide](docs/platform-installation.md) and [Releases](https://github.com/sorenammd/film-studio-kit/releases).

## Workflow
**Writer intake → story / genre / platform → character bible → screenplay → direction & design → shot list / storyboard → edit / sound / music → generator adapters → QA → generation-ready handoff.**

The kit asks the **screenwriter** to make or explicitly delegate important choices. It supports drama, horror, comedy, thriller, romance, documentary, tutorials, ads, product demos and hybrids. It is not a video generator or publishing bot. The plan is a contract, not permission to spend credits.

## Use
1. Extract the archive. Keep `skills/` together (specialists link to shared assets in `film-director`).
2. Install the self-contained skill for your platform: see [Claude, Antigravity, ChatGPT and Codex installation](docs/platform-installation.md). For advanced modular local use, keep the original 16 skill folders together.
3. Tell the agent: **“Use film-director. Interview me as the screenwriter first. Develop my concept into a locked screenplay, character bible, shooting script, audio plan, and validated production manifest; do not generate video yet.”**
4. Review the writer decisions. Provide or explicitly delegate each required field. The agent must not quietly make character face, age, voice, genre or platform choices permanent.
5. Review the resulting creative and technical plan. Hand the manifest, approved assets, prompts and QA receipt to your chosen generation agent. Separately authorize actual generation.

## Skills
| Role | Responsibility |
|---|---|
| film-director | Orchestrates shared decisions and gates |
| film-brief-intake | Writer interview, constraints and decision log |
| film-trend-research | Dated platform evidence and hypothesis testing |
| film-story-architecture | Genre, narrative form, hook, causality and payoff |
| film-character-continuity | Character identities, faces, age, voices, references |
| film-screenwriting | Readable literary screenplay |
| film-art-direction | Visual bible, art, wardrobe, props, lighting |
| film-mise-en-scene | Blocking, performance, space and staging |
| film-cinematography | Camera, focal intent, movement, coverage |
| film-storyboard | Panels and keyframe dependencies |
| film-editing-rhythm | Cut logic, timing, transitions and variants |
| film-sound-design | Dialogue, Foley, SFX, ambience, silence and mix |
| film-music-supervision | Original score brief, timed music cues and rights |
| film-platform-strategy | Distribution context, safe zones and variants |
| film-generation-handoff | Provider-aware shot prompts and asset routes |
| film-quality-gate | Creative and technical readiness audit |

## Files and validation
- `skills/film-director/assets/`: writer intake (Markdown + JSON), narrative/production and QA templates, shot/cue/asset CSVs, JSON schema.
- `skills/film-director/references/`: research evidence, genre/format playbook, model adapter rules, handoff contract.
- `examples/coffee-mystery/`: fictional 15-second example (plan, manifest, shot list, sound cues and QA).
- `skills/film-director/scripts/validate-manifest.mjs`: zero-dependency Node.js semantic validator; optional Python full-schema validation via installed `jsonschema`.
- `tests/test_manifest.py`: positive/negative behavioral checks.
Run:
```sh
node skills/film-director/scripts/validate-manifest.mjs examples/coffee-mystery/manifest.json
npm test
# Optional if jsonschema is installed:
python skills/film-director/scripts/validate_manifest.py examples/coffee-mystery/manifest.json --schema
```
Research reference snapshot: 2026-12-25. Verify changing platform and model policies when planning a real production. Creative choices remain author-owned; validation is not cinematic quality assurance or legal clearance. Released under the MIT license. No media generation, subscriptions or external service are required for the preproduction kit.

Native Claude Code plugin (recent versions):

```text
/plugin install film-studio-kit --marketplace sorenammd/film-studio-kit
```

Native Antigravity plugin:

```sh
agy plugin install https://github.com/sorenammd/film-studio-kit
```

## Distribution maintenance

Generate the self-contained reference roles after editing modular skills:
`npm run sync-roles`. The `skills/film-director` directory is itself a
complete, portable skill. The optional Python scripts from v0.2.0 are kept
for backward compatibility only; normal installation uses the Node CLI or
native platform import. See the installation guide for the current
registry and Marketplace status.
