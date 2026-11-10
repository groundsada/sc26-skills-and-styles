# Story and wording

## The arc that worked (SC26 cut, about 2 minutes)

| # | Scene | Length | What it does |
|---|---|---|---|
| 1 | Intro | 5.5 s | One partner logo animation, large, centred on white, wiping up into the dark ground. |
| 2 | Need | 7.5 s | A US map with real sites, arcs and moving packets, CERN placed past the east coast, the event city highlighted. Title: "Physics data moves between labs every day." |
| 3 | Gap | 5 s | Grey traffic and one accent "physics data" packet on a shared line. "Shared networks make no promises." |
| 4 | Stack | 5.6 s | "We built the stack, end to end." Three equal columns: SENSE, DMM, Integrated Operations Portal, each with a one-line role. |
| 5 | Chapter 1 | about 13 s | SENSE: a thin-line schematic (site agents, orchestrator, accent path), then the real live model screenshot with its real counts. |
| 6 | Chapter 2 | about 12 s | DMM: transfers in, sized paths out, data flows, paths released, then a dated stat block. |
| 7 | Chapter 3 | 4 beats | Integrated Operations Portal: metrics, lifecycle (highlight the state column, not a mostly-empty number column), diagnosis, then two real AI sessions. |
| 8 | Close | 5.6 s | "Guaranteed paths for science, one view, *end to end.*" Two colours: ink plus accent on the last phrase. |
| 9 | Event slides | 9 s each | Event version only: booth slides at the end, after the close and before the QR. |
| 10 | End card | 9 s | White, QR plus "Book a 30 minute demo", URL, product line, one logo animation. QR and text share one flex row so they align. |

## Variants

Build one generator with a variant switch (`python build_promo.py core|sc26`).

- **Core** must not depend on the event, except for lines the owner explicitly wants in both. In the SC26 cut, the "SC26, Chicago, live on the show floor" map marker stayed in both versions.
- **Event** adds the show-floor content. Put it where the owner asks. Here it went at the end, merged per booth rather than as a separate "they joined X" slide. Booth slides carry their booth number large, the partner logo on a white card and the affiliation (NRP) logo under a hairline.

## Wording rules learned the hard way

- Introduce the stack humbly: "We built the stack, end to end", not a giant brag reveal.
- Market the operations product as **one view with AI, metrics, diagnosis and analysis**, never "it watches it".
- No dots as separators ("SENSE · DMM · IOP"). Write a sentence: "SENSE, DMM and the Integrated Operations Portal."
- Chapter labels are words only ("SENSE", "INTEGRATED OPERATIONS PORTAL"). No "01", "02", "03".
- No em dashes and no emojis in on-screen text.
- Footers always pair one line of information with the best link for *more information*: an info page or repo, not the product's own login page.
- Claims in footers must be true and checkable. When unsure ("All three run in production"), ask the owner.
- Use the owner's numbers when they correct a public source ("more than 80 institutions"), and tell them where the public page still differs.

## AI assistant scenes

- Ask narrow, operator-grade questions about one object: "Why did rule <id> fail?" and "What is the most bandwidth I can reserve from A to B right now, and which hop limits it?" Broad fleet-wide questions hit the assistant's turn limit or time out.
- Prefer answers whose cause is external or neutral. If the honest answer blames your own component, show it but crop the frame before any "N other failures" paragraph, and tell the owner.
- Show the question typed large (input box only, zoomed so text is about 30 px), then dissolve to the real answer at about 1.45x. A higher zoom looked ugly; full-page size (about 14 px) was unreadable.
- Pan slowly from the verdict line to the next-step line. Never show model names, user menus or chat lists.
