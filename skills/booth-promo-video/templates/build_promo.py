# Booth promo generator (the SC26 SENSE / DMM / Integrated Operations Portal video), kept as a working example.
# Run from the project root: python3 build/build_promo.py core|sc26  (writes index.html and compositions/*.html).
# Copy it, then replace scenes, assets and numbers. Helpers: col() text column, shot() framed capture,
# logo_box() transparent logo animation plus plate, scene() template with footers, ai() typed question then answer, floor() partner slide.
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import PAL

VARIANT = sys.argv[1] if len(sys.argv) > 1 else "core"   # core | sc26
SC26 = VARIANT == "sc26"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = json.load(open(os.path.join(ROOT, "assets/data/usmap.json")))
S = M["sites"]

# ---------------------------------------------------------------- design system
CSS = f"""
#root{{position:absolute;inset:0;overflow:hidden;font-family:Inter,sans-serif;color:{PAL['ink']};background:{PAL['ground']}}}
.col{{position:absolute;left:120px;width:660px}}
.lab{{width:max-content;font-size:28px;font-weight:700;letter-spacing:.07em;color:{PAL['accent']};margin-bottom:26px}}
.ttl{{font-size:64px;font-weight:600;letter-spacing:-0.025em;line-height:1.1}}
.sup{{margin-top:28px;font-size:31px;font-weight:500;color:{PAL['muted']};line-height:1.42}}
.ln{{display:block;overflow:hidden;padding-bottom:.08em;margin-bottom:-.08em}}
.li{{display:inline-block;white-space:nowrap}}
.frame{{position:absolute;left:800px;top:60px;width:1000px;height:870px;border-radius:18px;overflow:hidden;border:1px solid #2b323c;background:{PAL['panel']};box-shadow:0 30px 80px rgba(0,0,0,.45)}}
.wide{{position:absolute;left:120px;top:400px;width:1680px;border-radius:18px;overflow:hidden;border:1px solid #2b323c;background:{PAL['panel']};box-shadow:0 30px 80px rgba(0,0,0,.45)}}
.shot{{position:absolute;left:0;top:0;transform-origin:0 0}}
.ft{{position:absolute;left:120px;right:120px;top:968px;height:72px;border-top:1px solid #2b323c;display:flex;align-items:flex-end;justify-content:space-between;font-size:28px;font-weight:500;color:{PAL['muted']};opacity:0}}
.ft b{{font-weight:600;color:{PAL['accent']}}}
"""

JS = """
function linesIn(tl, sel, at, gap){ tl.fromTo(sel+' .li',{yPercent:112},{yPercent:0,duration:0.75,ease:'power3.out',stagger:gap||0.09},at); }
function fadeIn(tl, sel, at, d){ tl.fromTo(sel,{opacity:0},{opacity:1,duration:d||0.6,ease:'power2.out'},at); }
function sceneOut(tl, sel, at){ tl.to(sel,{opacity:0,duration:0.45,ease:'power2.inOut'},at); }
function sceneIn(tl, sel){ tl.fromTo(sel,{opacity:0},{opacity:1,duration:0.45,ease:'power2.inOut'},0); }
"""

def lines(text_lines, cls):
    return f'<div class="{cls}">' + "".join(f'<span class="ln"><span class="li">{t}</span></span>' for t in text_lines) + "</div>"

def col(cid, label, title, support=(), top=None, extra="", hold=False, width=None):
    pos = f"top:{top}px" if top is not None else "top:50%;transform:translateY(-50%)"
    if width: pos += f";width:{width}px"
    body = f'<div class="lab ln"><span class="li">{label}</span></div>' if label else ""
    body += lines(title, "ttl") + (lines(support, "sup") if support else "") + extra
    return f'<div class="col" id="{cid}" style="{pos}"' + (' data-hold="true"' if hold else '') + f'>{body}</div>'

def scene(sid, dur, css, body, js, foot=()):
    fh = "".join(f'<div class="ft" id="{sid}-ft{i}"><span>{t}</span><b>{l}</b></div>' for i, (_, t, l) in enumerate(foot))
    fj = "".join(f"tl.fromTo('#{sid}-ft{i}',{{opacity:0}},{{opacity:1,duration:0.6,ease:'power2.out'}},{a});" + (f"tl.to('#{sid}-ft{i}',{{opacity:0,duration:0.4}},{foot[i+1][0]-0.4});" if i + 1 < len(foot) else "") for i, (a, _, _) in enumerate(foot))
    return f"""<template>
<style>
{CSS}
{css}
</style>
<div id="root" data-composition-id="{sid}" data-start="0" data-duration="{dur}" data-width="1920" data-height="1080">
<div id="{sid}-w" style="position:absolute;inset:0">
{body}
{fh}
</div>
</div>
<script>
{JS}
const tl = gsap.timeline({{ paused: true }});
{js}
{fj}
window.__timelines["{sid}"] = tl;
</script>
</template>
"""

def shot(src, w_css, x_css, y_css, scale):
    """An <img> of a 1920x1080 capture placed so capture point (x_css, y_css) sits at the frame's top-left."""
    return (f'<img class="shot" src="{src}" style="width:{1920*scale:.0f}px;height:{1080*scale:.0f}px;'
            f'left:{-x_css*scale:.0f}px;top:{-y_css*scale:.0f}px">')

scenes = []

