# Build a clip from a recorded Ask AI session: typing near real time, the wait compressed, the end held.
import json, sys, subprocess, os
name, out, stream_secs, hold = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
crop = sys.argv[5]  # w:h:x:y in device px
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ask_" + name)
idx = json.load(open(os.path.join(d, "index.json")))
typ = [x for x in idx if x["tag"] in ("idle", "type", "typed")]
st = [x for x in idx if x["tag"] in ("stream", "done")]
lines = []
def add(f, dur): lines.append(f"file '{os.path.abspath(f)}'\nduration {dur:.4f}")
add(typ[0]["f"], 0.6)
for x in typ[1:-1]: add(x["f"], 0.075)
add(typ[-1]["f"], 0.5)
span = st[-1]["t"] - st[0]["t"]
n = max(2, int(stream_secs * 20))
for j in range(n):
    want = st[0]["t"] + span * j / (n - 1)
    pick = min(st, key=lambda x: abs(x["t"] - want))
    add(pick["f"], stream_secs / n)
add(st[-1]["f"], hold)
lines.append(f"file '{os.path.abspath(st[-1]['f'])}'")
lst = os.path.join(d, "concat.txt"); open(lst, "w").write("\n".join(lines))
os.chdir(os.path.dirname(d))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-vf",
  f"crop={crop},fps=60,format=yuv420p", "-c:v", "libx264", "-crf", "14", "-preset", "slow",
  "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], check=True)
print("typing", round(0.6 + 0.075*(len(typ)-2) + 0.5, 2), "s; real wait", round(span/1000), "s ->", stream_secs, "s (x%.0f)" % (span/1000/stream_secs))
