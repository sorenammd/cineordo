# Independent maintainer review

Review baseline: main `3e01d8bd5defe5bbcdcfde6c0f5676ddb7b7ef72`, verified against GitHub with `git ls-remote origin refs/heads/main`. At the time of the independent review, work was isolated on `review/independent-audit`; no changes were pushed, published, submitted, generated or purchased. The approved review changes were subsequently integrated on main; at that point the public npm package and tagged release remained 0.3.0 under the original name. This record preserves the historical commands and artifact names.

## Assessment

A useful, thoughtfully scoped preproduction kit, especially its distinction between a literary screenplay and a shooting plan, writer authority, descriptive camera intent and generation permission. All 16 source skills and 15 bundled specialist references were read. The original mechanical tests were too permissive to justify strong readiness assurances. The patches improve deterministic checks without claiming that a validator establishes consent, artistic quality or actual provider compatibility.

## Prioritized confirmed findings and patches

| Priority | Finding and before evidence | Result after patch |
|---|---|---|
| P1 | Python installer followed `.agents` or `.agents/skills` symlinks and could install outside the selected project. Its dry run also accepted these paths. | Existing base directory required; parent symlinks and non-directories refused before copying, including dry run. Invalid programmatic targets and conflicting CLI scopes rejected. |
| P1 | Both readiness validators accepted a confirmed voice with a different timbre and accepted removal of the confirmed cast once shot character lists were emptied. | Confirmed cast and full voice compared using JSON strings within the existing schema's string decision field. Example migrated from Python dictionary text to JSON; contract documents cast order and names. Existing confirmed age/face/body checks retained. |
| P1 | Node silently ignored object-valued reference lists; invalid variant runtime, missing project ID, malformed QA and decision rows could pass. Python could raise AttributeError for malformed brief. | Both validators first check the vocabulary used by the bundled schema, return structural diagnostics, then run semantic checks. No dependency added. Unsupported schema keywords fail closed; optional independent Draft 2020-12 validation remains available. |
| P2 | ZIP builder produced five archives, omitting the native Antigravity ZIP advertised in the README and any native Claude Code plugin bundle. | Seven archives, native manifest in each expected location, one self-contained director and 15 role references. Existing versioned output refused rather than overwritten; version derived from package.json. |
| P2 | Python archive/copy routines could follow source file symlinks; Node copied source links without an explicit integrity gate. | Source symlinks refused before copying/packaging. This guards existing links, not hostile concurrent filesystem replacement. |
| P2 | No explicit source trust boundary in the skills, despite ingesting scripts, research pages and asset metadata. | All 16 skills explicitly treat such sources as data, reject embedded task/approval overrides and require active-conversation authorization. Synchronized references carry the same boundary. This is instruction hardening, not a proof against prompt injection. |
| P2 | npm file allowlist omitted README imagery and CONTRIBUTING.md. | Assets and contribution guide included in the packed artifact; media inclusion verified. |
| P3 | Studio header had no AI label; photographic storyboard could be read as exact vertical character references. Handoff used incorrect in_state/out_state field names. | Header alt text and visible AI disclosure added; approximate portrait-oriented panels and character differences clarified; actual start_state/end_state names used. No images edited or generated. |

Regression tests were run before fixes: eight Node cases failed; Python reported eight failures and one error across the expanded suite. After fixes: 41 Node tests and 27 Python tests pass.

## Creative coverage

| Skill | Review assessment |
|---|---|
| director | Self-contained reference navigation works; coherent staged interview, drafting, design, adaptation and audit. Ready is explicitly separate from generation permission. |
| brief-intake | Genre, story form, platform/placement, audience, ratio and runtime are truly required; existing answers reused, explicit delegation available. Broad intake can be burdensome for a small project, but delegated decisions avoid needless questioning. |
| character-continuity | Stable IDs, age, face, body, voice and mutable states; real-person consent and silent/no-character cases covered. Mechanical voice/cast drift fixed. |
| story-architecture | Causal beats, multiple original hook options, genre promise and payoff; no universal three-act or three-second formula. |
| screenwriting | Readable literary draft, speakable dialogue and estimated versus measured timing separated from technical planning. |
| art-direction | Specific visual bible, props, actual brand/UI assets and readability. |
| mise-en-scene | Blocking before camera, axis/eyeline, intentions and feasible physical action. |
| cinematography | Motivated coverage and descriptive lens intent; no false physical-model guarantees. |
| storyboard | Panels versus actual generated assets distinguished; no generation by implication. |
| editing-rhythm | Contiguous master timeline, separate overlap handles/audio, meaningful cutdowns. |
| sound-design | Timed independent tracks, speech priority, silence, captions, delivery-specific mix. |
| music-supervision | Original or authorized material only, composition/master scope, no protected reconstruction; rendering requires a later request and host-approved workflow. |
| platform-strategy | Destination/placement adaptation, mute legibility, safe zones and current official specs. |
| trend-research | Dated evidence, forecasts versus facts, hypotheses and no virality promises. Live trend claims require refresh. |
| generation-handoff | Route choice, reference dependencies, fallback and current capabilities; handoff cannot authorize spending. |
| quality-gate | Independent pass, explicit blockers and honest unrun checks. Full readiness still relies on reviewer evidence. |

