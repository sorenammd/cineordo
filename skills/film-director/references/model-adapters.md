# Model-aware prompt adapters
These are routing patterns, not guaranteed provider capabilities. Check currently available model/interface once per production for actual duration, resolution, ratios, references, first/last frame, seeds, audio and negative-prompt support, pricing/credits, retention and safety. Record URL, checked date, account availability, unsupported features and fallback. Do not choose a different provider against the writer's instruction.

## Portable shot card
```
SHOT ID: S01-01 | edit duration: 4000ms | source duration: 5000ms if supported
Purpose and beat: [why]
Reference: [actual approved asset ID], start/end continuity
Visible subject and context: [only necessary locked attributes]
Single action and progression: [start > action > end]
Camera: shot size, position, movement, focus, framing, movement endpoint
Light/set: locked look, specific differences
Audio (if supported): speaker: exact line; SFX/ambience; no copyrighted music
Post: exact text/UI/logo, color, crop, captions, mix and edit handles
Avoid: [only if provider supports negative prompt]
Fallback: [approved feasible alternative]
```
Use prose direct enough for a human crew. Distinguish target edit time and source clip time; do not promise exact model timing just because a prompt says so.

## Google Veo / Gemini Omni / Flow
Use Google's current model-specific guide. Text-to-video describes subject, motion, context, camera, and style; image-to-video emphasizes motion, preserving approved ref. If supported, use first/last frames and asset references; exact capabilities differ by product/version. Describe separate sound events and ambience; explicit speaker and line. Current Google docs recommend a colon before speech to avoid accidental typography; older guide examples use quote marks, so follow current interface behavior and test. Negative prompts only if supported. Use seeds as a consistency aid only. Route long scenes into clips, and exact typography/logos to post. Official sources in research notes.

## Runway
For image-to-video focus on what changes over time and camera motion; reference still defines appearance. Text-to-video needs visual elements as well as temporal motion. Follow current version's duration and inputs. Use concise positive directions, review initial clip and iterate one meaningful variable at a time. Last-frame continuation is a tool; compare frames/identity, do not assume a perfect seam. Keep audio in post if the chosen model does not generate it.

## Other engines / manual
No fabricated API switches. Inspect actual docs/tool capability. Map canonical fields to supported options, otherwise plan a manual post-process or ask writer. Never treat a model's output as verified rights or medically/financially factual claims. Do not automatically publish.