# ---------------------------------------------------------------- 1. intro: ESnet and SCinet
PLATE = {"esnet": (62.4, 123.9, 415.4, 112.4), "scinet": (62.4, 121.0, 415.5, 118.0), "nrp": (58.3, 144.0, 425.3, 73.7), "caltech": (144.7, 55.3, 251.0, 250.0)}
def logo_box(lid, name, left, top, w, start, rate, total):
    k = w / 540.0; h = w * 2 / 3
    l, t, pw, ph = (v * k for v in PLATE[name])
    vd = round(5.0 / rate, 2)
    return (f'<div style="position:absolute;overflow:hidden;left:{left}px;top:{top}px;width:{w}px;height:{h:.0f}px">'
            f'<video id="{lid}-v" class="clip" src="assets/logos/{name}.webm" muted playsinline data-start="{start}" data-duration="{vd}" data-playback-rate="{rate}" data-track-index="2" style="position:absolute;left:0;top:0;width:{w}px;height:{h:.0f}px"></video>'
            f'<img id="{lid}-p" class="clip" src="assets/logos/{name}.png" data-start="{start + vd - 0.05:.2f}" data-duration="{total - start - vd + 0.05:.2f}" data-track-index="3" style="position:absolute;left:{l:.1f}px;top:{t:.1f}px;width:{pw:.1f}px;height:{ph:.1f}px"></div>')

scenes.append(("intro", 5.5, scene("intro", 5.5, """
#intro-bg{position:absolute;inset:0;background:#ffffff}
""", f"""<div id="intro-bg">
{logo_box("in-es", "esnet", 360, 140, 1200, 0.2, 1.35, 5.5)}
</div>""", """
tl.fromTo('#intro-bg',{clipPath:'inset(0 0 0% 0)'},{clipPath:'inset(0 0 100% 0)',duration:0.6,ease:'power3.inOut'},4.9);
""")))

# ---------------------------------------------------------------- 2. the need: the map
FN = (S["FNAL"]["x"], S["FNAL"]["y"]); CT = (S["Caltech"]["x"], S["Caltech"]["y"])
SD = (S["UCSD"]["x"], S["UCSD"]["y"]); NE = (S["Nebraska"]["x"], S["Nebraska"]["y"])
def arc(a, b, lift):
    return [list(a), [(a[0]+b[0])/2, (a[1]+b[1])/2 - lift], list(b)]
CH = (FN[0] + 34, FN[1] + 8)      # SC26, Chicago: nudged off Fermilab so both read
CE = (1872, 560)                  # CERN, Geneva: placed past the east coast, not to scale
ARCS = [arc(CE, FN, 170), arc(FN, SD, 260), arc(CH, CT, 330), arc(NE, SD, 150), arc(FN, NE, 70), arc(CE, CH, 110)]
NA = len(ARCS)
sites = [(FN, "Fermilab", -1), (CT, "Caltech", -1), (SD, "San Diego", -1), (NE, "Nebraska", 1)]
dots = "".join(f'<circle cx="{p[0]}" cy="{p[1]}" r="8" fill="{PAL["accent"]}"/><text x="{p[0]+20*s}" y="{p[1]+9}" text-anchor="{"start" if s>0 else "end"}" class="ml">{n}</text>' for p, n, s in sites)
dots += f'<circle cx="{CE[0]}" cy="{CE[1]}" r="8" fill="{PAL["accent"]}"/><text x="{CE[0]+8}" y="{CE[1]+52}" text-anchor="end" class="ml">CERN, Geneva</text>'
dots += (f'<circle class="ring" cx="{CH[0]}" cy="{CH[1]}" r="12"/><circle class="ring" cx="{CH[0]}" cy="{CH[1]}" r="12"/>'
         f'<circle cx="{CH[0]}" cy="{CH[1]}" r="12" fill="{PAL["ink"]}" stroke="{PAL["accent"]}" stroke-width="4"/>'
         f'<g id="nd-sc"><text x="{CH[0]+30}" y="{CH[1]+42}" class="sc1">SC26, Chicago</text><text x="{CH[0]+30}" y="{CH[1]+80}" class="sc2">Live on the show floor</text></g>')
