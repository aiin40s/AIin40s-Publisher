import numpy as np,json,wave,sys
sr=44100;T=json.load(open('timing.json'));D=T[-1]['end']+1.6;n=int(D*sr);t=np.arange(n)/sr
ts=lambda i:T[i]['start']
def lp(x,a):  # one-pole lowpass
    y=np.empty_like(x);s=0.0
    for i in range(0,len(x),1): s+=a*(x[i]-s);y[i]=s
    return y
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
bar=60/66*4
pad=np.zeros(n)
for k in range(int(D/bar)+2):
    c=chords[k%4];a=int(k*bar*sr);b=min(n,int((k+1)*bar*sr)+int(0.6*sr))
    if a>=n:break
    tt=np.arange(b-a)/sr;env=np.minimum(1,tt/1.2)*np.minimum(1,(b-a-np.arange(b-a))/sr/0.6)
    for m in c+[c[0]-12]:
        f=440*2**((m-69)/12)
        for d in(-0.15,0.15):pad[a:b]+=env*np.sin(2*np.pi*f*(1+d/100)*tt)*0.12
# piano arpeggio notes
pn=np.zeros(n)
for k in range(int(D/(bar/4))+1):
    c=chords[int(k/4)%4];m=c[[0,1,2,1][k%4]]+12;a=int(k*bar/4*sr)
    if a>=n:break
    L=min(n-a,int(2.5*sr));tt=np.arange(L)/sr;f=440*2**((m-69)/12)
    pn[a:a+L]+=np.exp(-tt*2.2)*(np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt))*0.18
# arrangement: quiet start, arp from 'ten years', drop at 'not ready', build after 'something is wrong', swell at end
g_p=np.interp(t,[0,ts(2),ts(7),ts(7)+0.2,ts(8),ts(12),ts(13),ts(19),ts(21),D],[0.5,0.7,0.7,0.15,0.6,0.7,0.35,0.8,1.0,0.9])
g_n=np.interp(t,[0,ts(2)-0.1,ts(2),ts(7),ts(7)+0.2,ts(8),ts(12),ts(12)+0.2,ts(13),ts(19),D],[0,0,0.6,0.6,0,0.7,0.7,0,0.6,1.0,0.8])
y=pad*g_p+pn*g_n
noise=np.random.RandomState(1).randn(n)*0.02
y+=np.convolve(noise,np.ones(40)/40,'same')
y=y/np.abs(y).max()*0.9
o=wave.open('bed.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((y*32767).astype(np.int16).tobytes());o.close();print('bed',D)
