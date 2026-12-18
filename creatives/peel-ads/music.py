"""Original comedy track (synthesised, no licence issues): sneaky pizzicato + tuba oom-pah while the film is peeled,
slide-whistle rise into a brass 'ta-da' + crash exactly at the reveal, bouncy major groove after, button ending.
Usage: python3 music.py <reveal_s> <total_s> <out.wav>"""
import sys, wave, numpy as np
R, TOT, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
SR=44100; N=int(SR*TOT); mix=np.zeros(N+SR*3); rng=np.random.default_rng(7)
b=0.5  # 120 BPM; grid anchored so a bar line falls on the reveal
def tt(d): return np.arange(int(SR*d))/SR
def put(sig,at,g=1.0):
    i=int(at*SR)
    if i<0: sig=sig[-i:]; i=0
    mix[i:i+len(sig)]+=sig[:len(mix)-i]*g
def hz(n): return 440*2**((n-69)/12)
def pluck(f,d=0.35):
    n=int(SR*d); p=max(2,int(SR/f)); buf=rng.uniform(-1,1,p); y=np.zeros(n)
    for i in range(n):
        y[i]=buf[i%p]; buf[i%p]=0.5*(buf[i%p]+buf[(i+1)%p])*0.996
    return y*np.exp(-tt(d)*6)
def tuba(f,d=0.32):
    t=tt(d); s=sum(np.sin(2*np.pi*f*k*t)/k**1.3 for k in range(1,7))
    return s*np.minimum(1,t/0.02)*np.exp(-t*7)
def block(f=900):
    t=tt(.06); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.6*t))*np.exp(-t*70)
def brass(fs,d=0.9):
    t=tt(d); env=np.minimum(1,t/0.015)*(0.55+0.45*np.exp(-t*5))*np.exp(-t*1.6)
    return sum(sum(np.sin(2*np.pi*f*k*t*(1+0.003*np.sin(2*np.pi*5.5*t)))/k for k in range(1,11)) for f in fs)/len(fs)*env
def crash(d=1.6):
    t=tt(d); x=rng.normal(0,1,len(t)); x=np.diff(x,prepend=0); return x*np.exp(-t*3)
def whistle(f0,f1,d):
    t=tt(d); f=f0*(f1/f0)**(t/d); f=f*(1+0.02*np.sin(2*np.pi*7*t))
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/0.05)*np.minimum(1,(d-t)/0.03)
# --- sneaky section (D minor), bars ending at the reveal
sneak=[[62,None,57,None,62,65,64,62],[61,None,57,None,61,64,62,None]]
bass_s=[(38,45),(45,40)]; chords_s=[[62,65,69],[61,64,67]]
start=R-4*2*b*2  # 4 bars before the reveal (may start <0: clipped)
k=0; t0=start
while t0+4*b<=R+1e-6:
    bar=k%2
    for j,n in enumerate(sneak[bar]):
        if n: put(pluck(hz(n),0.22),t0+j*b/2,0.55)
    put(tuba(hz(bass_s[bar][0])),t0,0.7); put(tuba(hz(bass_s[bar][1])),t0+2*b,0.7)
    for j in (1,3): put(sum(pluck(hz(n),0.15) for n in chords_s[bar])/3,t0+j*b,0.35)
    for j in range(8):
        if j%2: put(block(1100 if j%4==1 else 850),t0+j*b/2,0.18)
    k+=1; t0+=4*b
# tension: slide whistle into the reveal
put(whistle(500,1900,1.1),R-1.1,0.22)
# reveal: ta-da + crash
put(brass([hz(62),hz(66),hz(69),hz(74)],1.2),R,0.55); put(crash(),R,0.25)
put(tuba(hz(38),0.6),R,0.8)
# bouncy major after the reveal
mel=[[74,None,78,81,78,None,74,None],[76,None,73,69,76,None,None,None]]
bass_m=[(38,45),(45,40)]; ch_m=[[62,66,69],[61,64,67]]
t0=R+4*b; k=0
END=TOT-0.9
while t0+4*b<=END+1e-6:
    bar=k%2
    for j,n in enumerate(mel[bar]):
        if n: put(pluck(hz(n),0.25),t0+j*b/2,0.5)
    put(tuba(hz(bass_m[bar][0])),t0,0.7); put(tuba(hz(bass_m[bar][1])),t0+2*b,0.7)
    for j in (1,3): put(sum(pluck(hz(n),0.15) for n in ch_m[bar])/3,t0+j*b,0.33)
    for j in range(8):
        if j%2: put(block(),t0+j*b/2,0.14)
    k+=1; t0+=4*b
# fill the 2 beats between reveal stab and groove with a cheeky pickup
for j,n in enumerate([69,71,73,None,74,None,73,71]): 
    if n: put(pluck(hz(n),0.2),R+b*2+j*b/4,0.45)
# button ending: 'da-dum'
put(tuba(hz(45),0.25),t0,0.8); put(pluck(hz(69),0.2),t0,0.5)
put(tuba(hz(38),0.7),t0+b,0.9); put(brass([hz(62),hz(66),hz(69)],0.8),t0+b,0.4); put(block(700),t0+b,0.3)
a=mix[:N]; a=a/np.abs(a).max()*0.9
fd=np.ones(N); m=int(SR*0.25); fd[-m:]=np.linspace(1,0,m); a*=fd
w=wave.open(out,'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a*32767).astype(np.int16).tobytes()); w.close()
print('ok',out,'button at',round(t0+b,2))