arcp = "".join(f'<path class="arc" d="M{a[0][0]},{a[0][1]} Q{a[1][0]},{a[1][1]} {a[2][0]},{a[2][1]}" pathLength="1"/>' for a in ARCS)
pk = "".join(f'<rect id="nd-pk{i}" x="-8" y="-4" width="16" height="8" rx="2" fill="{PAL["ink"]}" opacity="0"/>' for i in range(NA * 2))
scenes.append(("need", 7.5, scene("need", 7.5, f"""
#need-map{{position:absolute;inset:0;transform-origin:960px 500px}}
#need-map svg{{position:absolute;inset:0}}
.nat{{fill:{PAL['panel']};stroke:#38414d;stroke-width:1.4}} .sts{{fill:none;stroke:#252c35;stroke-width:1}}
.arc{{fill:none;stroke:{PAL['accent']};stroke-width:2.2;stroke-dasharray:1 1;stroke-dashoffset:1;opacity:.8}}
.ml{{font:500 28px Inter,sans-serif;fill:{PAL['muted']}}}
.ring{{fill:none;stroke:{PAL['accent']};stroke-width:3}}
.sc1{{font:700 34px Inter,sans-serif;fill:{PAL['ink']}}} .sc2{{font:600 28px Inter,sans-serif;fill:{PAL['accent']}}}
""", f"""<div id="need-map"><svg viewBox="0 0 1920 1080" width="1920" height="1080" style="transform:translate(-30px,-60px)">
<path class="nat" d="{M['nation']}"/><path class="sts" d="{M['states']}"/>{arcp}{pk}{dots}</svg></div>
{col("need-c", "", ["Physics data moves between", "labs every day."], top=770, width=1100)}""", f"""
const ARCS={json.dumps(ARCS)};
tl.fromTo('#need-map',{{scale:1.04}},{{scale:1,duration:7.5,ease:'none'}},0);
tl.fromTo('#need-w .arc',{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:1.1,ease:'power2.inOut',stagger:0.15}},0.3);
tl.fromTo('#nd-sc',{{opacity:0,x:-12}},{{opacity:1,x:0,duration:0.6,ease:'power3.out'}},1.0);
document.querySelectorAll('#need-w .ring').forEach((r,k)=>{{tl.fromTo(r,{{attr:{{r:12}},opacity:0.9}},{{attr:{{r:52}},opacity:0,duration:1.6,ease:'power1.out',repeat:3}},0.6+k*0.8);}});
for(let i=0;i<{NA * 2};i++){{const a=ARCS[i%{NA}];const o={{t:0}};const el='#nd-pk'+i;
  tl.to(o,{{t:1,duration:1.8,ease:'power1.inOut',onUpdate:()=>{{const u=1-o.t;const x=u*u*a[0][0]+2*u*o.t*a[1][0]+o.t*o.t*a[2][0];const y=u*u*a[0][1]+2*u*o.t*a[1][1]+o.t*o.t*a[2][1];gsap.set(el,{{x:x,y:y,opacity:o.t<0.05||o.t>0.95?0:1}});}}}},1.2+(i%{NA})*0.2+Math.floor(i/{NA})*2.2);}}
linesIn(tl,'#need-c',0.9);
sceneOut(tl,'#need-w',7.05);
""", foot=[(1.4, "Rucio decides which data goes where for CMS and other experiments", "rucio.cern.ch")])))

# ---------------------------------------------------------------- 3. the gap: a shared line
import random
rnd = random.Random(7)
traffic = []
for i in range(26):
    w = rnd.choice([40, 60, 90, 120, 160]); spd = rnd.uniform(3.2, 6.5); off = rnd.uniform(-4.5, 0)
    traffic.append((w, spd, off))
tr_html = "".join(f'<div class="tp" id="gp-{i}" style="width:{w}px"></div>' for i, (w, _, _) in enumerate(traffic))
scenes.append(("gap", 5.0, scene("gap", 5.0, f"""
#gap-line{{position:absolute;left:0;right:0;top:640px;height:2px;background:#2b323c}}
.tp{{position:absolute;top:620px;height:40px;border-radius:6px;background:#3a4350}}
#gap-sci{{position:absolute;top:612px;width:240px;height:56px;border-radius:8px;background:{PAL['accent']};color:{PAL['ground']};font-size:28px;font-weight:700;display:flex;align-items:center;justify-content:center}}
""", f"""<div id="gap-line"></div>{tr_html}<div id="gap-sci">physics data</div>
{col("gap-c", "", ["Shared networks make", "no promises."], ["A big transfer competes with", "everything else on the line."], top=150, width=1100)}""", f"""
sceneIn(tl,'#gap-w');
const TR={json.dumps(traffic)};
TR.forEach((t,i)=>{{const [w,spd,off]=t; const dist=2100+w; const dur=dist/(spd*120);
  tl.fromTo('#gp-'+i,{{x:-w+(off*-spd*120)%dist}},{{x:'+='+(spd*120*5.0),duration:5.0,ease:'none'}},0);}});
tl.fromTo('#gap-sci',{{x:-240}},{{x:1100,duration:5.0,ease:'power2.out'}},0);
linesIn(tl,'#gap-c',0.3);
sceneOut(tl,'#gap-w',4.55);
""", foot=[(0.9, "ESnet is the U.S. Department of Energy's network for science", "es.net")])))

# ---------------------------------------------------------------- 4. the stack, named
STACK = [(["SENSE"], ["Guaranteed paths", "across networks"]), (["DMM"], ["One path for", "each transfer"]), (["Integrated", "Operations Portal"], ["One view of", "all of it"])]
cols = "".join(f'<div class="sk" id="sk{i}" style="left:{120 + i*580}px">{lines(n, "skl")}<div class="skr"></div>{lines(d, "skd")}</div>' for i, (n, d) in enumerate(STACK))
scenes.append(("stack", 5.6, scene("stack", 5.6, f"""
.sk{{position:absolute;top:470px;width:500px}}
.skl{{height:136px;display:flex;flex-direction:column;justify-content:flex-end;font-size:58px;font-weight:700;letter-spacing:-0.025em;line-height:1.08}}
.skr{{height:3px;background:{PAL['accent']};margin:22px 0 24px;transform-origin:left center}}
.skd{{font-size:36px;font-weight:500;color:{PAL['muted']};line-height:1.3}}
""", f"""{col("stack-c", "", ["We built the stack, end to end."], top=250, width=1400)}{cols}""", """
sceneIn(tl,'#stack-w');
linesIn(tl,'#stack-c',0.2);
[0,1,2].forEach(i=>{const at=0.9+i*0.35;
  tl.fromTo('#sk'+i+' .skl .li',{yPercent:112},{yPercent:0,duration:0.75,ease:'power3.out'},at);
  tl.fromTo('#sk'+i+' .skr',{scaleX:0},{scaleX:1,duration:0.7,ease:'power3.inOut'},at+0.15);
  tl.fromTo('#sk'+i+' .skd .li',{yPercent:112},{yPercent:0,duration:0.75,ease:'power3.out',stagger:0.08},at+0.25);});
sceneOut(tl,'#stack-w',5.15);
""", foot=[(1.8, "All three are running live with endpoints directly on the " + ("SC26 " if SC26 else "") + "show floor", "sense.es.net")])))

