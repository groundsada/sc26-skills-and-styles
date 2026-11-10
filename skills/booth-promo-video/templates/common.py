# Shared bits for the scene generator.
PAL = dict(ground="#0f1216", panel="#171b21", panel2="#1f242b", line="#2b323c", ink="#eef1f5",
           muted="#b0b9c5", accent="#7ea6ff", fill="#3a66e0", fillL="#2251cc", ok="#5fd08f",
           warn="#f2b955", bad="#ff8a80", light="#f5f6f8", inkL="#0f1722", mutedL="#4a5563")

BASE_CSS = """
#root{position:absolute;inset:0;overflow:hidden;font-family:Inter,sans-serif;color:%(ink)s;background:%(ground)s}
.title{position:absolute;font-weight:800;letter-spacing:-0.028em;line-height:1.02;white-space:nowrap}
.title .w{display:inline-block;margin-right:0.24em;opacity:0}
.acc{color:%(accent)s}.ok{color:%(ok)s}.warn{color:%(warn)s}.bad{color:%(bad)s}
""" % PAL

# words(): wrap each word in a span so it can enter one at a time.
def words(text):
    out = []
    for w in text.split(" "):
        cls = "w"
        if w.startswith("*"):
            w = w[1:]; cls = "w acc"
        out.append(f'<span class="{cls}">{w}</span>')
    return "".join(out)

# JS helpers pasted into every scene.
JS_HELPERS = """
function wordsIn(tl, sel, at, gap){ gap = gap||0.07;
  tl.fromTo(sel+' .w',{opacity:0,filter:'blur(10px)'},{opacity:1,filter:'blur(0px)',duration:0.22,ease:'power3.out',stagger:gap},at); }
function wordsOut(tl, sel, at){
  tl.to(sel+' .w',{opacity:0,filter:'blur(8px)',duration:0.16,ease:'power2.in',stagger:0.03},at); }
function quad(p0,p1,p2,t){const u=1-t;return [u*u*p0[0]+2*u*t*p1[0]+t*t*p2[0], u*u*p0[1]+2*u*t*p1[1]+t*t*p2[1]];}
"""

def scene(sid, dur, css, body, js):
    return f"""<template>
<style>
{BASE_CSS}
{css}
</style>
<div id="root" data-composition-id="{sid}" data-start="0" data-duration="{dur}" data-width="1920" data-height="1080">
{body}
</div>
<script>
{JS_HELPERS}
const tl = gsap.timeline({{ paused: true }});
{js}
window.__timelines["{sid}"] = tl;
</script>
</template>
"""
