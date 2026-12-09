import sys,os; sys.path.insert(0,'/home/user/mockers')
from PIL import Image
from print_realism import place
blk=Image.open('mbf_black.png').convert('RGBA'); lime=Image.open('mbf_lime.png').convert('RGBA')
print('art',blk.size,lime.size)
# name: (page, line, colour, collar_y, torso, cx, sweat)
J=[('heavy_Black',30,'h',355,445,478,0),('heavy_White',31,'h',355,445,478,0),('heavy_DarkGreen',32,'h',355,445,478,0),
   ('heavy_Burgundy',33,'h',355,445,478,0),('heavy_Beetroot',34,'h',355,445,478,0),
   ('light_Black',35,'l',418,430,478,0),('light_White',37,'l',418,430,478,0),('light_Burgundy',38,'l',418,430,478,0),('light_Aegean',39,'l',418,430,478,0),
   ('sweat_Black',36,'s',372,445,477,1),('sweat_Offwhite',40,'s',372,445,477,1),('sweat_DarkGreen',41,'s',372,445,477,1),('sweat_DarkBlue',42,'s',372,445,477,1),('sweat_Beetroot',43,'s',372,445,477,1)]
os.makedirs('out_mbf',exist_ok=True)
for n,p,_,col,tor,cx,sw in J:
    light = n.endswith(('White','Offwhite'))
    art = blk if light else lime
    W=round(0.75*0.631*tor*1.1) if sw else round(0.75*1.18*0.631*tor); H=round(W*art.height/art.width)
    top=round(col+(0.427 if sw else 1.25*0.305)*tor)
    base=Image.open(f'mbf_blanks/p{p}.png').convert('RGB')
    out=place(base,art.resize((W,H),Image.LANCZOS),cx-W//2,top,opacity=0.95 if light else 0.93)
    out.save(f'out_mbf/{n}.jpg',quality=93); print(n,W,H,top)
ims=[Image.open(f'out_mbf/{j[0]}.jpg') for j in J]
w,h=300,534; cols=5; s=Image.new('RGB',(w*cols,h*3),'white')
for k,im in enumerate(ims): s.paste(im.resize((w,h)),((k%cols)*w,(k//cols)*h))
s.save('out_mbf/sheet_all.jpg',quality=88)
