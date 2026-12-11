#!/usr/bin/env python3
"""C5 v2 (11 Dec, owner: add BOOOOOBS, Middle Fingers + owner's photos 98-102). 10 square cards + preview."""
import os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,'..','redo3','new')
def sq(path,y,bg=(233,230,225),x=None):
    im=Image.open(path)
    if im.mode=='RGBA':
        b=Image.new('RGB',im.size,bg); b.paste(im,mask=im.split()[3]); im=b
    im=im.convert('RGB'); w,h=im.size; s=min(w,h); x=(w-s)//2 if x is None else x
    return im.crop((x,y,x+s,y+s)).resize((1080,1080),Image.LANCZOS)
CARDS=[('01_middle_fingers',lambda: sq(f'{H}/owner/98.webp',140)),
       ('02_booooobs',lambda: sq(f'{R}/booooobs-hoodie__Black__A.jpg',230)),
       ('03_dear_music',lambda: sq(f'{H}/owner/99.webp',60)),
       ('04_sorry_princess',lambda: sq(f'{H}/owner/100.webp',190)),
       ('05_adhd',lambda: sq(f'{H}/owner/102.webp',120)),
       ('06_old_people',lambda: Image.open(f'{H}/C5_1_old_people.jpg')),
       ('07_into_resting',lambda: Image.open(f'{H}/C5_2_into_resting.jpg')),
       ('08_same_shit',lambda: Image.open(f'{H}/C5_3_same_shit.jpg')),
       ('09_five_beers',lambda: Image.open(f'{H}/C5_4_five_beers.jpg')),
       ('10_funny_how',lambda: Image.open(f'{H}/C5_5_funny_how.jpg'))]
os.makedirs(f'{H}/v2',exist_ok=True); ims=[]
for n,f in CARDS:
    im=f().convert('RGB'); im.save(f'{H}/v2/C5_{n}.jpg',quality=94); ims.append(im)
s=Image.new('RGB',(5*360+60,2*360+30),'white')
for i,im in enumerate(ims): s.paste(im.resize((360,360)),(10+(i%5)*370,10+(i//5)*370))
s.save(f'{H}/v2/C5v2_preview.jpg',quality=88)
