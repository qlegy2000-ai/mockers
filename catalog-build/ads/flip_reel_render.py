import json, numpy as np, subprocess, sys
from PIL import Image, ImageFilter, ImageDraw, ImageFont
from scipy import ndimage as ndi
L = json.load(open('src.json'))
W, H, FPS, BEAT = 1080, 1920, 24, 4          # hard cut every 4 frames (1/6 s), like the reference
IW, IH = int(W*0.82), int(H*0.82); IX, IY = (W-IW)//2, int(H*0.085)
LOOKS = [[38,46],[39,48],[40,49],[41,50],[47,29],[42,51],[43,53],[44,54],[45,55],[52,34]]  # one colour per look
def grad():
    y = np.linspace(0,1,IH)[:,None]; x = np.linspace(0,1,IW)[None,:]
    top, bot = np.array([112,108,104]), np.array([196,191,184])
    t = np.clip(y*0.85 + (1-x)*0.15, 0, 1)[...,None]
    return top*(1-t) + bot*t
G = grad()
def load(i):
    im = np.asarray(Image.open('src/'+L[i][3]).convert('RGB')).astype(float)
    h, w = im.shape[:2]; corner = np.median(np.concatenate([im[:20,:20].reshape(-1,3), im[:20,-20:].reshape(-1,3)]),0)
    fg = np.abs(im-corner).sum(-1) > 45
    rows = fg[int(h*.35):int(h*.7)]; cx = np.average(np.arange(w), weights=rows.sum(0)+1e-3)
    white = False   # v3: keep the original studio background (keying left halos in hair)
    if white:   # swap the pure-white studio for the reference's grey gradient (border-connected near-white only)
        bgm = (im.min(-1) > 238); lab, _ = ndi.label(bgm)
        border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:,0], lab[:,-1]]))) - {0}
        m = np.isin(lab, list(border)).astype(float); m = ndi.gaussian_filter(m, 1.2)[...,None]
        gy = np.linspace(0,1,h)[:,None,None]; gb = np.array([112,108,104])*(1-gy*.85) + np.array([196,191,184])*gy*.85
        im = im*(1-m) + gb*m
    return Image.fromarray(im.clip(0,255).astype(np.uint8)), cx/w
def crop(img, cxr, zoom, cy):
    w, h = img.size; ch = h/zoom; cw = ch*IW/IH
    if cw > w: cw = w; ch = cw*IH/IW
    x0 = min(max(cxr*w - cw/2, 0), w-cw); y0 = min(max(cy*h - ch/2, 0), h-ch)
    return img.crop((int(x0), int(y0), int(x0+cw), int(y0+ch))).resize((IW, IH), Image.LANCZOS)
SHOTS = [(1.0,.5),(1.22,.48),(1.4,.46),(1.22,.5)]   # full, medium, close (print), medium
frames = []
for a, b in LOOKS:
    ims = [load(a), load(b)]
    seq = [(0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(0,3),(1,3)]
    bg_src = ims[0][0]
    w, h = bg_src.size
    bh = h*0.8; bw = bh*W/H; bx = (w-bw)/2; by = h*0.1
    bg = bg_src.crop((int(bx), int(by), int(bx+bw), int(by+bh))).resize((W,H)).filter(ImageFilter.GaussianBlur(28))
    bg = Image.eval(bg, lambda v: int(v*0.82))
    for k, s in seq:
        img, cx = ims[k]; z, cy = SHOTS[s]
        f = bg.copy(); f.paste(crop(img, cx, z, cy), (IX, IY)); frames.append(f)
# end card: black, logo types in letter by letter
font = ImageFont.truetype('../vase/fonts/fontsource-montserrat/files/montserrat-latin-700-normal.woff', 58)
small = ImageFont.truetype('../vase/fonts/fontsource-montserrat/files/montserrat-latin-500-normal.woff', 26)
word = 'MOCKERS'
def card(n, sub=False):
    f = Image.new('RGB', (W,H), 'black'); d = ImageDraw.Draw(f); t = word[:n]
    tw = sum(d.textlength(c, font=font) for c in word) + 22*(len(word)-1); x = (W-tw)/2
    for c in t: d.text((x, H/2), c, font=font, fill='white', anchor='lm'); x += d.textlength(c, font=font)+22
    if sub: d.text((W/2, H/2+70), 'W I N T E R   2 6', font=small, fill=(200,200,200), anchor='mm')
    return f
out = [f for f in frames for _ in range(BEAT)]
for n in range(1, len(word)+1): out += [card(n)]*3
out += [card(len(word), True)]*int(FPS*2.2)
p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
     '-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-movflags','+faststart','mockers_flip_v3.mp4'], stdin=subprocess.PIPE)
for f in out: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print(len(out)/FPS, 's')
frames[0].save('f_a.jpg'); frames[2].save('f_b.jpg'); frames[45].save('f_c.jpg')
