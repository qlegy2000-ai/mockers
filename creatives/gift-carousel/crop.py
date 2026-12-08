from PIL import Image
def crop(src,W,H,px=.5,py=.5,size=None,out=None):
    im=Image.open(src).convert('RGB');iw,ih=im.size
    if size: s=size*W/iw
    else: s=max(W/iw,H/ih)
    sw,sh=iw*s,ih*s
    ox=(W-sw)*px; oy=(H-sh)*py
    im=im.resize((round(sw),round(sh)),Image.LANCZOS)
    c=Image.new('RGB',(W,H),'white');c.paste(im,(round(ox),round(oy)));c.save(out,quality=92)
S=[('op','img/old-people-hoodie__5_Purple.jpg',(.5,.3),'img/old-people-hoodie__1_x.jpg','img/old-people-hoodie__2_AegeanBlue.jpg','img/old-people-hoodie__3_Black.jpg',2.3),
('na','img/the-nicest-asshole-sweatshirt__5_Black.jpg',(.5,.2),'img/the-nicest-asshole-sweatshirt__1_x.jpg','img/the-nicest-asshole-sweatshirt__15_Offwhite.jpg','img/the-nicest-asshole-sweatshirt__7_DarkGreen.jpg',2.3),
('ir','img/into-resting-sweatshirt__8_DarkGreen.jpg',(.5,.3),'img/into-resting-sweatshirt__1_x.jpg','img/into-resting-sweatshirt__6_DarkBlue.jpg','img/into-resting-sweatshirt__13_Offwhite.jpg',2.3),
('wf','img/word-filter-hoodie__3_Offwhite.jpg',(.5,.3),'img/word-filter-hoodie__1_x.jpg','img/word-filter-hoodie__7_Purple.jpg','img/word-filter-hoodie__5_IronGrey.jpg',2.3),
('ss','ss/same-shit-sweatshirt_3.jpg',(.5,.3),'ss/same-shit-sweatshirt_0.jpg','ss/same-shit-sweatshirt_1.jpg','ss/same-shit-sweatshirt_5.jpg',2.3),
('fl','img/stainless-steel-insulated-flask__4_x.jpg',(.5,.5),'img/stainless-steel-insulated-flask__1_x.jpg','img/stainless-steel-insulated-flask__2_x.jpg','img/stainless-steel-insulated-flask__5_x.jpg',None)]
for k,h,hp,c,t1,t2,z in S:
    crop(h,1080,1800,*hp,out=f'ed/{k}_hero.jpg')
    crop(c,712,712,out=f'ed/{k}_cover.jpg')
    for n,t in (('t1',t1),('t2',t2)): crop(t,332,500,.5,.4,size=z,out=f'ed/{k}_{n}.jpg')
