"""Calm background music for vacorpai.com: soft piano over a warm pad, original composition, slow swell at the start."""
import numpy as np, subprocess
from scipy.signal import fftconvolve, butter, sosfilt
from scipy.io import wavfile
SR=44100; BAR=4.6; rng=np.random.default_rng(12)
hz=lambda m:440*2**((m-69)/12)
# bass, pad notes, melody [(beat 0-3.99, midi, velocity)]
P=[(38,[57,61,66,69],[]),(35,[57,62,66,69],[(2,78,.5)]),(43,[59,62,66,69],[(0,76,.55),(2,74,.45)]),(45,[59,62,64,69],[(1,73,.45)]),
   (38,[57,61,66,69],[(0,78,.6),(1.5,76,.45),(3,74,.45)]),(35,[57,62,66,69],[(1,73,.5),(2,74,.5)]),(43,[59,62,66,71],[(0,71,.55),(2,74,.5),(3,76,.45)]),(45,[57,61,64,69],[(0,76,.55),(2,73,.4)]),
   (40,[59,62,66,71],[(0,79,.55),(1.5,78,.5),(3,74,.4)]),(42,[57,61,64,69],[(1,76,.5),(2.5,73,.45)]),(43,[59,62,66,69],[(0,74,.5),(2,71,.45),(3,69,.4)]),(45,[59,62,64,69],[(1,71,.45),(2,73,.45)]),
   (35,[57,62,66,69],[(0,78,.55),(2,74,.45)]),(43,[59,62,66,69],[(0,76,.5),(1.5,74,.45)]),(45,[57,61,64,69],[(1,73,.4)]),(38,[57,62,66,69],[(0,74,.45)])]
N=int((BAR*len(P)+7)*SR); dry=np.zeros((N,2)); pad=np.zeros((N,2))
def add(buf,t,x,pan,g):
    i=int(t*SR); n=min(len(x),N-i); buf[i:i+n,0]+=x[:n]*g*np.cos(pan*np.pi/2); buf[i:i+n,1]+=x[:n]*g*np.sin(pan*np.pi/2)
def piano(m,v,d=5.5):
    t=np.arange(int(d*SR))/SR; f=hz(m); x=np.zeros_like(t)
    for k in range(1,7):
        fk=k*f*np.sqrt(1+.0003*k*k)
        if fk<9000: x+=np.sin(2*np.pi*fk*t+k)*(v**(.6*k))/k**1.5*np.exp(-t*(.55+.35*k)*(f/400)**.4)
    return x*(1-np.exp(-t/.012))*np.minimum(1,(d-t)/.6)
def padn(m,d):
    t=np.arange(int(d*SR))/SR; x=np.zeros((len(t),2))
    for c,det in ((0,-.0022),(1,.0022),(0,.0009),(1,-.0009)):
        ph=rng.random()*6
        for k,a in ((1,1),(2,.22),(3,.07)): x[:,c]+=a*np.sin(2*np.pi*hz(m)*(1+det)*k*t+ph*k)
    e=np.clip(t/2.2,0,1)*np.clip((d-t)/2.4,0,1); return x*(np.sin(e*np.pi/2)**2)[:,None]
for b,(bass,ch,mel) in enumerate(P):
    t0=b*BAR; beat=BAR/4
    for m in ch+[bass+12]:
        x=padn(m-(12 if m>64 else 0),BAR+2.2); i=int(t0*SR); n=min(len(x),N-i); pad[i:i+n]+=x[:n]*.017
    add(dry,t0+.02,piano(bass+12,.4,6.5),.5,.16)
    if b:                                              # broken chord, starts in the second bar
        for j,m in enumerate(ch): add(dry,t0+beat*(.5+j*.75)+rng.normal(0,.012),piano(m,.33+.05*rng.random()),.35+.1*j,.12)
    for p,m,v in mel: add(dry,t0+beat*p+rng.normal(0,.01),piano(m,v,6),.55,.2)
ir=rng.normal(size=(int(3.2*SR),2))*np.exp(-np.arange(int(3.2*SR))/SR*2.1)[:,None]
ir=sosfilt(butter(2,[180,3600],'band',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))
mix=dry+pad; wet=np.stack([fftconvolve(mix[:,c],ir[:,c])[:N] for c in (0,1)],1)
y=sosfilt(butter(2,3800,'low',fs=SR,output='sos'),mix*.8+wet*.5,axis=0)
t=np.arange(N)/SR; y*=(np.sin(np.clip(t/7,0,1)*np.pi/2)**1.3)[:,None]*(np.clip((t[-1]-t)/5,0,1)**1.2)[:,None]
y*=.5/np.abs(y).max(); wavfile.write('calm.wav',SR,(y*32767).astype('int16'))
subprocess.run('ffmpeg -y -loglevel error -i calm.wav -af volume=-3.9dB -ar 44100 -c:a libmp3lame -b:a 96k calm.mp3',shell=True,check=True)
