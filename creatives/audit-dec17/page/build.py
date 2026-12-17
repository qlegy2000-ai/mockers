# Builds the owner review page (image audit 17 Dec). Thumbnails embedded as data URIs.
import json,os,base64,io,html
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=json.load(open(f'{D}/products.json'))
CC=json.load(open(f'{D}/keep/colour_check.json'))
AB={'HD':'Hoodie','SW':'Sweatshirt','HV':'Heavy tee','LS':'Light-Soft tee','RF':'Regular tee'}
def thumb(mid,w=110):
    f=f'{D}/th/{mid}.jpg'
    if not os.path.exists(f): return ''
    im=Image.open(f).convert('RGB');im.thumbnail((w,int(w*1.4)))
    b=io.BytesIO();im.save(b,'JPEG',quality=72);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def linked(design,line,colour):
    for x in CC:
        if x['design']==design and x['line']==line and x['colour']==colour: return x['media']
def card(mid,cap):
    t=thumb(mid) if mid else ''
    img=f'<img src="{t}" alt="">' if t else '<div class="none">no photo</div>'
    return f'<figure>{img}<figcaption>{html.escape(cap)}</figcaption></figure>'
def gal(items): return '<div class="gal">'+''.join(items)+'</div>'
S=[]
# 1 LIES
lies=[('46482668028073','LS Aegean (linked)'),('46482668912809','LS Aegean (your screenshot)'),('46482479710377','Heavy Beetroot'),('46482480103593','Heavy Beetroot (2nd)'),('46482315903145','Regular Black'),('46482316198057','Regular Aegean')]
S.append(('lies','1. LIES tees: hollow letters (fix today)',
 '<p>Cause: the 1 Dec tee script cut out the artwork background by colour, which also removed the <b>white parts of the LIES letters</b>, so the shirt colour shows through. I compared all 82 tee artworks before and after that step: <b>LIES is the only design that lost its whites</b>. The LIES Regular Black/Aegean back-up photos (<code>_F</code>) have the same fault, so 9 photos in total.</p>'
 +gal([card(m,c) for m,c in lies])+
 '<p class="fix"><b>Fix:</b> delete the 9 photos (copies kept) and rebuild Aegean, Beetroot and Black from the real artwork, one per colour. White is fine.</p>'))
# 2 off sale
no={}
for p in P:
    for c,v in p['colours'].items():
        if v['sale'] and not v['media']: no.setdefault(p['handle'],[]).append(c)
rows=''.join(f'<tr><td>{html.escape(h)}</td><td>{html.escape(", ".join(c))}</td></tr>' for h,c in sorted(no.items()))
breaks=[('humans','HD','Offwhite','HUMANS hoodie Offwhite (rule: no White/Offwhite)'),('humans','SW','Offwhite','HUMANS sweatshirt Offwhite'),
 ('natural-stupidity','SW','Offwhite','NATURAL STUPIDITY sw Offwhite: "FORGET / WORK ON" gone'),('natural-stupidity','HD','Offwhite','NATURAL STUPIDITY hoodie Offwhite'),('natural-stupidity','LS','Pink','NATURAL STUPIDITY Pink'),
 ('veganism','HD','Iron Grey','VEGANISM hoodie Iron Grey (White/Offwhite only)'),('veganism','SW','Beetroot Purple','VEGANISM sw Beetroot'),('veganism','LS','Pink','VEGANISM Pink'),('diet-joke','LS','Pink','DIET JOKE Pink'),
 ('nudism','HV','Black','NUDISM Heavy Black: black text on black'),('nudism','LS','Black','NUDISM Light-Soft Black'),
 ('fedup','HD','Purple','FEDUP hoodie Purple: "Fed" invisible'),('fedup','SW','Beetroot Purple','FEDUP sw Beetroot'),('fedup','SW','Dark Blue','FEDUP sw Dark Blue'),('fedup','HV','Burgundy','FEDUP Heavy Burgundy')]
S.append(('offsale','2. On sale but should not be',
 f'<p><b>A. {sum(len(v) for v in no.values())} colours on {len(no)} products are on sale with no photo at all.</b> A customer can pick them and sees another colour. Almost all of them break your ink rules anyway: dark-ink designs (HOPE, LED ZEP, TELEFREAK, STONED, JOMO, FEDUP, GET A HELMET) on dark garments, or yellow ink (FIVE BEERS, OLD PEOPLE, MOANA, ITALIEN, FUNNY HOW, TEQUILA, SHIT, WTF, I\'M NOT JUDGEMENTAL) on Offwhite. VEGANISM is White/Offwhite only, and ANDY (white text) has no Pink.</p>'
 f'<div class="scroll"><table class="stack"><thead><tr><th>Product</th><th>Colours on sale, no photo</th></tr></thead><tbody>{rows}</tbody></table></div>'
 '<p><b>B. On sale with a photo, but they break a rule or the design does not read:</b></p>'
 +gal([card(linked(d,l,c),cap) for d,l,c,cap in breaks])+
 '<p class="fix"><b>Fix:</b> take all of A and B off sale, the same reversible way as Dark Green on 9 Dec. Offwhite versions of the yellow designs can come back later with a proper photo, if you want them.</p>'))
