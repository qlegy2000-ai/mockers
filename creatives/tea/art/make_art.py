"""Slide 36 export -> ink-only art (white bag fill keyed out): black (light garments) + butter yellow (darks)."""
from PIL import Image
import numpy as np
a=np.array(Image.open('slide36.png').convert('RGBA')).astype(float)
lum=a[...,:3].mean(-1); alpha=(a[...,3]/255)*np.clip((235-lum)/200,0,1)
ys,xs=np.where(alpha>0.5); alpha=alpha[ys.min():ys.max()+1,xs.min():xs.max()+1]
for name,col in [('art_black.png',(17,17,17)),('art_butter.png',(252,238,165))]:
    o=np.zeros(alpha.shape+(4,),np.uint8); o[...,:3]=col; o[...,3]=(alpha*255).astype(np.uint8)
    Image.fromarray(o).save(name)
    t=Image.open(name); bg=Image.new('RGB',t.size,(40,40,40)); bg.paste(t,mask=t); bg.resize((t.width//3,t.height//3)).save(name.replace('.png','_check.jpg'))
print(alpha.shape)
