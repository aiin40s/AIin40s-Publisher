# Street-football groove, 96 BPM. Drums drop out for the slow motion (6.3-8.3 s video time) and come back on the goal.
import numpy as np, wave, sys
sr=44100; D=15.0; n=int(sr*D); t=np.arange(n)/sr; rng=np.random.default_rng(7)
out=np.zeros(n)
def add(sig,start,g=1.0):
    i=int(start*sr); j=min(n,i+len(sig))
    if 0<=i<n: out[i:j]+=g*sig[:j-i]
def T(d): return np.arange(int(d*sr))/sr
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
bpm=96; b=60/bpm
SLOW=(6.3,8.75)
kt=T(.4); kick=np.sin(2*np.pi*(45+90*np.exp(-kt*28))*kt)*np.exp(-kt*8)
st=T(.25); snare=(lp(rng.standard_normal(len(st)),2)*0.6+np.sin(2*np.pi*190*st)*0.5)*np.exp(-st*18)
ht=T(.05); hat=np.diff(np.r_[0,rng.standard_normal(len(ht))])*np.exp(-ht*90)*0.35
def drums_on(x): return not (SLOW[0]-0.05<=x<SLOW[1]-0.02)
for i in range(int(D/b*4)+1):
    x=i*b/4
    if x>=D: break
    if not drums_on(x): continue
    step=i%16
    if step in (0,7,10): add(kick,x,0.9)
    if step in (4,12): add(snare,x,0.55)
    if step%2==0: add(hat,x,0.5 if step%4 else 0.3)
# bass + chord stabs (Em - C - G - D)
roots=[82.4,65.4,98.0,73.4]; chords=[[164.8,196,246.9],[130.8,164.8,196],[196,246.9,293.7],[146.8,185,220]]
for bar in range(int(D/(4*b))+1):
    x0=bar*4*b; r=roots[bar%4]
    for k,(o,d) in enumerate([(0,.5),(1.5,.25),(2,.5),(3.5,.25)]):
        x=x0+o*b
        if x>=D or not drums_on(x): continue
        bt=T(d*b*1.6); add(np.sin(2*np.pi*r*bt)*np.exp(-bt*3)*np.minimum(1,bt*200),x,0.35)
    for o in (1,3):
        x=x0+o*b
        if x>=D or not drums_on(x): continue
        ct=T(.22); add(sum(np.sign(np.sin(2*np.pi*f*ct))*0.3+np.sin(2*np.pi*f*ct) for f in chords[bar%4])*np.exp(-ct*14),x,0.05)
# slow motion: dark pad + heartbeat
s0,s1=SLOW; m=(t>=s0)&(t<s1); pt=t[m]-s0
pad=sum(np.sin(2*np.pi*f*pt) for f in (82.4,123.5,164.8))*np.minimum(1,pt/0.3)*np.minimum(1,(s1-t[m])/0.1)
out[m]+=0.12*lp(pad,4)
hb=T(.3); beat=np.sin(2*np.pi*55*hb)*np.exp(-hb*16)
for x in np.arange(s0+0.1,s1-0.3,0.75): add(beat,x,0.7); add(beat,x+0.22,0.45)
# crash on the goal
ct=T(2.0); add(lp(rng.standard_normal(len(ct)),2)*np.exp(-ct*2.2),8.75,0.25)
out*=np.clip((D-t)/0.4,0,1)
out=np.tanh(out*1.3)/1.3; out/=np.abs(out).max()*1.05
w=wave.open(sys.argv[1],'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((np.stack([out,out],1)*32767).astype(np.int16).tobytes()); w.close()