# ---------------------------------------------------------------- 5. SENSE: schematic, then the live model
A = (900, 640); B = (1700, 640); X1 = (1130, 470); X2 = (1470, 470); SO = (1300, 200)
mesh_nodes = [(1000, 330), (1180, 300), (1390, 320), (1600, 350), (1050, 800), (1250, 840), (1500, 820), (1640, 760), (1300, 560), (1180, 620), (1420, 640)]
mesh = "".join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" class="me"/>' for a, b in
               [(mesh_nodes[0], mesh_nodes[1]), (mesh_nodes[1], mesh_nodes[2]), (mesh_nodes[2], mesh_nodes[3]), (mesh_nodes[4], mesh_nodes[5]), (mesh_nodes[5], mesh_nodes[6]),
                (mesh_nodes[6], mesh_nodes[7]), (mesh_nodes[8], mesh_nodes[9]), (mesh_nodes[8], mesh_nodes[10]), (X1, mesh_nodes[1]), (X2, mesh_nodes[2]), (X1, mesh_nodes[9]), (X2, mesh_nodes[10]),
                (mesh_nodes[9], mesh_nodes[5]), (mesh_nodes[10], mesh_nodes[6]), (mesh_nodes[0], X1), (mesh_nodes[3], X2), (X1, mesh_nodes[8]), (X2, mesh_nodes[8])])
mesh += "".join(f'<circle cx="{x}" cy="{y}" r="5" class="mn"/>' for x, y in mesh_nodes)
path_d = f"M{A[0]+90},{A[1]-20} L{X1[0]},{X1[1]} L{X2[0]},{X2[1]} L{B[0]-90},{B[1]-20}"
orch = "".join(f'<path class="oc" d="M{SO[0]},{SO[1]+40} L{p[0]},{p[1]}" pathLength="1"/>' for p in (X1, X2, (A[0], A[1]-60), (B[0], B[1]-60)))
sense_svg = f"""<svg id="sn-svg" viewBox="0 0 1920 1080" width="1920" height="1080" style="position:absolute;inset:0">
<g id="sn-mesh">{mesh}</g>
<g id="sn-orch">{orch}</g>
<path id="sn-path" d="{path_d}" pathLength="1"/>
<circle cx="{X1[0]}" cy="{X1[1]}" r="12" class="xn"/><circle cx="{X2[0]}" cy="{X2[1]}" r="12" class="xn"/>
<text x="{X1[0]}" y="{X1[1]+52}" class="xl" text-anchor="middle">ESnet</text><text x="{X2[0]}" y="{X2[1]+52}" class="xl" text-anchor="middle">CENIC</text>
</svg>
<div class="sbox" id="sn-a" style="left:{A[0]-105}px;top:{A[1]-60}px"><b>Fermilab</b><span>SiteRM</span></div>
<div class="sbox" id="sn-b" style="left:{B[0]-105}px;top:{B[1]-60}px"><b>UC San Diego</b><span>SiteRM</span></div>
<div id="sn-o" style="left:{SO[0]-110}px;top:{SO[1]-40}px">SENSE-O</div>
<div id="sn-bw">200 Gb/s, reserved</div>"""
scenes.append(("sense", 13.2, scene("sense", 13.2, f"""
.me{{stroke:#262d36;stroke-width:2}} .mn{{fill:#2f3742}}
.oc{{fill:none;stroke:#59636f;stroke-width:1.6;stroke-dasharray:6 8}}
#sn-path{{fill:none;stroke:{PAL['accent']};stroke-width:7;stroke-linejoin:round;stroke-linecap:round;stroke-dasharray:1 1;stroke-dashoffset:1}}
.xn{{fill:{PAL['ground']};stroke:{PAL['ink']};stroke-width:3}} .xl{{font:500 28px Inter,sans-serif;fill:{PAL['muted']}}}
.sbox{{position:absolute;width:210px;height:120px;border:2px solid #4a5361;border-radius:14px;background:{PAL['ground']};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px}}
.sbox b{{font-size:28px;font-weight:600}} .sbox span{{font-size:28px;font-weight:700;letter-spacing:.12em;color:{PAL['accent']}}}
#sn-o{{position:absolute;width:220px;height:80px;border:2px solid {PAL['ink']};border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:700;background:{PAL['ground']}}}
#sn-bw{{position:absolute;left:1170px;top:390px;font-size:28px;font-weight:600;color:{PAL['accent']}}}
#sn-model{{opacity:0}}
""", f"""<div id="sn-schem">{sense_svg}</div>
<div class="frame" id="sn-model">{shot("assets/capture/topology@4x.png", 1920, 640, 300, 1.3)}</div>
{col("sense-c1", "SENSE", ["A guaranteed path,", "across every network."], ["SiteRM brings each site's", "network in. SENSE-O stitches", "the path end to end."])}
{col("sense-c2", "SENSE", ["One live model", "of the network."], ["13 sites and 27 exchange points,", "read live from SENSE-O."])}""", """
sceneIn(tl,'#sense-w');
fadeIn(tl,'#sn-mesh',0.1,0.8);
tl.fromTo('#sn-a,#sn-b',{opacity:0,y:16},{opacity:1,y:0,duration:0.6,ease:'power3.out',stagger:0.15},0.5);
fadeIn(tl,'#sn-o',1.3,0.5);
tl.fromTo('#sn-orch .oc',{strokeDashoffset:1,strokeDasharray:'1 1'},{strokeDashoffset:0,duration:0.7,ease:'power2.inOut',stagger:0.1},1.6);
tl.set('#sn-orch .oc',{strokeDasharray:'6 8'},2.6);
tl.fromTo('#sn-path',{strokeDashoffset:1},{strokeDashoffset:0,duration:1.3,ease:'power2.inOut'},2.6);
fadeIn(tl,'#sn-bw',3.7,0.5);
linesIn(tl,'#sense-c1',0.4);
tl.to('#sense-c1',{opacity:0,duration:0.4},6.3);
tl.to('#sn-schem',{opacity:0,duration:0.5},6.3);
fadeIn(tl,'#sn-model',6.6,0.6);
tl.fromTo('#sn-model .shot',{scale:1},{scale:1.08,duration:6.6,ease:'none'},6.6);
tl.set('#sense-c2 .li',{yPercent:112},0);
tl.set('#sense-c2',{opacity:0},0);
tl.set('#sense-c2',{opacity:1},6.75);
tl.set('#sense-c1',{visibility:'hidden'},6.75);
linesIn(tl,'#sense-c2',6.9);
sceneOut(tl,'#sense-w',12.75);
""", foot=[(1.0, "SENSE, from ESnet, reserves guaranteed paths across research networks", "sense.es.net"), (6.9, "SiteRM is the agent at each site that gives SENSE its local network", "sdn-sense.github.io")])))

