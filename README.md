# sc26-skills-and-styles

Skills and styles for making booth videos, promos and slides like the SC26 SENSE / DMM / Integrated Operations Portal video. The repo is written as a guide for Claude: point Claude at it, or install the skills, and ask for a new video or deck.

## Contents

| Path | What it is |
|---|---|
| `skills/booth-promo-video/` | Skill: silent 4K60 booth or launch video in HyperFrames: story arc, pipeline, scripts, generator template, feedback rules |
| `skills/booth-slides/` | Skill: slides and decks in the same system |
| `styles/sense-dark/` | The visual system: STYLE.md, tokens.json, tokens.css, a reference slide |

## Install for Claude Code

```
git clone git@github.com:groundsada/sc26-skills-and-styles.git
ln -s "$PWD/sc26-skills-and-styles/skills/booth-promo-video" ~/.claude/skills/booth-promo-video
ln -s "$PWD/sc26-skills-and-styles/skills/booth-slides" ~/.claude/skills/booth-slides
```

The video skill builds on the HyperFrames skills (`npx hyperframes skills update general-video`).

## Requirements

Node with `playwright-core` and system Chrome, Python 3 with Pillow and numpy, ffmpeg with libvpx-vp9 and libx264, and `npx hyperframes`.

## Never commit

`session.cookie`, `people.json`, raw captures taken before redaction, and recorded chats. `.gitignore` covers the common names.
