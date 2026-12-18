"""10 original comedy tracks (synthesised = no licence risk). Each: scroll-stop sound at 0 s, a styled groove,
a build into the reveal, a big hit exactly on the reveal, a brighter groove after, and a button ending.
Usage: python3 music2.py <style> <reveal_s> <total_s> <out.wav>"""
import sys, wave, numpy as np
ST, R, TOT, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
SR=44100; N=int(SR*TOT); mix=np.zeros(N+SR*4); rng=np.random.default_rng(abs(hash(ST))%999)
def tt(d): return np.arange(int(SR*d))/SR
def put(sig,at,g=1.0):
    i=int(round(at*SR)); 
    if i<0: sig=sig[-i:]; i=0
    if i>=len(mix): return
    n=min(len(sig),len(mix)-i); mix[i:i+n]+=sig[:n]*g
hz=lambda n: 440*2**((n-69)/12)
def env(d,a=0.005,dec=6): t=tt(d); return np.minimum(1,t/a)*np.exp(-t*dec)
def lp(x,k=3):
    for _ in range(k): x=np.convolve(x,np.ones(3)/3,'same')
    return x
# ---------- instruments
def pluck(f,d=0.3,damp=0.996,bright=1.0):
    n=int(SR*d); p=max(2,int(SR/f)); buf=rng.uniform(-1,1,p)*bright; y=np.empty(0); out=[]
    while sum(len(o) for o in out)<n:
        out.append(buf.copy()); buf=0.5*(buf+np.roll(buf,-1))*damp
    y=np.concatenate(out)[:n]; return y*env(d,0.001,4)
def saw(f,d,h=10,vib=0): t=tt(d); ph=2*np.pi*f*t*(1+vib*np.sin(2*np.pi*6*t)); return sum(np.sin(k*ph)/k for k in range(1,h+1))
def square(f,d,duty=0.5): t=tt(d); return np.where((f*t)%1<duty,1.0,-1.0)
def brass(fs,d=0.8): return sum(saw(f,d,10,0.003) for f in fs)/len(fs)*env(d,0.02,2.2)
def kazoo(f,d): t=tt(d); x=saw(f,d,14,0.012); return lp(x,2)*np.minimum(1,t/0.03)*np.exp(-t*2.5)
def piano(f,d=0.6): t=tt(d); return (sum(np.sin(2*np.pi*f*k*t*(1+0.0004*k*k))*np.exp(-t*(2+k*1.5))/k for k in range(1,8))+0.5*np.sin(2*np.pi*f*1.003*t)*np.exp(-t*3))
def vibes(f,d=0.7): t=tt(d); return (np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*f*4*t)*np.exp(-t*8))*np.exp(-t*3)*(1+0.3*np.sin(2*np.pi*5*t))
def chip(f,d=0.12,duty=0.25): return square(f,d,duty)*env(d,0.002,10)*0.5
def tuba(f,d=0.3): t=tt(d); return sum(np.sin(2*np.pi*f*k*t)/k**1.3 for k in range(1,7))*np.minimum(1,t/0.02)*np.exp(-t*7)
def slap(f,d=0.28): t=tt(d); return (np.tanh(3*sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,6)))*np.exp(-t*9))
def kick(): t=tt(.3); return np.sin(2*np.pi*(45+90*np.exp(-t*35))*t)*np.exp(-t*9)
def snare(): t=tt(.18); return (rng.normal(0,1,len(t))*0.7+np.sin(2*np.pi*190*t))*np.exp(-t*22)
def hat(): t=tt(.05); return np.diff(rng.normal(0,1,len(t)),prepend=0)*np.exp(-t*90)
def clap(): t=tt(.15); x=rng.normal(0,1,len(t))*np.exp(-t*30); return np.diff(x,prepend=0)
def block(f=950): t=tt(.06); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.6*t))*np.exp(-t*70)
def cowbell(): t=tt(.25); return (square(560,.25)+square(845,.25))*np.exp(-t*12)*0.3
def crash(d=1.6): t=tt(d); return np.diff(rng.normal(0,1,len(t)),prepend=0)*np.exp(-t*3)
# ---------- fx
def whistle(f0,f1,d): t=tt(d); f=f0*(f1/f0)**(t/d)*(1+0.02*np.sin(2*np.pi*7*t)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/0.04)*np.minimum(1,(d-t)/0.03)
def boing(f=180,d=0.6): t=tt(d); f=f*(1+0.5*np.exp(-t*4)*np.sin(2*np.pi*14*t)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*4)
def scratch(d=0.45): t=tt(d); s=np.sin(2*np.pi*3*t); x=rng.normal(0,1,len(t)); y=np.zeros_like(x)
def scratch(d=0.45):
    t=tt(d); sp=np.abs(np.sin(2*np.pi*2.2*t)); f=300+1800*sp; ph=np.cumsum(f)/SR
    return (np.sin(2*np.pi*ph)*0.5+np.diff(rng.normal(0,1,len(t)),prepend=0)*sp*0.6)*np.minimum(1,(d-t)/0.05)