# ---------------------------------------------------------------- 6. DMM
TR = [("Caltech", "UCSD", 200), ("FNAL", "SDSC", 100), ("SDSC", "Caltech", 50)]
rows = "".join(f'<div class="dr" id="dmr{i}" style="top:{300+i*150}px">{a}<i>to</i>{b}</div>' for i, (a, b, _) in enumerate(TR))
lanes = "".join(f'<div class="dl" id="dml{i}" style="top:{328+i*150 - int(10+g*0.13)//2}px;height:{int(10+g*0.13)}px"></div><div class="dg" id="dmg{i}" style="top:{312+i*150}px">{g} Gb/s</div>' for i, (_, _, g) in enumerate(TR))
links = "".join(f'<line class="dk" x1="1180" y1="{328+i*150}" x2="1300" y2="{328+i*150}"/>' for i in range(3))
scenes.append(("dmm", 12.0, scene("dmm", 12.0, f"""
#dm-rucio{{position:absolute;left:860px;top:230px;font-size:28px;font-weight:700;letter-spacing:.16em;color:{PAL['muted']}}}
.dr{{position:absolute;left:860px;width:300px;height:56px;border:2px solid #4a5361;border-radius:12px;display:flex;align-items:center;padding:0 22px;font-size:28px;font-weight:600;white-space:nowrap}}
.dr i{{font-style:normal;color:{PAL['muted']};margin:0 12px;font-weight:500}}
#dm-node{{position:absolute;left:1300px;top:260px;width:120px;height:420px;border:2px solid {PAL['ink']};border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:700}}
#dm-svg{{position:absolute;inset:0}} .dk{{stroke:#59636f;stroke-width:2}}
.dl{{position:absolute;left:1440px;width:240px;border-radius:999px;background:{PAL['accent']};transform-origin:left center}}
.dp{{position:absolute;left:1440px;width:22px;height:12px;border-radius:3px;background:{PAL['ground']};opacity:0;z-index:2}}
.dg{{position:absolute;left:1700px;font-size:28px;font-weight:600;white-space:nowrap}}
#dm-sense{{position:absolute;left:1440px;top:230px;font-size:28px;font-weight:700;letter-spacing:.16em;color:{PAL['muted']}}}
#dm-stat{{margin-top:46px;display:flex;flex-wrap:wrap;column-gap:64px;font-size:28px;font-weight:500;color:{PAL['muted']}}}
#dm-stat .dm-when{{flex-basis:100%;margin-top:14px;padding-top:14px;border-top:1px solid #2b323c}}
#dm-stat b{{display:block;font-size:64px;font-weight:600;color:{PAL['ink']};letter-spacing:-0.03em}}
""", f"""<svg id="dm-svg" viewBox="0 0 1920 1080" width="1920" height="1080">{links}</svg>
<div id="dm-rucio">FROM RUCIO</div>{''.join(f'<div class="dp" id="dp{i}-{j}" style="top:{322+i*150}px"></div>' for i in range(3) for j in range(3))}{rows}<div id="dm-node">DMM</div><div id="dm-sense">SENSE PATHS</div>{lanes}
{col("dmm-c", "DMM", ["Every transfer gets", "its own path."], ["DMM takes transfers from Rucio,", "books a SENSE path sized to each,", "and releases it when the data lands."],
     extra='<div id="dm-stat"><div class="ln"><span class="li"><b>985</b>transfers</span></div><div class="ln"><span class="li"><b>2.4 PB</b>requested</span></div><div class="ln dm-when"><span class="li">September to November 2026</span></div></div>')}""", """
sceneIn(tl,'#dmm-w');
linesIn(tl,'#dmm-c',0.3);
fadeIn(tl,'#dm-rucio',0.6,0.5);
tl.fromTo('#dmm-w .dr',{opacity:0,x:-20},{opacity:1,x:0,duration:0.6,ease:'power3.out',stagger:0.15},0.8);
fadeIn(tl,'#dm-node',1.4,0.5);
tl.fromTo('#dmm-w .dk',{opacity:0},{opacity:1,duration:0.4,stagger:0.1},1.8);
fadeIn(tl,'#dm-sense',2.1,0.5);
tl.fromTo('#dmm-w .dl',{scaleX:0},{scaleX:1,duration:0.9,ease:'power3.inOut',stagger:0.2},2.2);
tl.fromTo('#dmm-w .dg',{opacity:0},{opacity:1,duration:0.5,stagger:0.2},2.8);
for(let i=0;i<3;i++)for(let j=0;j<3;j++){const id='#dp'+i+'-'+j;
  const st=3.3+j*0.33+i*0.12; const reps=Math.floor((7.55-st)/1.0)-1;
  tl.fromTo(id,{x:0,opacity:1},{x:210,duration:1.0,ease:'none',repeat:reps},st);
  tl.set(id,{opacity:0},st+(reps+1)*1.0);}
// the data lands; DMM releases each path
tl.to('#dmm-w .dl',{scaleX:0,transformOrigin:'right center',duration:0.7,ease:'power3.inOut',stagger:0.35},7.6);
tl.to('#dmm-w .dg',{opacity:0.35,duration:0.4,stagger:0.35},7.6);
tl.to('#dmm-w .dr',{opacity:0.35,duration:0.4,stagger:0.35},7.6);
sceneOut(tl,'#dmm-w',11.55);
""", foot=[(1.4, "DMM, the Data Movement Manager, books a SENSE path for each Rucio transfer", "github.com/aashayarora/rucio-sense-dmm")])))

