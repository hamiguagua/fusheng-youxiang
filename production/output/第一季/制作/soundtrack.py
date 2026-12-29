import os
# coding: utf-8
from pathlib import Path
import numpy as np
import sys, subprocess, math
from scipy import signal
import soundfile as sf
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parents[1]/'先导片'/'制作'))
import foley as F
from foley import noise,clock,put,echoes,gong,pin,wood,creak,thud,gust,crumple,step
R=48000;r=np.random.default_rng(8123)
ff=os.environ.get("FFMPEG","ffmpeg")
def gain(d):return 10**(d/20)
def db(x):return 20*np.log10(np.maximum(1.e-12,x))
def amp(x):return np.sqrt(np.mean(x*x))
def smooth(x):u=np.clip(x,0,1);return u*u*(3-2*u)
def env(*p):return np.interp(F.t,*zip(*p))
def win(t0,t1,att=.15,rel=.45):return smooth((F.t-t0)/att)*smooth((t1-F.t)/rel)
def tick(u,p,v,s=1.):
    x=clock(.12)
    q=(noise(len(x),1770,7100)*np.exp(-136*x)+np.sin(15570*x*s)*np.exp(-167*x)+np.sin(4720*x*s)*np.exp(-116*x))*.78
    put(u,v*q*smooth(x/.0005),p)
def scratch(u,d,p,v):
    x=clock(d);put(u,noise(len(x),1700,7310)*v*(.47+.33*np.sin(x*142)+.18*np.sin(x*725))*np.sin(x/d*np.pi)**2,p)
def burst(u,v,p):
    x=clock(.45)
    q=noise(len(x),110,310)*(np.exp(-x*39)*.52+np.exp(-x*12)*.061)
    q+=noise(len(x),710,6640)*(np.exp(-x*210)*1.1+np.exp(-x*46)*.35+np.exp(-x*14)*.035)
    put(u,v*q*smooth(x/.00035),p)
def bed(lev,L,H,curve):
    for i in range(2):
        q=noise(F.N,L,H);F.a[:,i]+=q*curve*gain(lev)