def bonk(): t=tt(.25); return np.sin(2*np.pi*(520*np.exp(-t*6))*t)*np.exp(-t*14)
def riser(d): t=tt(d); x=np.diff(rng.normal(0,1,len(t)),prepend=0); return x*(t/d)**2*0.6
def airhorn(d=0.7): t=tt(d); return np.tanh(2.5*sum(saw(f,d,8) for f in (466,587,698))/3)*np.minimum(1,t/0.01)*np.exp(-t*1.2)
def gong(d=1.8): t=tt(d); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(1+i)) for i,f in enumerate((110,181,263,347,522)))*np.minimum(1,t/0.01)/2
def trombone_wah(): # 'wah wah' sad trombone style down-slide, used as a comic sting
    out=[]; 
    for n,d in ((58,0.35),(57,0.35),(56,0.35),(55,0.9)):
        t=tt(d); f=hz(n)*(1+0.03*np.sin(2*np.pi*5*t)*(t>0.4)); x=lp(np.sin(np.cumsum(2*np.pi*f/SR))+0.5*np.sin(2*np.cumsum(2*np.pi*f/SR)),2)
        out.append(x*np.minimum(1,t/0.04)*np.minimum(1,(d-t)/0.05))
    return np.concatenate(out)
# ---------- styles: (bpm, lead instrument, bass, drums, pre-scale minor?, motif A, motif B, hook fx, reveal fx)
# motifs: 8 eighth-note steps per bar, 2 bars, semitone offsets from key root (None = rest)
S={
 'sneaky':   dict(bpm=120,key=62,lead='pluck',bass='tuba', dr='block', A=[[0,None,-5,None,0,3,2,0],[-1,None,-5,None,-1,2,0,None]], B=[[12,None,16,19,16,None,12,None],[14,None,11,7,14,None,None,None]], hook='bonk', hit='tada'),
 'circus':   dict(bpm=150,key=65,lead='kazoo',bass='tuba', dr='oompah',A=[[7,6,7,None,7,6,7,None],[8,7,8,None,12,11,8,None]], B=[[12,11,12,16,14,12,11,12],[7,None,9,None,11,None,12,None]], hook='boing', hit='crashbrass'),
 'spy':      dict(bpm=132,key=64,lead='surf', bass='slap', dr='beat', A=[[0,None,0,1,0,None,3,2],[0,None,0,1,0,None,-1,-2]], B=[[12,10,7,10,12,None,15,12],[10,7,5,7,10,None,None,None]], hook='scratch',hit='gong'),
 'chiptune': dict(bpm=144,key=60,lead='chip', bass='chipb',dr='chip', A=[[0,7,12,7,3,7,12,7],[-2,5,10,5,2,5,10,5]], B=[[12,16,19,24,19,16,12,16],[14,17,21,26,21,17,14,None]], hook='coin', hit='powerup'),
 'ragtime':  dict(bpm=126,key=67,lead='piano',bass='tuba', dr='block', A=[[4,None,3,4,7,None,4,None],[2,None,1,2,5,None,2,None]], B=[[12,None,9,12,16,14,12,9],[7,9,11,12,None,7,None,None]], hook='bonk', hit='tada'),
 'kazooparty':dict(bpm=138,key=62,lead='kazoo',bass='slap', dr='beat', A=[[0,None,0,2,3,None,0,None],[-2,None,-2,0,2,None,-2,None]], B=[[7,9,11,12,11,9,7,None],[5,7,9,7,5,None,2,None]], hook='airhorn',hit='airhorn'),
 'lounge':   dict(bpm=104,key=65,lead='vibes',bass='slap', dr='brush',A=[[7,None,None,4,None,None,2,None],[0,None,None,-1,None,None,-3,None]], B=[[12,None,11,9,None,7,9,None],[11,None,9,7,None,None,None,None]], hook='scratch',hit='wahwah'),
 'hoedown':  dict(bpm=160,key=67,lead='banjo',bass='tuba', dr='oompah',A=[[0,4,7,4,0,4,7,12],[-1,2,7,2,-1,2,7,11]], B=[[12,11,12,14,16,14,12,11],[9,7,9,11,12,None,7,None]], hook='boing', hit='tada'),
 'funk':     dict(bpm=112,key=64,lead='clav', bass='slap', dr='beat', A=[[0,None,3,None,5,6,7,None],[10,None,7,None,5,3,0,None]], B=[[12,None,12,15,None,12,10,12],[7,None,10,None,12,None,None,None]], hook='scratch',hit='crashbrass'),
 'marching': dict(bpm=116,key=60,lead='brass',bass='tuba', dr='march',A=[[0,None,0,0,3,None,0,None],[7,None,5,None,3,2,0,None]], B=[[12,None,12,12,16,None,12,None],[19,None,17,None,16,14,12,None]], hook='bonk', hit='gongbrass'),
}[ST]
b=60/S['bpm']; key=S['key']; bar=4*b
def lead(n,d):
    f=hz(n); L=S['lead']
    if L=='pluck': return pluck(f,d*1.4)*0.6
    if L=='kazoo': return kazoo(f,d*0.95)*0.45
    if L=='surf':  t=tt(d*1.6); return pluck(f,d*1.6,0.998)*(1+0.25*np.sin(2*np.pi*6*t))*0.6
    if L=='chip':  return chip(f,d*0.9,0.25)*0.7
    if L=='piano': return piano(f,d*1.6)*0.35
    if L=='vibes': return vibes(f,d*2.5)*0.5
    if L=='banjo': return pluck(f,d*1.2,0.99,1.0)*0.65
    if L=='clav':  return np.tanh(2*pluck(f,d*0.9,0.98))*0.45
    if L=='brass': return brass([f],d*0.9)*0.4
