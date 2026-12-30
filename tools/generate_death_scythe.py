#!/usr/bin/env python3
"""Generate a clearly recognizable long-shafted 3D crescent Death Scythe."""
import json
from pathlib import Path
from PIL import Image
ROOT=Path("assets/minecraft")
TEXTURE=ROOT/"textures/item/death_scythe.png"
MODEL=ROOT/"models/item/vanillatouch/death_scythe.json"
ITEM=ROOT/"items/netherite_axe.json"
PALETTE=[(6,7,9,255),(13,15,18,255),(22,25,30,255),(34,39,45,255),(52,60,69,255),(17,19,23,255),(29,33,39,255)]
def face(s): return {"uv":[s,0,s+1,1],"texture":"#all"}
def box(b,sh,angle=None,origin=None):
 item={"from":b[:3],"to":b[3:],"faces":{k:face(v) for k,v in sh.items()}}
 if angle is not None: item["rotation"]={"origin":origin,"axis":"z","angle":angle,"rescale":True}
 return item
def main():
 TEXTURE.parent.mkdir(parents=True,exist_ok=True); MODEL.parent.mkdir(parents=True,exist_ok=True); ITEM.parent.mkdir(parents=True,exist_ok=True)
 atlas=Image.new("RGBA",(16,16),(0,0,0,0))
 for i,c in enumerate(PALETTE): atlas.putpixel((i,0),c)
 atlas.save(TEXTURE)
 e=[
 box([7.1,-5,6.1,8.9,19,9.9],{"north":2,"south":1,"east":0,"west":3,"up":4,"down":0}),
 box([7.45,-4,5.65,8.55,18.5,10.35],{"north":1,"south":5,"east":0,"west":2,"up":3,"down":0}),
 box([6,-5.8,5,10,-4.2,11],{"north":3,"south":2,"east":0,"west":4,"up":4,"down":1}),
 ]
 for y in (-3,1,5,9,13):
  e.append(box([6.8,y,5.8,9.2,y+0.5,10.2],{"north":3,"south":5,"east":0,"west":2,"up":4,"down":1}))
 e += [
 box([6,15,4.7,10,18.5,11.3],{"north":3,"south":2,"east":0,"west":4,"up":4,"down":1}),
 box([5.2,17,4.4,10.8,19,11.6],{"north":2,"south":1,"east":0,"west":3,"up":4,"down":1}),
 # Crescent blade: segmented arc starts at socket, sweeps right, curls downward and hooks inward.
 box([8.2,17,4,13,19.2,12],{"north":3,"south":2,"east":1,"west":4,"up":4,"down":0},-12,[8.5,17.5,8]),
 box([11,15,4,17,17.2,12],{"north":3,"south":2,"east":1,"west":4,"up":4,"down":0},-28,[11,16,8]),
 box([14,11,4,19.5,13.3,12],{"north":3,"south":2,"east":1,"west":4,"up":4,"down":0},-48,[14,12,8]),
 box([14.5,6.5,4,17,12,12],{"north":3,"south":2,"east":1,"west":4,"up":4,"down":0},-72,[15,9,8]),
 box([10,5,4.2,15,8,11.8],{"north":4,"south":2,"east":1,"west":4,"up":4,"down":0},-28,[12,7,8]),
 # Raised bright bevel tracks the arc, reinforcing the crescent silhouette.
 box([8.8,17.35,3.65,13.3,18,12.35],{"north":4,"south":3,"east":1,"west":4,"up":4,"down":1},-12,[8.5,17.5,8]),
 box([11.5,15.35,3.65,17.3,16,12.35],{"north":4,"south":3,"east":1,"west":4,"up":4,"down":1},-28,[11,16,8]),
 box([14.5,11.35,3.65,19.8,12,12.35],{"north":4,"south":3,"east":1,"west":4,"up":4,"down":1},-48,[14,12,8]),
 box([14.8,7,3.65,17.3,11.5,12.35],{"north":4,"south":3,"east":1,"west":4,"up":4,"down":1},-72,[15,9,8])]
 model={"parent":"minecraft:item/handheld","textures":{"all":"minecraft:item/death_scythe"},"display":{
 "firstperson_righthand":{"rotation":[0,-90,25],"translation":[1,2,1],"scale":[0.70,0.70,0.70]},
 "firstperson_lefthand":{"rotation":[0,90,-25],"translation":[1,2,1],"scale":[0.70,0.70,0.70]},
 "thirdperson_righthand":{"rotation":[0,-90,55],"translation":[0,3,0.5],"scale":[0.82,0.82,0.82]},
 "thirdperson_lefthand":{"rotation":[0,90,-55],"translation":[0,3,0.5],"scale":[0.82,0.82,0.82]}},"elements":e}
 MODEL.write_text(json.dumps(model,indent=2)+"\n",encoding="utf-8")
 ITEM.write_text(json.dumps({"model":{"type":"minecraft:model","model":"minecraft:item/vanillatouch/death_scythe"}},indent=2)+"\n",encoding="utf-8")
 print(f"Generated long-shafted crescent scythe with {len(e)} cuboids")
if __name__=="__main__": main()