IOP_LINK = "sense-iop.nrp-nautilus.io/demo"
# ---------------------------------------------------------------- 7. IOP: metrics, lifecycle, diagnosis, AI
# metrics: Summary KPIs and the live breakdown, full width
scenes.append(("metrics", 6.6, scene("metrics", 6.6, """
#mt-wide{height:540px} #metrics-s .sup{margin-top:0}
""", f"""<div class="wide" id="mt-wide">{shot("assets/capture/summary@4x.png", 1920, 502, 366, 1.428)}</div>
{col("metrics-c", "INTEGRATED OPERATIONS PORTAL", ["One view of", "the whole stack."], top=110, width=900)}
<div class="col" id="metrics-s" style="left:1080px;width:720px;top:120px">{lines(["It reads SENSE, DMM, SiteRM", "and Rucio, live, in one place."], "sup")}</div>""", """
sceneIn(tl,'#metrics-w');
linesIn(tl,'#metrics-c',0.2);
linesIn(tl,'#metrics-s',0.5,0.07);
tl.fromTo('#mt-wide',{opacity:0,y:30},{opacity:1,y:0,duration:0.8,ease:'power3.out'},0.5);
tl.fromTo('#mt-wide .shot',{scale:1},{scale:1.05,duration:6.0,ease:'none'},0.5);
sceneOut(tl,'#metrics-w',6.15);
""", foot=[(1.0, "The Integrated Operations Portal runs on the National Research Platform", IOP_LINK)])))

# lifecycle: the Transfers table, framed on its state column
scenes.append(("lifecycle", 6.2, scene("lifecycle", 6.2, f"""
#lc-hl{{position:absolute;left:{800 + int((1196-650)*1.234)}px;top:60px;width:{int((1460-1196)*1.234)}px;height:870px;border-left:3px solid {PAL['accent']};border-right:3px solid {PAL['accent']};background:rgba(126,166,255,.07);opacity:0}}
""", f"""<div class="frame" id="lc-f">{shot("assets/capture/transfers@4x.png", 1920, 650, 380, 1.234)}</div><div id="lc-hl"></div>
{col("lifecycle-c", "INTEGRATED OPERATIONS PORTAL", ["Every transfer,", "every step."], ["Six steps, from the request", "to the path being released."])}""", """
sceneIn(tl,'#lifecycle-w');
linesIn(tl,'#lifecycle-c',0.2);
fadeIn(tl,'#lc-f',0.3,0.6);
tl.fromTo('#lc-f .shot',{y:0},{y:-60,duration:5.8,ease:'none'},0.3);
fadeIn(tl,'#lc-hl',1.3,0.6);
sceneOut(tl,'#lifecycle-w',5.75);
""", foot=[(1.0, "Each step is read live from Rucio, DMM and SENSE-O", IOP_LINK)])))

