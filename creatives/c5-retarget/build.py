#!/usr/bin/env python3
"""C5 retarget carousel (11 Dec): owner's real Placeit photos, clean square crops (no stickers, no end card).
Source = creatives/dec-ads/C4_*.jpg (owner's photos; top strip with the old sticker cut off)."""
import os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(H,'..','dec-ads')
CARDS=[('1_old_people','C4_6_old_people',(60,140)),('2_into_resting','C4_2_into_resting',(70,140)),
       ('3_same_shit','C4_4_same_shit',(70,140)),('4_five_beers','C4_3_five_beers',(70,140)),
       ('5_funny_how','C4_1_funny_how',(70,140)),('6_into_resting_offwhite','C4_5_into_resting_offwhite',(70,140))]
ims=[]
for n,f,(x,y) in CARDS:
    im=Image.open(f'{D}/{f}.jpg').convert('RGB').crop((x,y,x+940,y+940)).resize((1080,1080),Image.LANCZOS)
    im.save(f'{H}/C5_{n}.jpg',quality=94); ims.append(im)
s=Image.new('RGB',(3*540+40,2*540+30),'white')
for i,im in enumerate(ims): s.paste(im.resize((540,540)),(10+(i%3)*550,10+(i//3)*550))
s.save(f'{H}/C5_preview.jpg',quality=88)
