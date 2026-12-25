# Canonical handoff contract
The manifest is the machine-readable single source of truth for locked runtime and dependencies. Human documents must use matching project, scene, shot and asset IDs. All timing is integer milliseconds in the final timeline, half-open [start,end). For picture dissolves, reserve source overlap handles and note transition; master shot timings remain a contiguous logical timeline. Audio cues may overlap each other or cross cuts. No clip/cue ends outside runtime.

### Required project fields
schema_version, project_id, version, status; brief (concept/objective/audience/platform/placement/genre/narrative_style/visual_style/tone/language/runtime_ms/aspect_ratio/content_boundaries/ending_intent/audio_policy); writer_decisions (state/log); characters (explicitly [] when none), assets, beats, scenes, shots, audio_cues, variants, qa. Each character has stable ID and face, age, body, voice, identity and reference/rights status.
### Shots
Every shot references an existing scene and beat; shot timeline covers the full master, ordered and contiguous. Required camera fields are descriptive intentions. character_ids/reference_ids resolve against registries. start_state/end_state make continuity review explicit. route is planned production approach, clip_duration_ms at least edit duration for generated footage; exact provider and maximum duration verified when provider chosen. Prompts include observable action, not fictional asset paths.
### Assets
Status: existing, planned, blocked; rights: original, cleared, pending, prohibited. Existing requires actual path/locator and provenance; validator checks presence of locator, not real external existence. Clear assets only after actual permission evidence; creative planning may use planned originals but cannot fake them. In ready state a referenced planned asset may be allowed if entry has an approved feasible creation plan, original/cleared status, and explicit pre-generation dependency order. Prohibited/pending assets block use.
### Review
Mechanical validation detects duplicate IDs, missing references, temporal gaps/overlaps, invalid cue bounds, missing decisions and ready-state hard blockers. It cannot verify factual claims, consent, real file existence, aesthetic quality, actual rendering or platform compliance. Human/agent review remains required.
### Status
- draft: exploration; assumptions may be labeled.
- needs_writer_input: unresolved creative inputs, rights or other blockers.
- ready_for_generation: writer has approved/delegated critical choices, QA passed, dependencies intentionally scheduled, no hard blockers. This is never authorization to generate or publish.

### Structured decisions in schema 1.0.0
Decision values remain strings. For the `characters` decision, encode a JSON array of `{ "id": "CHAR-01", "name": "Mira" }` objects in cast order (`[]` for no characters). For `CHAR-01.voice`, encode the complete voice object as a JSON string, not a Python dictionary representation. Confirmed values must match the current cast and voice; changing them requires a new writer decision. `runtime_ms` uses a decimal string. Delegation records authority to choose within the writer's scope, not external generation permission.
The dependency-free validators check the vocabulary used by the bundled schema plus semantic rules. They are not general JSON Schema implementations; unsupported schema keywords fail closed. Use Python `--schema` with an already installed `jsonschema` for independent Draft 2020-12 checking. Neither validator verifies approval authenticity, provider claims, consent evidence or external files.