# diagnosis: how each system saw one transfer, full width
scenes.append(("diagnosis", 7.0, scene("diagnosis", 7.0, """
#dg-wide{height:540px} #diagnosis-s .sup{margin-top:0}
""", f"""<div class="wide" id="dg-wide">{shot("assets/capture/rule-failed@4x.png", 1920, 502, 408, 1.428)}</div>
{col("diagnosis-c", "INTEGRATED OPERATIONS PORTAL", ["Each system's view,", "side by side."], top=110)}
<div class="col" id="diagnosis-s" style="left:1080px;width:720px;top:130px">{lines(["What DMM, SENSE-O and the network", "each saw for one transfer, and the", "cause in plain words."], "sup")}</div>""", """
sceneIn(tl,'#diagnosis-w');
linesIn(tl,'#diagnosis-c',0.2);
linesIn(tl,'#diagnosis-s',0.5,0.07);
tl.fromTo('#dg-wide',{opacity:0,y:30},{opacity:1,y:0,duration:0.8,ease:'power3.out'},0.5);
tl.fromTo('#dg-wide .shot',{y:0},{y:-40,duration:6.4,ease:'none'},0.5);
sceneOut(tl,'#diagnosis-w',6.55);
""", foot=[(1.0, "Every failed transfer gets its own diagnosis page", IOP_LINK)])))

# AI: the real recorded sessions. The question is typed large, then the answer is read at a legible zoom.
def ai(sid, dur, typeclip, t_type, answer, ans_h, y0, y1, label, title, support, foot=()):
    z = 1.45; FH = 610; SW = 800 * z; t_ans = 0.5 + t_type + 0.2
    top0 = -(y0 * z) + 24; top1 = min(top0, -(y1 * z) + FH - 24)
    return scene(sid, dur, f"""
#{sid}-f{{top:330px;height:{FH}px}}
#{sid}-t{{position:absolute;left:{(1680 - SW) / 2:.0f}px;top:{(FH - SW * 176 / 2400) / 2:.0f}px;width:{SW:.0f}px;height:{SW * 176 / 2400:.0f}px}}
#{sid}-ans{{position:absolute;left:{(1680 - 928 * z) / 2:.0f}px;top:0;width:{928 * z:.0f}px;height:{ans_h * z:.0f}px;opacity:0}}
#{sid}-s .sup{{margin-top:0}}
""", f"""<div class="wide" id="{sid}-f"><video id="{sid}-t" class="clip" src="{typeclip}" muted playsinline data-start="0.5" data-duration="{t_type}" data-track-index="2"></video><img id="{sid}-ans" src="{answer}"></div>
{col(sid + "-c", label, title, top=110, width=900)}
<div class="col" id="{sid}-s" style="left:1080px;width:720px;top:120px">{lines(support, "sup")}</div>""", f"""
sceneIn(tl,'#{sid}-w');
linesIn(tl,'#{sid}-c',0.2);
linesIn(tl,'#{sid}-s',0.5,0.07);
tl.fromTo('#{sid}-f',{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.7,ease:'power3.out'}},0.3);
tl.fromTo('#{sid}-ans',{{opacity:0,y:{top0 + 40:.0f}}},{{opacity:1,y:{top0:.0f},duration:0.6,ease:'power3.out'}},{t_ans:.2f});
tl.to('#{sid}-ans',{{y:{top1:.0f},duration:{dur - t_ans - 2.2:.2f},ease:'power1.inOut'}},{t_ans + 1.4:.2f});
sceneOut(tl,'#{sid}-w',{dur - 0.45});
""", foot)
IOP_INFO = "sense-iop.nrp-nautilus.io/demo"
scenes.append(("aidebug", 11.5, ai("aidebug", 11.5, "assets/ai/inuse-type.mp4", 2.77, "assets/ai/inuse-answer.png", 561, 182, 561,
    "INTEGRATED OPERATIONS PORTAL", ["Ask why a transfer", "failed."], ["It reads every layer, names the", "cause, who acts, and the next step."],
    [(1.0, "A real question, answered from live data; every answer lists what it read", IOP_INFO)])))
scenes.append(("aimodel", 12.5, ai("aimodel", 12.5, "assets/ai/capacity-type.mp4", 4.6, "assets/ai/capacity-answer.png", 928, 125, 585,
    "INTEGRATED OPERATIONS PORTAL", ["Ask what a path", "can carry."], ["It reads the live SENSE-O model", "hop by hop and names the limit."],
    [(1.0, "Capacity is read from the SENSE-O model before anything is booked", IOP_INFO)])))

# ---------------------------------------------------------------- 8. close
scenes.append(("close", 5.6, scene("close", 5.6, f"#close-c{{width:1700px}} #close-c .ttl{{font-size:112px;letter-spacing:-0.035em}} #close-c em{{font-style:normal;color:{PAL['accent']}}}", f"""
{col("close-c", "", ["Guaranteed paths for science,", "one view, <em>end to end.</em>"], hold=True)}""", """
sceneIn(tl,'#close-w');
linesIn(tl,'#close-c',0.3,0.14);
sceneOut(tl,'#close-w',5.15);
""", foot=[(1.2, "See it live, or book a demo", "sense-iop.nrp-nautilus.io/demo")])))