# 3 wrong colour
aeg=['andy','anti-stalking','anxiety','breaking-sad','capitalism','comma-sutra','crocs','dear-music','devil-inside','disappointed-but-not-surprised','divers-evolution','eww-earth','get-a-helmet','humans','if-only','illegal','im-not-judgemantal','into-resting','italien','kill-bic','lies','mixed-up','moana-chicken','mommy-issues','my-therapist','national-psychotic','need-weed','the-nicest-asshole']
aeg=[a for a in aeg if linked(a,'HD','Aegean Blue')]
beet=[('breaking-sad','HV'),('capitalism','HV'),('comma-sutra','HV'),('need-weed','HV'),('wish-you-were-beer','HV'),('word-filter','HV'),('trust-the-process','HV')]
beet=[b for b in beet if linked(b[0],b[1],'Beetroot Purple')]
wht=['andy-the-office','divers-evolution','eww-earth','hope','im-not-judgemantal','kill-bic','mixed-up','mommy-issues','italien','reality-called','rock-paper-liquor','stranger-shit','uncle-wes','wish-you-were-beer']
wht=[w for w in wht if linked(w,'HV','White')]
other=[('illegal','HD','Iron Grey','ILLEGAL hoodie "Iron Grey" = olive green'),('must-be-ai','RF','Burgundy','MUST BE AI Regular "Burgundy" = raspberry red'),('c-o-d','HD','Aegean Blue','C-O-D hoodie "Aegean" = navy'),
 ('comma-sutra','LS','Pink','COMMA SUTRA Pink = hot pink'),('fail','LS','Pink','FAIL Pink = coral'),('grumpy-owl','LS','Pink','GRUMPY OWL Pink = salmon'),('comma-sutra','SW','Beetroot Purple','COMMA SUTRA sw Beetroot = light purple')]
S.append(('colour','3. The photo shows a different colour from the one the customer buys',
 f'<p>These photos are linked to a colour, so a customer who picks that colour sees them. Most are old Placeit/AI photos from before the redo. The garment colour in the photo is not what we sell.</p>'
 f'<h3>"Aegean Blue" hoodie shown as a royal blue hoodie: {len(aeg)} hoodies</h3>'
 +gal([card(linked(a,'HD','Aegean Blue'),a) for a in aeg])+
 '<p class="note">Our Aegean Blue is the dark teal in the new MIDDLE FINGERS / DUCK / BOOOOOBS photos.</p>'
 f'<h3>"Beetroot Purple" Heavy tee shown as bright purple or magenta: {len(beet)}</h3>'
 +gal([card(linked(b,l,'Beetroot Purple'),b) for b,l in beet])+
 f'<h3>"White" Heavy and Light-Soft tee shown as beige or cream: {len(wht)} designs, both lines</h3>'
 +gal([card(linked(w,'HV','White'),w) for w in wht])+
 '<h3>Other wrong colours</h3>'+gal([card(linked(d,l,c),cap) for d,l,c,cap in other])+
 f'<p class="fix"><b>Fix:</b> redo these {len(aeg)+len(beet)+2*len(wht)+len(other)} photos with the method approved on 9 Dec (one real-looking photo per colour, real artwork, measured placement, mixed male/female models). This is the same job as the pending tee redo, in batches with a sheet for you to check before anything goes live.</p>'))
# 4 clutter
ex=0;np_=0
for p in P:
    m=[x['id'] for x in p['media']['nodes']]
    link=set(x for v in p['colours'].values() if v['sale'] for x in v['media'])
    k=len([x for i,x in enumerate(m) if i>0 and x not in link]);ex+=k;np_+=bool(k)
