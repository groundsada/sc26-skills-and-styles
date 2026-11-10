# Turn logo frames captured on white into transparent RGBA: crop (logocrop.json: name -> [w,h,x,y] in capture px),
# resize to 1620x1080, un-multiply against white (alpha = 255 - min channel). Then encode:
#   ffmpeg -framerate 60 -i lfa/<n>/f%04d.png -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 0 -crf 16 -row-mt 1 -auto-alt-ref 0 <n>.webm
# Needs Pillow + numpy.  python alphalogo.py esnet caltech ...
import sys, json, os, numpy as np
from PIL import Image
S="."  # run from the folder holding lf/ and logocrop.json
crop=json.load(open(S+"/logocrop.json"))
for name in sys.argv[1:]:
    w,h,x,y=crop[name]; out=f"{S}/lfa/{name}"; os.makedirs(out,exist_ok=True)
    for i in range(300):
        im=Image.open(f"{S}/lf/{name}/f{i:04d}.png").convert("RGB").crop((x,y,x+w,y+h)).resize((1620,1080),Image.LANCZOS)
        a=np.asarray(im).astype(np.float32); m=a.min(axis=2); al=255-m
        al=np.where(al<4,0,al)
        rgb=np.clip((a-m[...,None])*255/np.clip(al,1,255)[...,None],0,255)
        Image.fromarray(np.dstack([rgb,al]).astype(np.uint8),"RGBA").save(f"{out}/f{i:04d}.png")
    print(name,"done")
