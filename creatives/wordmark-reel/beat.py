"""Self-made 120 bpm beat (no licensed music): kick on beats, clap on 2/4, hats on 8ths, sub bass, impact at the end card."""
import numpy as np, wave, sys
SR=44100; DUR=15.0; BPM=120; b=60/BPM; N=int(SR*DUR); out=np.zeros(N)
t=lambda d: np.arange(int(SR*d))/SR
rng=np.random.default_rng(1)
def add(sig,at):
    i=int(at*SR); j=min(N,i+len(sig)); out[i:j]+=sig[:j-i]
kick=np.sin(2*np.pi*(45+90*np.exp(-t(.35)*30))*t(.35))*np.exp(-t(.35)*9)
clap=rng.normal(0,1,len(t(.18)))*np.exp(-t(.18)*22); clap=np.convolve(clap,np.ones(3)/3,'same')
hat=rng.normal(0,1,len(t(.05))); hat=np.diff(hat,prepend=0)*np.exp(-t(.05)*90)
notes=[55,55,65.4,49]  # A1 A1 C2 G1, one per bar
for k in range(int(DUR/b)):
    at=k*b
    if at>=12.0 and at<12.5: continue
    add(kick*0.9,at)
    if k%2==1: add(clap*0.35,at)
    add(hat*0.18,at); add(hat*0.12,at+b/2)
    f=notes[(k//4)%4]; sub=np.sin(2*np.pi*f*t(b*0.9))*np.minimum(1,t(b*0.9)*40)*np.exp(-t(b*0.9)*2)
    add(sub*0.45,at)
imp=np.sin(2*np.pi*(30+200*np.exp(-t(1.2)*6))*t(1.2))*np.exp(-t(1.2)*2.5)+rng.normal(0,.3,len(t(1.2)))*np.exp(-t(1.2)*5)
add(imp*0.9,12.0)
rise=rng.normal(0,1,len(t(1.0)))*np.linspace(0,1,len(t(1.0)))**2*0.25; add(rise,11.0)
fade=np.ones(N); fade[-int(SR*0.6):]=np.linspace(1,0,int(SR*0.6)); out*=fade
out=out/np.abs(out).max()*0.89
w=wave.open(sys.argv[1],'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