def bass(n,d):
    f=hz(n); B=S['bass']
    if B=='tuba': return tuba(f,d)*0.75
    if B=='slap': return slap(f,d)*0.55
    if B=='chipb':return square(f,d,0.5)*env(d,0.002,6)*0.3
def drums(t0,hot):
    D=S['dr']
    for j in range(8):
        at=t0+j*b/2
        if D=='block':
            if j%2: put(block(1100 if j%4==1 else 850),at,0.16)
        elif D=='oompah':
            if j in (2,6): put(snare(),at,0.18)
            if j%2==1: put(hat(),at,0.12)
        elif D=='beat':
            if j in (0,3,5) : put(kick(),at,0.6)
            if j in (2,6): put(clap(),at,0.35)
            put(hat(),at,0.1)
            if ST=='kazooparty' and j in (1,5): put(cowbell(),at,0.25)
        elif D=='chip':
            if j in (0,4): put(square(60,.08)*env(.08,.001,30)*.4,at)
            if j in (2,6): put(rng.normal(0,1,int(SR*.06))*env(.06,.001,40)*.3,at)
        elif D=='brush':
            put(rng.normal(0,1,int(SR*.12))*env(.12,.02,18)*.08,at)
            if j in (0,5): put(kick(),at,0.3)
        elif D=='march':
            if j in (0,4): put(kick(),at,0.5)
            put(snare(),at,0.12 if j%2 else 0.22)
    if hot: put(riser(bar),t0,0.25)
