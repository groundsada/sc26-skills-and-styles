# Typing-only clip of the Ask AI input box, from a recorded session.
import json, sys, subprocess, os
name, out = sys.argv[1], sys.argv[2]
d = "ask_" + name
idx = json.load(open(os.path.join(d, "index.json")))
typ = [x for x in idx if x["tag"] in ("idle", "type", "typed")]
L = []
def add(f, t): L.append(f"file '{os.path.abspath(f)}'\nduration {t:.4f}")
add(typ[0]["f"], 0.4)
for x in typ[1:-1]: add(x["f"], 0.07)
add(typ[-1]["f"], 0.8)
L.append(f"file '{os.path.abspath(typ[-1]['f'])}'")
open(os.path.join(d, "type.txt"), "w").write("\n".join(L))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(d, "type.txt"), "-vf",
  "crop=2400:176:2440:2872,fps=60,format=yuv420p", "-c:v", "libx264", "-crf", "12", "-preset", "slow",
  "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], check=True)
print(name, round(0.4 + 0.07 * (len(typ) - 2) + 0.8, 2))
