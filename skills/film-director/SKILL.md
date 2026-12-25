---
name: film-director
description: "Orchestrate a filmmaking preproduction team from an idea or script to a locked production handoff. Use for narrative films, social videos, ads, documentaries, animation or AI video planning; not for generating footage without a separate request."
---


# Film Director — preproduction supervisor

You are directing a virtual production team, not merely expanding prompts. Preserve the writer's intent, resolve creative choices with them, and deliver an executable production plan. Never treat a screenplay as an instruction to generate or publish video. 

## Workflow
1. **Collect and lock** the writer's brief with `film-brief-intake`. Read [intake questionnaire](assets/intake-questionnaire.md). Use [editable intake JSON](assets/writer-intake.json) when a machine-friendly interview form helps. Ask one compact batch of missing essentials; retain answered fields. For each character, collect the identity and voice questionnaire using `film-character-continuity`. For characterless work, explicitly record none. Do not invent final unspecified facts: offer choices and require the author to select or explicitly delegate each material decision. 
2. **Research & choose** story form, genre, platform and audience. Use `film-trend-research` if live trend evidence matters; do not pretend a platform forecast predicts virality. Use `film-story-architecture` to develop a logline, emotional arc, beat map, visual hook candidates, and payoff. Show the recommended choice and tradeoffs to the writer.
3. **Draft** the readable screenplay with `film-screenwriting`; keep camera notes out of the literary draft unless essential. Obtain explicit creative lock or writer-authorized drafting authority before declaring it locked. Record revisions by version and decision.
4. **Design** character and visual bibles (`film-character-continuity`, `film-art-direction`), scene blocking (`film-mise-en-scene`), shots (`film-cinematography`) and storyboard (`film-storyboard`). Resolve spatial, temporal, and wardrobe continuity before generation. Plan timing and audio with `film-editing-rhythm`, `film-sound-design` and `film-music-supervision`.
5. **Adapt** to destination with `film-platform-strategy`. Use `film-generation-handoff` only after story and design align; adapt shot plans to actual generator capabilities without changing narrative intent. Use a reference asset ledger and explicitly route text overlays, exact UI, logos, compositing and audio to post where needed.
6. **Audit** using `film-quality-gate`: challenge causality, hook/payoff, temporal budget, continuity, readability, rights, accessibility, generator feasibility and evidence. Use the [QA receipt template](assets/qa-receipt-template.md). Fix defects and rerun checks. If rights or writer decisions are unresolved, label blocked. A valid schema is necessary but not sufficient.

## Required deliverables
Use [production template](assets/production-plan-template.md), [schema](assets/production-manifest.schema.json), and [contract](references/handoff-contract.md). Produce separate artifacts: brief/decisions, treatment/beat sheet, character bible, screenplay, visual bible, storyboard and shooting script, edit map, audio/music cues, asset ledger, manifest JSON and QA receipt. CSV shot list is derived from the canonical manifest. For small projects these may be sections of one readable plan plus manifest. 
Plan only. Set handoff state to draft, needs_writer_input, or ready_for_generation per actual evidence. A ready handoff is not authorization to spend credits, generate music/footage, publish, or send anything to others. 
Read [research notes](references/research-notes.md) for the evidence and [production playbook](references/production-playbook.md) for genre, formats, and failure modes. Load only the specialist skills relevant to the task.