def score(i):
    T=[72,64,64][i];F.D=T;F.N=R*T;F.a=np.zeros((F.N,2));F.t=np.arange(F.N)/R
    cue=next(p for p in (base/'声音').glob('*.wav') if sf.info(p).frames==R*[72,56,64][i]);m,rate=sf.read(cue)
    assert rate==R
    music=np.zeros_like(F.a)
    off=[0,2.5,0][i];music[int(R*off):int(R*off)+len(m)]=m
    if i==0:
        music*=env((0,1.68),(11,1.48),(13,1.12),(28,1.1),(32,1),(33.72,0),(35.17,0),(36.29,.9),(51,.94),(55,1.27),(63,1.16),(71,.86))[:,None]
        bed(-39,131,2290,env((0,.72),(12,.86),(28,.95),(33.6,.29),(34,0),(35,.14),(39,.4),(40,.96),(44,.71),(48,.16),(70,.27)))
        bed(-50,3560,8970,env((0,1),(12,.9),(33.4,1),(34,.05),(35,0),(41,.78),(44,.97),(49,.19)))
        for t0 in range(34):
            tick(t0+.025,.16 if t0%2 else -.16,.058 if 5<=t0<=9 else .033,.9 if t0%2 else 1.1)
            if 10<t0<33:tick(t0+.19,-.32,.014,1.45)
        for n,u in enumerate([10,14.1,17.6,20.5,22.83,24.5]):
            crumple(u+.049,.6,-.32+.138*n,.068,48)
            wood(u+.45,.026,-.12,.71)
        for j in range(6):
            crumple(24.78+j*.363,.78,r.uniform(-.8,.8),.028,44)
        gust(29.3,2.64,.015);creak(30.67,1.94,.23,.026)
        for t0 in [30.5,31.41,32.23,32.96,33.61]:
            thud(t0,.099)
        wood(33.73,.025,.1,1.16)
        # An intentional hush in the first close-up, then the paper replies.
        for j in range(5):
            crumple(39.71+.19*j,1.36,-.59+.25*j,.052,98)
        for j in range(5):
            u=44.45+j*1.04
            gust(u,1.11,.014,.5-.27*j);crumple(u+.18,.74,-.42+.18*j,.023,42);wood(u+1.28,.024,.35,.72)
        creak(52,1.06,.39,.015);gust(55.8,4.07,.014,-.29)
        for j in range(6):crumple(56.39+.49*j,.23,-.54+.18*j,.015,20)
        for j in range(4):scratch(61.77+j*.52,.47,.1,.023)
        for j in range(6):crumple(63.65+j*.53,.245,.54-.17*j,.024,22)
        pin(68.06,.019,-.15,.8);gust(67.6,4.23,.008)
    if i==1:
        music*=env((0,1.1),(4,1.13),(16,1.03),(19.2,1),(19.56,.42),(25,.52),(27,1.26),(34,2.1),(44,2.9),(53,3.4),(58,3.1),(59,0))[:,None]
        bed(-46,111,860,np.ones(F.N));bed(-51,690,3300,env((0,.84),(4,.71),(9,.27),(20,.7),(26,1),(34,.52),(40,.32),(49,.75),(64,.73)))
        gust(.18,4.02,.009,-.5)
        for j in range(9):scratch(5.07+.36*j,.27+.109*(j%2),-.3+j*.053,.047)
        crumple(10.22,.81,.14,.058,58);crumple(13.11,.43,-.15,.029,33)
        creak(15.63,.85,.19,.059)
        step(16.1,.2,.04);step(16.72,-.2,.038)
        scratch(19.34,.48,.15,.029)
        for j in range(30):
            u=19.46+j*.221
            burst(u,r.uniform(.047,.12),r.uniform(-.25,.25))
            if j%3:burst(u+.059,r.uniform(.022,.057),r.uniform(-.64,.64))
            if j%2:burst(u+.124,r.uniform(.03,.052),r.uniform(-.42,.42))
        for j in range(16):crumple(23.96+j*.26,.73,r.uniform(-.86,.86),.019,38)
        for j in range(13):
            step(26.68+.358*j,.66*np.cos(j*1.12),.075)
        for j in range(6):gust(26.85+j*.63,1.55,.017,(-1)**j*.4)
        gust(33.33,4.25,.014);crumple(36.31,1.32,.06,.033,50)
        for t0,d,lev in [(40.28,.86,.019),(41.43,.87,.035),(42.34,1.32,.048),(44.72,.76,.042),(46.84,.97,.036),(50.43,1.24,.027),(55.53,1.08,.031)]:
            crumple(t0,d,r.uniform(-.46,.46),lev,int(d*76))
        for j in range(4):step(52.36+.52*j,.27,.062)
        gust(54.97,4.71,.013,-.15);strokeTimes=[56.8,57.29,57.8]
        for j,u in enumerate(strokeTimes):crumple(u,.33,-.34+j*.19,.026,27)
        pin(60.11,.019,.21,.57);gust(59.64,4.18,.013)
    if i==2:
        music*=env((0,1.12),(9,1.27),(12,1.26),(17,1.15),(32,1.1),(39,1.21),(46,.96),(52,.89),(58,1.08),(63,1.1))[:,None]
        bed(-46,95,1160,np.ones(F.N))
        bed(-52,1480,6420,env((0,.93),(9,.35),(17,.38),(27,.55),(32,.93),(37,.69),(49,.46),(60,.74)))
        for j in range(5):
            creak(5.33+1.26*j,.44,.15*(-1)**j,.022)
            wood(5.62+1.26*j,.032,-.08,.83)
        for j in [2.1,10.16,15.01,20.31,24.55,39.43,50.1]:
            gust(j,.94,.007,.21);crumple(j+.18,.45,.05,.015,13)
        gust(27.3,7.6,.015,-.25)
        for j in range(6):pin(29.47+j*.907,.026 if j%2==0 else .016,.34*cosine(j),.92+.03*cosine(j))
        gust(35.28,3.73,.016,.21);pin(37.75,.013,.32,.97)
        for j in range(4):creak(50.46+j*1.27,.51,-.17,.02)
        crumple(54.39,.76,.11,.023,28)
        gust(55.1,5.26,.012,-.23)
        pin(57.64,.019,.31,1.05);pin(60.14,.013,-.13,.88)
        gust(59.68,4.28,.012)
    for k in range(2):
        F.a[:,k]+=echoes(F.a[:,k],.214 if i!=2 else .122)
    mix=(music+F.a)*win(0,T,.26,.72)[:,None]
    mix=signal.sosfilt(signal.butter(2,36,btype='highpass',fs=R,output='sos'),mix,axis=0)
    val=min(-19.8-db(amp(mix)),-.01-db(abs(mix).max()))
    mix*=gain(val)
    # Transparent peak control limited to the highest transients.
    maxlev=.84
    above=np.maximum(0,np.abs(mix)-.65)
    mix=np.clip(mix,-.65,.65)+np.sign(mix)*(maxlev-.65)*np.tanh(above/(maxlev-.65))
    print('episode',i,'s',len(mix)//R,'peak',round(db(abs(mix).max()),2),'RMS',round(db(amp(mix)),2),flush=True)
    sf.write(base/('mix%d.wav'%i),mix,R,subtype='PCM_24')
def cosine(j):return math.cos(j*math.pi)
def mux(i):
    title=['第一声','报喜','小名'][i];ep=['纸上身','一身轻重','恰逢春'][i]
    out=base.parent/ep/(ep+'-S01E01-'+title+'.mp4')
    subprocess.run([ff,'-hide_banner','-nostdin','-loglevel','error','-y','-i',str(base/('scene%d.mp4'%i)),'-i',str(base/('mix%d.wav'%i)),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','224k','-ar','48000','-metadata','title='+ep+' · 第一季第一集《'+title+'》','-metadata','album=浮生有相','-movflags','+faststart',str(out)],check=True)
if __name__=='__main__':
 for i in range(3):score(i);mux(i)