dw=['46192828252329','46193130471593','46193130504361','46193130537129','46193130569897','46193130602665','46193130635433','46193130668201']
lh=['46193163862185','46193163894953','46193163927721','46193163960489','46193164026025','46193164091561','46193164124329','46193164157097']
S.append(('clutter','4. Galleries full of other garments and colours we don\'t sell',
 f'<p><b>{ex:,} of the 4,634 photos ({round(ex/4634*100)}%) are on {np_} of the 416 product pages but belong to no colour you sell.</b> Customers swipe through them. They include tee photos on hoodie pages, hoodies on tee pages, colours we don\'t sell (green, red, mustard, mint, sky blue, salmon, brown, magenta hoodies and tees) and duplicate male + female photos of the same colour, which breaks the one-photo-per-colour rule.</p>'
 '<h3>Example: DWIGHT ("Ah, humor") hoodie page shows tees in salmon, mint, sky blue, mustard</h3>'+gal([card(m,'') for m in dw])+
 '<h3>Example: LIES hoodie page shows old tee mockups (incl. Dark Green + Pink tees)</h3>'+gal([card(m,'') for m in lh])+
 '<p class="fix"><b>Fix:</b> on every hoodie, sweatshirt and tee page, keep the cover + the one photo of each colour on sale and remove the rest (a copy of every removed photo is saved first, so it can be undone). One exception to confirm with you: your own real photos (Placeit) that were left in on purpose, such as the older MIDDLE FINGERS ones. I will list those separately before deleting anything.</p>'))
# 5 size / odd
odd=[('devil-inside','HV','Black','DEVIL INSIDE tee: print far too big'),('devil-inside','LS','Burgundy','DEVIL INSIDE Light-Soft Burgundy: too big'),('led-zep','HD','Offwhite','LED ZEP hoodie: print too big'),('led-zep','HV','White','LED ZEP tee: print too big'),
 ('humans','HV','Burgundy','Flat tee held up to the sky (also LIES, NATIONAL, PARANOID, REALITY Burgundy)'),('sorry-princess','HV','Black','SORRY PRINCESS: back print on Black/Burgundy/White'),('sorry-princess','HV','Beetroot Purple','...but front print on Beetroot/Aegean'),('stoned','SW','Black','STONED sweatshirt: back print on darks, front on Offwhite'),('stranger-shit','HV','Burgundy','STRANGER SHIT Burgundy: cropped, no person')]
S.append(('odd','5. Wrong size, wrong side, odd photos',gal([card(linked(d,l,c),cap) for d,l,c,cap in odd])+'<p class="fix"><b>Fix:</b> replace them in the same redo batches as section 3.</p>'))
# 6 contrast
con=[('old-people','HV','White','OLD PEOPLE White'),('moana-chicken','HV','White','MOANA White'),('disappointed-but-not-surprised','HD','Offwhite','DISAPPOINTED hoodie Offwhite'),('stop-wars','SW','Offwhite','STOP WARS sw Offwhite'),('trust-the-process','SW','Offwhite','TRUST THE PROCESS sw Offwhite'),('i-love-your-personality','HD','Offwhite','I LOVE YOUR PERSONALITY Offwhite'),
 ('jomo','HD','Black','JOMO hoodie Black'),('hope','SW','Dark Green','HOPE sw Dark Green'),('mood-swings','SW','Dark Green','MOOD sw Dark Green'),('pumba','SW','Dark Green','PUMBA sw Dark Green'),('serious-lee','SW','Dark Green','SERIOUS LEE sw Dark Green'),('get-a-helmet','SW','Black','GET A HELMET sw Black')]
S.append(('contrast','6. Weak contrast: your call',
 '<p>Not a rule break by the letter, but the print is hard to read: yellow or light ink on White/Offwhite, and dark ink on dark hoodies/sweatshirts (your no-dark rule covers tees only). Also on the same list: MY THERAPIST, I\'M NOT JUDGEMENTAL and TEQUILA on White/Offwhite.</p>'
 +gal([card(linked(d,l,c),cap) for d,l,c,cap in con])+
 '<p class="fix"><b>Your decision:</b> keep these as they are, take them off sale, or redo them.</p>'))
S.append(('spell','7. Spelling',
 '<p><b>No misspellings found in the printed designs.</b> I read all 82 tee artworks plus every cover. ITALIEN, SERIOUS LEE, COMMA SUTRA, "mixed drinks about feelings", PUMBA etc. are the intended puns. Three product <i>web addresses</i> have typos (im-not-judgemantal, tequla, i-choose-violance). Customers only see them in the URL, and changing them would break old links and ads, so I suggest leaving them.</p>'))
SHORT={'lies':'LIES','offsale':'Off sale','colour':'Wrong colour','clutter':'Galleries','odd':'Size & odd','contrast':'Contrast','spell':'Spelling'}
nav=''.join(f'<a href="#{k}">{SHORT[k]}</a>' for k,t,_ in S)
body=''.join(f'<section class="band" id="{k}"><div class="in"><h2>{t}</h2>{c}</div></section>' for k,t,c in S)
tpl=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tpl.html')).read()
out=tpl.replace('{{NAV}}',nav).replace('{{BODY}}',body).replace('{{EXTRA}}',f'{ex:,}').replace('{{NOIMG}}',str(sum(len(v) for v in no.values())))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'audit.html'),'w').write(out)
print('ok',len(out)//1024,'KB',len(aeg),len(beet),len(wht))