CH=[[0,4,7],[-5,-1,2]] if ST not in ('spy','funk','kazooparty','sneaky','marching') else [[0,3,7],[-5,-1,2]]
def section(t0,end,motifs,shift,hotlast):
    k=0
    while t0+bar<=end+1e-6:
        m=motifs[k%2]
        for j,n in enumerate(m):
            if n is not None: put(lead(key+n+shift,b/2),t0+j*b/2)
        r=key-24+(0 if k%2==0 else -5)
        put(bass(r,b*0.9),t0); put(bass(r+7,b*0.9),t0+2*b)
        if S['bass']=='slap': put(bass(r+12,b*0.4),t0+1.5*b,0.7); put(bass(r,b*0.4),t0+3.5*b,0.8)
        for j in (1,3):
            ch=[key+x+(CH[k%2][0]*0) for x in CH[k%2]]
            put(sum(pluck(hz(n),0.12,0.99) for n in ch)/3,t0+j*b,0.22)
        drums(t0, hotlast and t0+2*bar>end)
        k+=1; t0+=bar
    return t0
# pre-reveal: bars ending exactly on R
nb=int(R//bar)+1; start=R-nb*bar
section(start,R,S['A'],0,True)
# hook at 0
H=S['hook']
if H=='bonk': put(bonk(),0.02,0.9); put(bonk(),0.22,0.6)
if H=='boing': put(boing(),0.0,0.8)
if H=='scratch': put(scratch(),0.0,0.6)
if H=='coin': put(np.concatenate([chip(hz(83),.07,.5),chip(hz(88),.25,.5)]),0.0,1.2)
if H=='airhorn': put(airhorn(0.5),0.0,0.5)
# build + hit
put(whistle(500,1900,min(1.0,bar*0.5)),R-min(1.0,bar*0.5),0.16)
X=S['hit']; root=hz(key)
if X=='tada': put(brass([root,root*1.26,root*1.5,root*2],1.1),R,0.55); put(crash(),R,0.25)
if X=='crashbrass': put(brass([root,root*1.26,root*1.5],0.9),R,0.5); put(crash(),R,0.35); put(kick(),R,0.8)
if X=='gong': put(gong(),R,0.7); put(crash(),R,0.15)
if X=='powerup': put(np.concatenate([chip(hz(key+12+i),.04,.5) for i in range(0,25,2)]),R,1.0); put(crash(1.0),R,0.15)
if X=='airhorn': put(airhorn(0.9),R,0.55); put(kick(),R,0.9)
if X=='wahwah': put(trombone_wah(),R,0.5); put(crash(1.2),R,0.12)
if X=='gongbrass': put(gong(1.4),R,0.5); put(brass([root,root*1.26,root*1.5,root*2],1.0),R,0.45)
# post-reveal groove (+1 bar gap for the hit to ring, filled by a pickup), ends before the button
END=TOT-1.1
for j in range(4): put(lead(key+12+[7,9,11,12][j] if ST!='lounge' else key+[0,4,7,11][j],b/2),R+2*b+j*b/2,0.8)
tE=section(R+bar,END,S['B'],0,False)
# fill any gap before the button with a comic drum roll, so the button always lands ~1.15 s before the end
tB=TOT-1.15-b
if tB>tE+0.05:
    n=int((tB-tE)/(b/4))
    for i in range(n): put(snare(),tE+i*b/4,0.10+0.25*i/max(1,n))
    put(bass(key-24,tB-tE),tE,0.5)
    tE=tB
# button ending
put(bass(key-17,b*0.5),tE,0.9); put(lead(key+7,b/2),tE,0.9)
put(bass(key-24,1.1),tE+b,1.0); put(lead(key+12,0.6),tE+b,0.9); put(crash(1.2),tE+b,0.16); put(kick(),tE+b,0.6)
a=mix[:N]; a=np.tanh(1.2*a/np.abs(a).max())/np.tanh(1.2)*0.92
m=int(SR*0.2); a[-m:]*=np.linspace(1,0,m)
w=wave.open(out,'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a*32767).astype(np.int16).tobytes()); w.close()
print(ST,'ok button',round(tE+b,2),'of',TOT)
