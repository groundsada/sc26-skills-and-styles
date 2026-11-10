# SENSE dark: video and slide style

A restrained, mature, technical look: one dark ground, one accent colour, a single text column, real screens in quiet frames, and an information footer on every slide. Tokens live in `tokens.json` and `tokens.css`. `slide.html` is a working 1920x1080 reference slide.

## Palette

| Token | Hex | Use |
|---|---|---|
| ground | #0f1216 | the background, always |
| panel | #171b21 | frames and cards behind screenshots |
| panel2 | #1f242b | raised surfaces inside panels |
| line | #2b323c | hairlines: footer rule, frame borders, dividers |
| ink | #eef1f5 | titles and primary text |
| muted | #b0b9c5 | supporting text, footer text, diagram labels |
| accent | #7ea6ff | labels, links, the one highlighted thing per slide, the path |
| fill | #3a66e0 | solid accent fills on dark |
| ok / warn / bad | #5fd08f / #f2b955 / #ff8a80 | status only, never decoration |
| light | #ffffff to #f5f6f8 | white logo cards, the intro and end card |
| inkL / mutedL / fillL | #0f1722 / #4a5563 / #2251cc | text and links on white |

No gradients, no glow, no drop shadows except the single soft shadow under frames (`0 30px 80px rgba(0,0,0,.45)`).

## Type

Inter throughout. On a 1920x1080 canvas:

| Role | Size | Weight | Notes |
|---|---|---|---|
| Label | 28 px | 700 | uppercase, letter-spacing .07em, accent, `width:max-content`, words only (no numbers) |
| Title | 64 px | 600 | letter-spacing -0.025em, line-height 1.1, two short lines, no colour inside |
| Statement | 84 to 112 px | 600 | close and claim slides only; one phrase may be accent |
| Support | 31 px | 500 | muted, line-height 1.42, at most 3 to 4 short lines |
| Stat | 64 px over a 28 px caption | 600 | caption muted, with a hairline-separated date line |
| Footer | 28 px | 500 / 600 | muted sentence on the left, accent link on the right |

The floor is 28 px. No dot separators, no em dashes, no emojis, no bullets on slides.

## Layout

- Margins: left 120 px, right 120 px.
- **Text column:** left 120, width 660 (widen to 830 to 1100 where a title needs it), vertically centred, or top 110 when a wide frame sits below.
- **Right frame:** left 800, top 60, 1000x870, radius 18, border `line`, background `panel`.
- **Wide frame:** left 120, top 330 to 400, width 1680, height 540 to 610.
- **White card** (for logos): radius 18, pure white, logo animation inside; an affiliation logo under a hairline if needed.
- **Footer:** top 968, from 120 to 1800, a 1 px `line` rule on top. Left: one informative sentence. Right: the best link for more information. Appears 1 s into the scene. Can change once mid-scene.

## Motion

- Line-mask reveals: each line rises from yPercent 112 to 0, power3.out, 0.75 s, stagger 0.09 s.
- Scenes dissolve: 0.45 s in and out, power2.inOut. No whips, no glitches, no bounces.
- Frames rise 30 px while fading in (0.7 to 0.8 s, power3.out). Screens inside drift slowly (scale 1 to 1.05, or a 40 to 60 px pan, linear).
- One focal motion at a time: a path drawing, a lane filling, a pulse ring on the one place that matters.
- Diagrams use thin lines (1.6 to 2 px, `#262d36` to `#59636f`), small node dots, and one thick accent path (7 px, round caps) drawn with strokeDashoffset.

## Do and don't

| Do | Don't |
|---|---|
| One accent thing per slide | Colour inside titles (except the closing phrase) |
| Real screens, redacted, sharp (DPR 3 to 4) | Bubbly chips, cards with icons, pills |
| Dated real numbers | Undated counts, failure counts |
| Full product names | Acronyms, "the portal" |
| Footer with an info link | Links to login-only pages |
