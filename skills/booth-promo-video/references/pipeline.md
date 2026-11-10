# Pipeline

## Project

```
npx hyperframes init <dir>            # pins hyperframes@<version> in package.json
<dir>/BRIEF.md                         # workflow: general-video, flow: automation
<dir>/build/build_promo.py             # the only source of truth for scenes (copy from templates/)
<dir>/build/common.py                  # PAL palette dict
<dir>/assets/capture/*.png             # redacted screens at DPR 4 (7680x4320)
<dir>/assets/ai/*                      # typing clips (mp4) and tall answer stills (png)
<dir>/assets/logos/<name>.webm|.png    # transparent VP9 logo animation + final-frame plate
<dir>/assets/data/*                    # the real numbers, saved with a date in the filename
<dir>/renders/                         # final mp4s
```

Run `python3 build/build_promo.py <variant>`. It deletes and rewrites `compositions/*.html` and `index.html`, and prints the per-scene timing and the total.

## HyperFrames rules that bit us

- Every scene is a `<template>` with a paused GSAP timeline registered in `window.__timelines[id]`.
- Media needs `class="clip"`, `data-start`, `data-duration` and a `data-track-index`. Logo clips use `data-playback-rate`.
- Never put a CSS `transform` on an element GSAP animates (lint `gsap_css_transform_conflict`). Use `tl.set` for initial states.
- Text reveals use a line mask: `.ln{overflow:hidden}` around `.li{display:inline-block}`, then tween yPercent 112 to 0. A mask clips anything wider than its column, so widen the column (`col(..., width=830)`) rather than letting titles cut off.
- `width:max-content` on labels so long labels ("INTEGRATED OPERATIONS PORTAL") never clip.
- The type floor is 28 px at 1920x1080.
- Author at 1920x1080 and render with `--resolution landscape-4k` (DPR 2). Captures at DPR 3 to 4 stay sharp after zooms.

## Capturing a signed-in app

1. If the ingress is down, `kubectl port-forward pod/<pod> 18080:8080`, then run `scripts/hostproxy.py` (Host rewrite, Secure stripped).
2. The owner signs in once at `http://127.0.0.1:18081/login` in their own browser. The proxy writes `session.cookie` (0600). Never print it.
3. Scrape the names to hide (owner and contact columns) into `people.json` (0600, gitignored).
4. `APP_HOST=... COOKIE_NAME=... PROXY=http://127.0.0.1:18081 node scripts/capture.js 4 "/summary=summary@4x" ...`
5. Delete any capture taken before redaction existed. Audit every still before using it.

## Recording AI sessions

```
node scripts/record_ask.js capacity "What is the most bandwidth I can reserve from X to Y right now, and which hop limits it?" 3
python3 scripts/typeclip.py capacity assets/ai/capacity-type.mp4     # input box only, typing at about 14 chars/s
node scripts/tallq.js capacity "most bandwidth" "Why it failed" "Next step"   # tall still + paragraph y offsets
```

- Each recording leaves a chat in the owner's history. Tell them, and stop retrying after a few failures.
- Check `answer.txt` for truncation (answers that end mid-sentence) and for names before using a session.
- The redaction layer hides the chat list. Match chats by `textContent`, not `innerText`.

## Logo animations

The owner's logos are HTML5 animations with a `window.__seek(t)` API, one act every 9 s.

```
LOGO_HTML=/abs/path/index.html node scripts/logoframes.js     # edit the act list first
python3 scripts/alphalogo.py nrp caltech                       # crop (logocrop.json) + un-multiply to RGBA
ffmpeg -framerate 60 -i lfa/<n>/f%04d.png -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 0 -crf 16 -row-mt 1 -auto-alt-ref 0 <n>.webm
```

Then trim the last frame to a plate PNG and record its box ratios in `PLATE` (in 540x360 units). `logo_box()` plays the webm and holds the plate.

- Plain H.264 logos on white show grey boxes (video white decodes at about 253). Transparent VP9 fixes that.
- Compute the crop from the alpha bounding box across several frames, since rings and particles extend past the final mark. Clamp it to the stage.

## Render and verify

```
npx hyperframes check --json
npx hyperframes snapshot --at 10.5,40,76 -o snaps/      # then build a contact sheet and look at it
npx hyperframes render --resolution landscape-4k --fps 60 --quality delivery -o renders/<name>.mp4
ffprobe -v error -show_entries format=duration -of compact renders/<name>.mp4   # must equal the build total
```

- Pull 6 to 12 frames from the *rendered* file (ffmpeg `-ss`) into a contact sheet and audit them. Snapshots can differ from the render.
- If ffmpeg dies mid-encode, the CLI falls back to encoding after capture. Accept the result only if the duration checks out.
- Open only the file the owner should look at. Opening two variants at once caused a "the SC26 slides are missing" mix-up.
