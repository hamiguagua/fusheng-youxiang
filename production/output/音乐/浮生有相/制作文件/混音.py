import os
# coding: utf-8
import json,sys,subprocess,wave,math
from pathlib import Path
import numpy as np
work=Path(__file__).resolve().parent
ff=Path(os.environ.get("FFMPEG","ffmpeg"))
files=["music-80s-27c295f71eb1.wav","music-80s-eee418336fbb.wav","music-80s-1a46aa4921b9.wav","music-18s-e92725c6c560.wav"]
rate=48000
out=work.parent/'浮生有相-总主题曲·纯音乐版.wav'
def source(i):
    with wave.open(str(work/files[i]),'rb') as f:
        assert (f.getnchannels(),f.getsampwidth(),f.getframerate())==(2,2,rate)
        return np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').astype(np.float32).reshape(-1,2)/32768
def db(v):return 20*math.log10(max(1e-12,float(v)))
def gain(v):return 10**(v/20)
def fade(x,a,b,l,r):
    start,end=round(a*rate),round(b*rate)
    alpha=np.linspace(0,1,end-start,endpoint=False,dtype=np.float32)
    x[start:end]*=(l+(r-l)*(.5-.5*np.cos(np.pi*alpha)))[:,None]
x=np.concatenate([source(i) for i in range(3)])
assert len(x)==rate*240
for sec in (80,160):
    s=sec*rate
    diff=x[s]-x[s-1]
    correction=.5+.5*np.cos(np.linspace(0,np.pi,144,dtype=np.float32))
    x[s:s+144]-=correction[:,None]*diff
for a,b,l,r in [(0,0.018,0,1),(0,2,1.40,1.40),(2,9,1.40,1.12),(9,55,1.12,1.12),(55,60,1.12,1),(76,80,1,1.18),(80,96,1.18,1.08),(96,116,1.08,1),(131,137,1,.82),(137,142,.82,.86),(142,156,.86,1),(167,182,1,1.02),(182,207,1.02,1.02),(207,212,1.02,1),(214,219,1,1.14),(219,230,1.14,1.14),(230,235,1.14,0),(235,240,0,0)]:fade(x,a,b,l,r)
# Treat the wind as location sound in the closing shot.
w=subprocess.run([str(ff),'-hide_banner','-loglevel','error','-i',str(work/files[3]),'-af','highpass=f=85,lowpass=f=12400','-f','f32le','pipe:1'],stdout=subprocess.PIPE,check=True)
air=np.frombuffer(w.stdout,'<f4').copy().reshape(-1,2)
assert len(air)==rate*18
air*=gain(-46.8-db(np.sqrt(np.mean(air**2))))
fade(air,0,6.7,0,1)
fade(air,6.7,11.2,1,.86)
fade(air,11.2,17.8,.86,0)
fade(air,17.8,18,0,0)
x[-len(air):]+=air
peak=db(np.abs(x).max())
boost=min(6.6,-1.75-peak)
x*=gain(boost)
# Only dither where audio is present. Leave the final room decay intact.
rng=np.random.default_rng(6719)
vals=np.empty_like(x,dtype='<i2')
for s in range(240):
    part=x[s*rate:(s+1)*rate]
    noise=(rng.random(part.shape,dtype=np.float32)-rng.random(part.shape,dtype=np.float32))
    vals[s*rate:(s+1)*rate]=np.rint(part*32768+noise*(part!=0)).astype('<i2')
with wave.open(str(out),'wb') as o:
    o.setparams((2,2,rate,0,'NONE','not compressed'))
    o.writeframes(vals.tobytes())
print('Master',round(len(x)/rate,2),'s', 'gain',round(boost,2),'dB', 'peak',round(db(np.max(abs(x))),2),'dBFS')
for pos in (80,160):
    m=pos*rate
    print('join',pos,'discontinuity',max(abs(x[m]-x[m-1])),'local RMS',round(db(np.sqrt(np.mean(x[m-24000:m+24000]**2))),1))
print('wind RMS',round(db(np.sqrt(np.mean(x[rate*229:rate*235]**2))),1))
