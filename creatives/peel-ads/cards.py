"""Owner photos (18 Dec) -> 1080x1350 carousel cards, crops chosen so every print stays whole."""
from PIL import Image
import os
U='/root/.claude/uploads/dd0bf87d-ebca-5fbf-842c-46ca251c415d/'
J=[ # (out, src, crop box or None)
 ('A1_middle-fingers-sweatshirt_DarkGreen','a5319093-image.png',(0,40,1440,1840)),
 ('A2_same-shit-sweatshirt_Offwhite','504f1f11-image.webp',None),
 ('A3_five-beers-sweatshirt_DarkBlue','6d4e04b4-image.webp',None),
 ('A4_old-people-sweatshirt_Beetroot','deb40d79-image.jpg',(0,520,1168,1980)),
 ('A5_sorry-princess-sweatshirt_Beetroot','7b81f2fb-image.png',(0,0,2000,2500)),
 ('B1_hoodie-flatlay','f4502a02-image.webp',(0,450,2000,2950)),
 ('B2_italien-hoodie_Purple','f66e0d9b-image.png',(0,0,2000,2500)),
 ('B3_dear-music-hoodie_Purple','aff8ef09-image.png',(0,0,1440,1800)),
 ('B4_adhd-sweatshirt_Offwhite','c40fd821-image.webp',None),
 ('B5_middle-fingers-sweatshirt_Beetroot','25d2e697-image.png',(0,40,1440,1840)),
]
os.makedirs('cards',exist_ok=True)
for o,s,c in J:
    im=Image.open(U+s).convert('RGB')
    if c: im=im.crop(c)
    print(o,im.size,round(im.width/im.height,3))
    im.resize((1080,1350),Image.LANCZOS).save(f'cards/{o}.jpg',quality=92)
# preview sheet
sh=Image.new('RGB',(5*270+60,2*338+30),(30,30,30))
for i,(o,_,_) in enumerate(J):
    sh.paste(Image.open(f'cards/{o}.jpg').resize((270,338)),(10+(i%5)*280,10+(i//5)*348))
sh.save('carousel_sheet.jpg',quality=90)