# ---------------------------------------------------------------- 9. end card
scenes.append(("endcard", 9.0, scene("endcard", 9.0, f"""
#ec-bg{{position:absolute;inset:0;background:#ffffff}}
#ec-row{{position:absolute;left:0;right:0;top:120px;height:400px;display:flex;align-items:center;justify-content:center;gap:72px}}
#ec-qr{{width:380px;height:380px;flex:none}}
#ec-txt{{display:flex;flex-direction:column}}
#ec-txt .ttl{{color:{PAL['inkL']};font-size:84px;font-weight:700}}
#ec-txt .u{{margin-top:22px;font-size:46px;font-weight:600;color:{PAL['fillL']}}}
#ec-txt .s{{margin-top:22px;font-size:30px;font-weight:600;color:{PAL['mutedL']}}}
""", f"""<div id="ec-bg">
<div id="ec-row"><img id="ec-qr" src="assets/qr-demo.svg"><div id="ec-txt">
<div class="ttl"><span class="ln"><span class="li">Book a 30 minute demo</span></span></div>
<div class="u"><span class="ln"><span class="li">sense-iop.nrp-nautilus.io/demo</span></span></div>
<div class="s"><span class="ln"><span class="li">SENSE, DMM and the Integrated Operations Portal</span></span></div>
</div></div>
{logo_box("ec-es", "esnet", 640, 600, 640, 0.6, 1.3, 9.0)}
</div>""", """
tl.fromTo('#ec-bg',{clipPath:'inset(100% 0 0 0)'},{clipPath:'inset(0% 0 0 0)',duration:0.6,ease:'power3.inOut'},0);
tl.fromTo('#ec-qr',{opacity:0},{opacity:1,duration:0.6,ease:'power2.out'},1.0);
linesIn(tl,'#ec-txt',1.1,0.15);
""")))

# ---------------------------------------------------------------- SC26 show floor (sc26 variant only)
def floor(sid, dur, logo, title, support, booth, foot):
    # booth logo on top, the NRP logo below a hairline: each booth is also on the National Research Platform
    return scene(sid, dur, f"""
#{sid}-card{{position:absolute;left:1000px;top:110px;width:800px;height:780px;border-radius:18px;background:#ffffff;overflow:hidden}}
#{sid}-rule{{position:absolute;left:80px;right:80px;top:470px;height:1px;background:#d9dde3}}
#{sid}-on{{position:absolute;left:0;right:0;top:500px;text-align:center;font-size:28px;font-weight:600;color:{PAL['mutedL']}}}
#{sid}-b{{margin-top:44px;padding-top:22px;border-top:1px solid #2b323c;font-size:28px;font-weight:500;color:{PAL['muted']}}}
#{sid}-b b{{display:block;font-size:64px;font-weight:600;color:{PAL['ink']};letter-spacing:-0.03em}}
""", f"""<div id="{sid}-card">{logo_box(sid + "-lg", logo, 100, 20, 600, 0.6, 1.3, dur)}<div id="{sid}-rule"></div><div id="{sid}-on">On the National Research Platform</div>{logo_box(sid + "-nrp", "nrp", 120, 480, 560, 2.2, 1.3, dur)}</div>
{col(sid + "-c", "LIVE AT SC26", title, support, width=830, extra=f'<div id="{sid}-b" class="ln"><span class="li"><b>{booth[0]}</b>{booth[1]}</span></div>')}""", f"""
sceneIn(tl,'#{sid}-w');
tl.fromTo('#{sid}-card',{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.7,ease:'power3.out'}},0.2);
tl.fromTo('#{sid}-rule',{{scaleX:0}},{{scaleX:1,duration:0.7,ease:'power3.inOut'}},1.8);
fadeIn(tl,'#{sid}-on',2.0,0.5);
linesIn(tl,'#{sid}-c',0.4);
sceneOut(tl,'#{sid}-w',{dur - 0.45});
""", foot)

NRP_FOOT = (5.0, "NRP pools GPUs, storage and hosted AI models across more than 80 institutions", "nrp.ai")
if SC26:
    at = [s for s, _, _ in scenes].index("endcard")
    scenes.insert(at, ("caltech", 9.0, floor("caltech", 9.0, "caltech",
        ["SENSE endpoints,", "live on the floor."], ["The California Institute of Technology", "/ CACR booth has SENSE endpoints", "running live transfers, and has joined", "the National Research Platform."],
        ("Booth #5438", "California Institute of Technology / CACR"),
        [(1.0, "Visit the California Institute of Technology / CACR booth, #5438", "caltech.edu"), NRP_FOOT])))
    scenes.insert(at + 1, ("scinet", 9.0, floor("scinet", 9.0, "scinet",
        ["Live transfers at", "the SCinet HPC Cluster."], ["Its live transfers are enabled by SENSE,", "DMM and the Integrated Operations", "Portal, and the cluster has joined", "the National Research Platform."],
        ("Booth #3034", "SCinet HPC Cluster"),
        [(1.0, "SCinet builds and runs the SC26 network", "sc26.supercomputing.org/scinet"), NRP_FOOT])))

# ---------------------------------------------------------------- write
for f in os.listdir(os.path.join(ROOT, "compositions")):
    os.remove(os.path.join(ROOT, "compositions", f))
t = 0; hosts = []
for sid, dur, html in scenes:
    open(os.path.join(ROOT, "compositions", f"{sid}.html"), "w").write(html)
    hosts.append(f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{t:.2f}" data-duration="{dur}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080"></div>')
    t += dur
open(os.path.join(ROOT, "index.html"), "w").write(f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1920, height=1080">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1920px;height:1080px;overflow:hidden;background:{PAL['ground']}}}
#root{{position:relative;width:1920px;height:1080px;background:{PAL['ground']};font-family:Inter,sans-serif}}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{t:.2f}" data-width="1920" data-height="1080" data-fps="60">
{chr(10).join(hosts)}
</div><script>window.__timelines["main"]=gsap.timeline({{paused:true}});</script></body></html>""")
print("total", round(t, 1), "s:", ", ".join(f"{s} {d}" for s, d, _ in scenes))
