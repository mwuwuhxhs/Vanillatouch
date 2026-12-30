#!/usr/bin/env python3
"""Generate a long, narrow, chunky 3D Blackout Berserker sword."""
import json
from pathlib import Path
from PIL import Image
ROOT=Path("assets/minecraft")
TEXTURE=ROOT/"textures/item/blackout_berserker.png"
MODEL=ROOT/"models/item/vanillatouch/blackout_berserker.json"
ITEM=ROOT/"items/netherite_sword.json"
PALETTE=[(7,8,10,255),(13,15,18,255),(22,25,29,255),(34,39,45,255),(49,56,64,255),(18,20,24,255)]
def face(s): return {"uv":[s,0,s+1,1],"texture":"#all"}
def box(b,sh): return {"from":b[:3],"to":b[3:],"faces":{k:face(v) for k,v in sh.items()}}
def main():
 TEXTURE.parent.mkdir(parents=True,exist_ok=True); MODEL.parent.mkdir(parents=True,exist_ok=True); ITEM.parent.mkdir(parents=True,exist_ok=True)
 atlas=Image.new("RGBA",(16,16),(0,0,0,0))
 for i,c in enumerate(PALETTE): atlas.putpixel((i,0),c)
 atlas.save(TEXTURE)
 e=[
 box([5.7,5,6,10.3,21,10],{"north":3,"south":2,"east":0,"west":3,"up":4,"down":1}),
 box([6.2,7,5.45,9.8,20,10.55],{"north":2,"south":1,"east":0,"west":3,"up":4,"down":1}),
 box([6.9,19,6.1,9.1,23,9.9],{"north":4,"south":2,"east":0,"west":3,"up":4,"down":1}),
 box([7.35,7,4.8,8.65,20,11.2],{"north":4,"south":3,"east":1,"west":3,"up":4,"down":2}),
 box([2,4,5,14,5.6,11],{"north":3,"south":2,"east":0,"west":4,"up":4,"down":1}),
 box([6,3.4,4.6,10,6.2,11.4],{"north":2,"south":1,"east":0,"west":3,"up":4,"down":1}),
 box([6.8,-4.5,6.1,9.2,3.7,9.9],{"north":5,"south":1,"east":0,"west":2,"up":2,"down":0}),
 ]
 for y in (-3,-0.5,2):
  e.append(box([6.45,y,5.8,9.55,y+0.55,10.2],{"north":2,"south":1,"east":0,"west":3,"up":3,"down":0}))
 e.append(box([5.9,-5.3,5.2,10.1,-3.8,10.8],{"north":3,"south":2,"east":0,"west":4,"up":4,"down":1}))
 model={"parent":"minecraft:item/handheld","textures":{"all":"minecraft:item/blackout_berserker"},"display":{
 "firstperson_righthand":{"rotation":[0,-90,25],"translation":[1,2,1],"scale":[0.72,0.72,0.72]},
 "firstperson_lefthand":{"rotation":[0,90,-25],"translation":[1,2,1],"scale":[0.72,0.72,0.72]},
 "thirdperson_righthand":{"rotation":[0,-90,55],"translation":[0,3,0.5],"scale":[0.82,0.82,0.82]},
 "thirdperson_lefthand":{"rotation":[0,90,-55],"translation":[0,3,0.5],"scale":[0.82,0.82,0.82]}},"elements":e}
 MODEL.write_text(json.dumps(model,indent=2)+"\n",encoding="utf-8")
 ITEM.write_text(json.dumps({"model":{"type":"minecraft:model","model":"minecraft:item/vanillatouch/blackout_berserker"}},indent=2)+"\n",encoding="utf-8")
 print(f"Generated elongated sword with {len(e)} volumetric cuboids")
if __name__=="__main__": main()
