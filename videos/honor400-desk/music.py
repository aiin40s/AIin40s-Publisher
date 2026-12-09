import numpy as np, wave, sys
sr=44100; D=15.0; n=int(sr*D); t=np.arange(n)/sr
rng=np.random.default_rng(3)
mus=np.zeros(n); sfx=np.zeros(n)
def add(buf,sig,start,g=1.0):
    i=int(start*sr); j=min(n,i+len(sig))
    if i<n: buf[i:j]+=g*sig[:j-i]
def T(d): return np.arange(int(d*sr))/sr
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
beat=1.0  # 60 BPM, one beat per checklist step (reference reel: ~62 BPM, flat level)
# soft kick on every beat
kt=T(.5); kick=np.sin(2*np.pi*(48+70*np.exp(-kt*25))*kt)*np.exp(-kt*7)
for b in np.arange(0,D,beat):
    if not (9.0<=b<11.0): add(mus,kick,b,0.55)
# shaker on the off-beats
st=T(.08); shk=np.diff(np.r_[0,rng.standard_normal(len(st))])*np.exp(-st*45)*0.05
for b in np.arange(0.5,D,beat): add(mus,shk,b)
# keys: Dmaj7 Bm7 Gmaj7 A6, two beats each, soft electric-piano tone
ch=[[146.8,185,220,277.2],[123.5,146.8,185,220],[98,123.5,146.8,185],[110,138.6,164.8,185]]
for i,b in enumerate(np.arange(0,D,2*beat)):
    seg=T(2.2); e=(1-np.exp(-seg*40))*np.exp(-seg*1.1)
    s=sum(np.sin(2*np.pi*f*2*seg)+0.25*np.sin(2*np.pi*f*4*seg)*np.exp(-seg*3) for f in ch[i%4])
    add(mus,s*e,b,0.05)
    bt=T(1.9); add(mus,np.sin(2*np.pi*ch[i%4][0]/2*bt)*np.minimum(1,bt*30)*np.exp(-bt*0.6),b,0.16)
# --- sfx: one sound per action ---
def tick():  # pen tick on a checkbox
    x=T(.05); return (np.sin(2*np.pi*3200*x)*0.5+rng.standard_normal(len(x))*0.4)*np.exp(-x*160)
def whoosh(d,up=True):
    x=rng.standard_normal(int(d*sr)); y=lp(x,12)-lp(x,60); tt=np.arange(len(x))/sr
    e=np.sin(np.pi*np.clip(tt/d,0,1))**2; return y*e
def thud():
    x=T(.4); return np.sin(2*np.pi*(70+50*np.exp(-x*30))*x)*np.exp(-x*14)+lp(rng.standard_normal(len(x)),20)*np.exp(-x*40)*0.6
def shutter():
    x=T(.12); c=lp(rng.standard_normal(len(x)),3)*np.exp(-x*90); return np.r_[c, np.zeros(int(.04*sr)), c*0.8]
def shimmer(d,f0=900):
    x=T(d); e=np.sin(np.pi*x/d)**2; return sum(np.sin(2*np.pi*f0*k*x*(1+0.15*x/d)) for k in (1,1.5,2,3))*e*0.25
def riser(d):
    x=T(d); return np.sin(2*np.pi*(200*x+400*x*x/d))*(x/d)**2*0.6+whoosh(d)*0.6
for s in (2.0,4.0,6.0,8.0): add(sfx,tick(),s,0.5)
add(sfx,whoosh(.7),2.05,1.2); add(sfx,shutter(),2.95,0.9); add(sfx,whoosh(.6),3.25,1.0); add(sfx,thud(),3.95,0.8)
add(sfx,shimmer(1.9,700),4.05,0.35)                                         # sun sweep
add(sfx,whoosh(.5),6.05,1.0); add(sfx,shimmer(1.2,1200),6.25,0.3); add(sfx,thud(),7.85,0.8)
add(sfx,riser(.5),8.05,0.6)                                                 # battery fills
add(sfx,whoosh(.55),8.5,1.8)                                                # launch
wind=lp(rng.standard_normal(int(2*sr)),40); wind*=np.sin(np.pi*np.arange(len(wind))/len(wind))
add(sfx,wind,9.0,1.6); add(sfx,whoosh(.4),10.35,2.0)                        # through the "0"
add(sfx,riser(.3),10.7,0.5); add(sfx,thud(),11.6,1.0)                       # white flash -> lands back
x=T(1.5); add(sfx,sum(np.sin(2*np.pi*f*x) for f in (587,880,1175))*np.exp(-x*2.5)*0.12,12.0)  # logo chime
# sky section: music thins out (keys only) - kicks drop back in on landing
mus*=1-0.15*((t>9.0)&(t<11.0))
out=mus if '--music-only' in sys.argv else mus+sfx
out=np.tanh(out*1.6)/1.6
out*=np.clip(t/0.05,0,1)*np.clip((D-t)/0.25,0,1)
out/=np.max(np.abs(out))*1.1
st=np.stack([out,out],1); w=wave.open(sys.argv[1],'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
print('rms per 1s dB:',[round(20*np.log10(np.sqrt(np.mean(out[i*sr:(i+1)*sr]**2))+1e-9),1) for i in range(15)])
