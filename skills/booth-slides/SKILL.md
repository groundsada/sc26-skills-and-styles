---
name: booth-slides
description: Make slides, decks, one-pagers or kiosk screens in the SENSE dark style used for the SC26 booth video: one dark ground, a single accent, uppercase word labels, two-line titles, quiet support text, real redacted screens in frames, and an information footer with a link on every slide. Use when asked for slides or a deck for SENSE, DMM, the Integrated Operations Portal, NRP or related booth and talk material.
---

# Booth slides

Use `../../styles/sense-dark/` (STYLE.md, tokens.css, tokens.json, slide.html). Every slide is 1920x1080 and is one of these layouts.

| Layout | Structure | Use for |
|---|---|---|
| Column and frame | Text column left, real screen in the right frame | A product feature with its screen |
| Column over wide | Label and title top-left, support top-right, wide frame below | Dense screens (dashboards, AI answers) |
| Diagram | Text column left, thin-line diagram right, one accent path | How a system works |
| Stat | Title, support, then a stat block (64 px numbers, dated line under a hairline) | Real numbers |
| Partner | Text column left, white card right with the partner logo, an affiliation logo under a hairline | Booths, partners, collaborations |
| Statement | One or two lines at 112 px, the last phrase in accent | Openers and closers |
| End card | White, the QR and text in one flex row, one logo | The call to action |

## Every slide

- A label in words (the chapter or product), never a number.
- A title of two short lines with no colour inside it.
- Support of three to four short lines at most, plain sentences.
- A footer with one true sentence on the left and the best *more information* link on the right.

## Writing

- The reader knows nothing: define each system in one line the first time it appears.
- Use full product names ("Integrated Operations Portal").
- Use real numbers with their date window, sourced from a saved file.
- No dot separators, em dashes, emojis or bullets on the slide itself.
- No people's names, usernames, emails or host names in any screenshot. Capture through the redaction layer in `../booth-promo-video/scripts/`.
- Ask the owner before stating any claim or link you cannot verify.

## Turning a slide into motion

Wrap each text line in `.ln > .li` and reveal it with the line mask. Fade frames in with a 30 px rise. Bring the footer in at 1 s. Use the generator in `../booth-promo-video/templates/` so slides and video stay one system.
