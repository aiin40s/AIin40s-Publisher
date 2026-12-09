import numpy as np, wave, sys
sr=44100; D=32.0; n=int(sr*D); t=np.arange(n)/sr
out=np.zeros(n)
bpm=120; beat=60/bpm
rng=np.random.default_rng(1)
def env(x,a,d): return np.where(x<a,x/a,np.exp(-(x-a)/d))
def add(sig,start):
    i=int(start*sr); j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]
# kick (starts at the reveal, 3.4s), stops at 31
k_t=np.arange(int(.35*sr))/sr
kick=np.sin(2*np.pi*(50+90*np.exp(-k_t*30))*k_t)*np.exp(-k_t*9)*0.9
b=3.5
while b<31.0:
    add(kick,b); b+=beat
# hats on offbeats from 7s
h_t=np.arange(int(.06*sr))/sr
hat=rng.standard_normal(len(h_t))*np.exp(-h_t*80)*0.12
hat=np.diff(np.concatenate([[0],hat]))*3
b=7.0+beat/2
while b<30.5:
    add(hat,b); b+=beat
# pad: chord progression (Am F C G) with slow attack
chords=[[220,261.6,329.6],[174.6,220,261.6],[261.6/2*2,329.6,392],[196,246.9,293.7]]
pad=np.zeros(n)
for ci in range(int(D/(beat*4))+1):
    s=ci*beat*4; e=s+beat*4; m=(t>=s)&(t<e)
    for f in chords[ci%4]:
        pad[m]+=np.sin(2*np.pi*f*t[m])+0.3*np.sin(2*np.pi*f*2.003*t[m])
pad*=0.05*np.clip(t/2.5,0,1)
# sub bass following root
bass=np.zeros(n)
for ci in range(int(D/(beat*4))+1):
    s=ci*beat*4; e=s+beat*4; m=(t>=s)&(t<e)
    f=chords[ci%4][0]/2
    bass[m]=np.sin(2*np.pi*f*t[m])
bass*=0.18*(t>3.4)
out+=pad+bass
# riser into the impact (2.6s) and whooshes at scene cuts
def whoosh(dur,amp):
    x=rng.standard_normal(int(dur*sr)); tt=np.arange(len(x))/sr
    # crude lowpass sweep via moving average of varying width
    y=np.convolve(x,np.ones(30)/30,'same')
    e=np.sin(np.pi*np.clip(tt/dur,0,1))**2
    return y*e*amp
add(whoosh(1.2,1.4),1.45)
for c in [3.25,6.85,10.85,14.05,17.85,21.45,24.65,27.65]:
    add(whoosh(.5,1.1),c)
# impact at 2.6
i_t=np.arange(int(1.2*sr))/sr
imp=(np.sin(2*np.pi*(40+60*np.exp(-i_t*8))*i_t)*1.0+rng.standard_normal(len(i_t))*0.25*np.exp(-i_t*20))*np.exp(-i_t*3)
add(imp,2.58)
# soft ticks for counters
tk_t=np.arange(int(.02*sr))/sr; tick=np.sin(2*np.pi*2400*tk_t)*np.exp(-tk_t*300)*0.08
for s,e,c in [(0.15,1.5,18),(12.4,13.4,8),(15.0,16.4,14),(18.4,20.4,16)]:
    for x in np.linspace(s,e,c): add(tick,x)
# master: fade out last 1.2s
out*=np.clip((D-t)/1.2,0,1)
out/=np.max(np.abs(out))*1.12
st=np.stack([out,out],1)
w=wave.open(sys.argv[1],'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close(); print('ok')
