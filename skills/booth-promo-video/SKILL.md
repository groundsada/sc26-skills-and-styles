---
name: booth-promo-video
description: Make a silent, looping conference-booth or launch video for a technical product or stack, in HyperFrames, at 4K60, using real product screens, real numbers, recorded AI-assistant sessions and the team's animated logos. Covers the story arc, the mature dark design system with footers, capture through a redaction layer, logo animation capture with transparency, variants (event and general), and the audit loop. Use for SC-style booth loops, product promos, and any "make a video ad about our system" request.
---

# Booth promo video

This skill records how the SC26 SENSE / DMM / Integrated Operations Portal booth video was made, including every correction the owner asked for along the way. Follow it to make the next one right the first time.

Read in this order:

1. `references/story.md`: audience, arc, wording rules, what to never say.
2. `../../styles/sense-dark/STYLE.md`: the visual system (palette, type, layout, footer, motion).
3. `references/pipeline.md`: the HyperFrames project, the generator, capture, AI recordings, logos, render, audit.
4. `references/feedback-log.md`: every round of owner feedback, as rules. Re-read it before showing any cut.

## Non-negotiables

- **Audience knows nothing.** Introduce every system in one plain line before any UI appears. No insider names without a one-line definition.
- **Real numbers only, and always dated.** A count without a window ("985 transfers") reads as small. Write "985 transfers, 2.4 PB requested, September to November 2026". Never show a number that makes the team look bad (failures handed back, retry counts).
- **The whole stack, as equals.** Every component the team owns gets its own chapter of similar weight. One product must not read as the hero at the others' expense.
- **Full names on screen.** Spell product names out ("Integrated Operations Portal"), never the acronym, never "the portal".
- **No people.** No names, usernames, emails or host names in any frame. Capture only through `scripts/redact.js`, then audit frames before every render.
- **Ask before guessing.** When wording, a link, a claim or a placement is ambiguous, ask a short multiple-choice question. Do not invent facts for footers.
- **Show, do not label.** No "sped up", no "x8" badges. Cut the wait instead.

## The loop

1. Brief: lengths, aspect ratios, event or general, logos available, links. Write `BRIEF.md`.
2. Script the arc from `references/story.md`. Show it as plain sentences and get a yes.
3. Capture screens through the redaction layer; record AI sessions; capture logos.
4. Generate compositions from one Python generator (`templates/build_promo.py`). Never hand-edit `compositions/*.html`.
5. `npx hyperframes check`, then `snapshot` the changed scenes into a contact sheet and look at it.
6. Render 4K60 (`--resolution landscape-4k --fps 60 --quality delivery`). Confirm the file's duration matches the build total. A background render can silently leave the old file.
7. Pull frames from the finished render, audit, open the file for the owner, and report in prose.
8. After the 16:9 is approved, recompose 9:16 (`portrait-4k`); never squeeze.