## Verification

- `npm test`: all three test files pass.
- `node --test --test-isolation=none tests/*.test.mjs`: 41 individual tests pass (used for detailed accounting on this Node 24 host).
- `/usr/bin/python3 -m unittest discover -s tests -p 'test_*.py'`: 27 pass.
- `/usr/bin/python3 skills/film-director/scripts/validate_manifest.py examples/coffee-mystery/manifest.json --schema`: PASS with preinstalled jsonschema 4.19.2. No dependency downloaded.
- `npm pack --ignore-scripts --cache ../npm-cache --pack-destination .. --json`: local tarball built and file list inspected.
- `npm install --offline --ignore-scripts --no-audit --no-fund --cache ../npm-cache --prefix ../packed-smoke ../film-studio-kit-0.3.0.tgz`: installed only the reviewed local package.
- Packed executable installed all three targets in disposable projects at `.agents/skills/film-director` for Codex/Antigravity and `.claude/skills/film-director` for Claude Code. Each installed director's validator passed the example.
- `npm exec --offline --prefix ../packed-smoke --cache ../npm-cache -- film-studio-kit --version`: 0.3.0 through npm's executable entry point.
- `python3 scripts/package_platforms.py --out ../review-archives`: seven ZIPs built; archive tests check CRC, paths, role counts, local director links and collision protection.
- Extracted native Claude Code ZIP: `claude plugin validate <extracted-directory>` passes the plugin manifest. Repository invocation validates the marketplace manifest instead; these are different checks.
- Extracted native Antigravity ZIP: `agy plugin validate --strict <extracted-directory>` passes. Portable ChatGPT ZIP also passes Antigravity's portable loader validator with informational feature-flag/logo notes; that is not OpenAI certification.
- Repository Antigravity validation has two expected warnings: root AGENTS.md is not a plugin rule, root plugin.json is shadowed by the native manifest. No automatic project instructions were converted into user-facing plugin rules.
- New integrity tests compare every bundled role with its canonical source and check local Markdown links inside the standalone director.
- `git diff --check`: clean.

## Official documentation checked

Current sources support the documented native manifests, project paths and account-dependent imports:

- [Antigravity plugin authoring and validation](https://antigravity.google/docs/build-plugins/)
- [Antigravity skill paths](https://antigravity.google/docs/skills/)
- [OpenAI portable plugin packaging](https://developers.openai.com/plugins/build/plugins)
- [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills)
- [ChatGPT skill uploads and account restrictions](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [Claude Code plugin installation](https://code.claude.com/docs/en/plugins/install)
- [Claude skill ZIP upload](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Skills.sh CLI and telemetry](https://www.skills.sh/docs/cli)

Local package validation does not establish vendor marketplace approval, directory listing or availability for a particular account. Skills.sh is a separate third-party CLI, so this repository's zero-dependency claim does not apply to it.

## Remaining limitations

- The broad HTTP link/release/npm metadata audit was interrupted before results. Public npm artifact identity, Skills.sh listing, every release download and all craft/research URLs were not independently revalidated. Do not interpret that as proof of broken links. Local referenced director files were verified.
- No untrusted package was installed. No live Skills.sh installation, public npx download, host-account ZIP import, marketplace submission, real global-profile install, media render or paid service was attempted. Disposable local project installs were exercised; global paths were reviewed in source.
- Linux, Node 24 and Python 3.13/3.14 were available. Node 18, Windows and macOS were not run. Symlink tests require a filesystem with symlink support.
- Provider/version/capability fields remain free text. Non-empty placeholder text can pass mechanical checks even when external provider verification is unresolved. The QA reviewer must hold readiness; a future schema revision should represent dated verification evidence structurally rather than trying to recognize arbitrary prose.
- Asset locators and rights assertions are not authenticated. Unused ledger entries, character-inherited dependencies and actual creation order still need the documented independent review. A ready result is never permission to generate.
- The hero and storyboard were visually inspected as existing images: 1983×793 and 2172×724 JPEGs, about 328 KiB and 424 KiB. Existing disclosure makes the stylized 3D example versus photographic promotional art distinction clear; exact face/freckle, screen direction, prop movement and vertical framing are not demonstrated by these illustrations. No provenance-generation logs exist in the inspected files, so authorship/consent cannot be independently authenticated from appearance.
- The new voice/cast decision encoding is a documented compatibility tightening: older confirmed prose/Python-repr decisions must be recaptured as JSON strings. Open draft decisions remain drafts. Public release artifacts were not replaced.
