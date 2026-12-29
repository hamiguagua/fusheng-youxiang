import os
# coding: utf-8
from pathlib import Path
import numpy as np
import sys, subprocess, math
from scipy import signal
import soundfile as sf
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parents[2]/'先导片'/'制作'))
import foley as F
from foley import noise,clock,put,echoes,gong,pin,wood,creak,thud,gust,crumple,step
R=48000;r=np.random.default_rng(78513)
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
# 采用项目内的第一季三部配乐和同名总主题的原始录音，按情节调度左右声像。
def score(i):
    T=[68,68,64][i]
    F.D=T;F.N=R*T;F.a=np.zeros((F.N,2));F.t=np.arange(F.N)/R
    ids={sf.info(q).frames//R:q for q in (base.parent/'声音').glob('music-*.wav')}
    ids[240]=next((base.parents[2]/'音乐'/'浮生有相').glob('*.wav'))
    cache={};music=np.zeros_like(F.a)
    def cue(clip,x1,x2,t0,level,att=.7,rel=1.2,p1=0,p2=0):
        if clip not in cache:cache[clip]=sf.read(ids[clip],dtype='float32')[0]
        m=cache[clip][round(x1*R):round(x2*R)]
        n=min(len(m),len(music)-round(t0*R))
        x=np.arange(n)/R;y=np.linspace(p1,p2,n)
        v=smooth(x/att)*smooth((x[-1]-x)/rel)*gain(level-db(amp(m[:n])))
        b=m[:n]*v[:,None]
        b[:,0]*=np.sqrt(1-y);b[:,1]*=np.sqrt(1+y)
        music[round(t0*R):round(t0*R)+n]+=b
    def cloth(u,d,p,l):
        q=clock(d)
        sound=(noise(len(q),230,1440)*.72+noise(len(q),980,6430)*.36)*np.sin(q/d*np.pi)**1.63
        put(u,l*sound*(.68+.21*np.cos(30*q+np.sin(q*2.5))),p)
    def bounce(x,p,g):
        u=clock(.45)
        body=np.sin(2*np.pi*(116*u+.23*(1-np.exp(-57*u))))*np.exp(-u*20)
        body+=.55*noise(len(u),124,382)*np.exp(-u*35)+.15*noise(len(u),300,6700)*np.exp(-u*131)
        put(x,g*body*smooth(u/.0013),p)
    def flutter(x,p,g):
        wood(x,g,p,1.61);wood(x+.085,g*.74,p,1.18)
        cloth(x-.067,.33,p,g*.35)
    def puff(x,p,g):
        u=clock(1.4)
        w=(.72*noise(len(u),220,1393)+.35*noise(len(u),1750,4740)+.21*noise(len(u),3560,8360))
        w*=np.sin(u/1.4*np.pi)**1.93
        put(x,g*w,p)
    def drip(x,p,g,k=1.):
        u=clock(.72)
        a=np.exp(-u*26)*np.sin(2*np.pi*k*(535*u+11.7*(np.exp(-u*31)-1)))
        a+=.21*noise(len(u),890,6070)*np.exp(-u*67)
        b=.37*np.sin(2*np.pi*(1004*u-10*(np.exp(-u*40)-1))*k)*np.exp(-18*u)
        put(x,g*(a+b)*smooth(u/.0027),p)
    def bump(x,g,p):
        u=clock(.23)
        q=noise(len(u),137,580)*np.exp(-u*31)+.42*noise(len(u),790,3200)*np.exp(-u*64)
        put(x,g*q*smooth(u/.0018),p)
    def bird(x,p,g):
        u=clock(.33)
        a=.92*np.sin(2*np.pi*(2042*u+1732*u*u-8*np.sin(18*u)))
        put(x,a*np.sin(np.pi*u/.33)**2.84*g,p)
    if i==0:
        cue(72,1.34,14.77,0,-24.3,1.2,2.06)
        cue(240,71.28,83.64,13.21,-25.3,1.76,2.16)
        cue(72,22.52,37.64,28.43,-24.78,2.21,2.2)
        cue(240,144.06,156.02,42.62,-24.91,1.33,1.89)
        cue(72,55.36,69.89,53.36,-24.18,1.89,1.87)
        bed(-48,81,672,env((0,.68),(12,1),(23,.57),(33,.74),(53,.94),(65,.62),(T,.11)))
        bed(-54,1324,6111,env((0,.54),(34,.68),(48,.35),(53,2.23),(59,1.52),(64,.73),(T,.27)))
        for x in [.46,4.37,8.57,13.56,27.4,38.57,45.33,55.59,60.22]:gust(x,4.12,.009,-.31)
        for x in [3.69,11.88,12.51,13.03]:step(x,-.5,.025)
        creak(11.7,1.48,-.38,.015)
        for x in [5.48,7.69,15.09,17.84,20.36,22.28,33.26,35.71,37.03,39.46,41.92]:
            cloth(x,1.84,.32*math.sin(x),.009)
        for x in [7.66,16.37,23.31,32.62,40.28,43.15,46.3]:puff(x,.35,.0056)
        for x in [2.67,16.49,19.64,20.11,25.76,28.05,30.02,36.92,47.19,51.36,57.33,63.71]:
            pin(x,.022 if x<45 else .014,-.2,.78 if x>35 else 1.16)
        wood(36.87,.046,-.14,.61)
        for j,x in enumerate([1.4,6.04,25.99,27.94,29.87,43.99,45.77,47.36,48.45,49.33,50.07,50.71,51.32]):
            drip(x,-.19,.08 if x in [27.94,29.87] else .031,.92+.19*math.sin(j*2))
        for j in range(86):
            x=51.61+.141*j+r.uniform(-.035,.035)
            drip(x,r.uniform(-.57,.32),r.uniform(.006,.018),r.uniform(.6,1.71))
        for x in [51.63,53.48,55.72,58.26,60.28,62.17]:
            gust(x,3.62,.018,-.42+.89*(x-51.63)/12)
    elif i==1:
        cue(56,1.56,10.84,0,-25.1,.53,1.54)
        cue(240,102.31,113.51,9.72,-24.7,1.63,1.67)
        cue(56,18.41,34.62,20.51,-24.87,1.98,2.81)
        cue(240,176.21,191.59,36.31,-25.9,2.17,1.87)
        cue(56,39.62,54.71,51.59,-24.57,1.52,1.83)
        cue(240,231.41,238.18,61.05,-28.43,3.23,1.64)
        bed(-47,98,673,env((0,.7),(10,1),(19,.87),(35,1.41),(41,.48),(55,.58),(68,.51)))
        bed(-55,1394,5430,env((0,.8),(6,.56),(18,1),(39,.62),(50,.44),(64,.92),(T,.44)))
        for j,x in enumerate([.47,1.34,2.15,2.63,2.94,3.21,3.49,3.68,3.89,4.1]):
            bounce(x,-.36+.03*j,.15*.729**j)
        for j,x in enumerate([5.26,6.59,7.35,8.17,10.6,11.04,11.89]):cloth(x,.91,.6*(-1)**j,.0091)
        for j,x in enumerate([15.29,16.04,16.68,17.55,23.12,23.96,24.72,25.44,26.22,27.52,33.09,34.51,35.27,35.96,36.59,37.18,37.91,38.45]):
            a=.051 if x<18 else .044 if x<28 else .061
            step(x,.123*(-1)**j,a)
            if x<28:wood(x+.185,a*.22,-.25,.65)
        for x in [3.61,9.3,13.75,16.81,21.44,25.24,28.22,38.56]:gust(x,3.51,.012,.42*math.cos(x))
        creak(14.44,1.37,.32,.018);creak(19.36,1.45,-.32,.024)
        for x in [10.83,17.15,18.31,19.66,20.54,28.82,30.17,31.51,33.63,37.45,39.76,42.67,45.17,51.53]:
            cloth(x,1.39,.4*math.sin(x),.012)
        for x in [11.87,14.74,22.19,28.24,34.76,36.33,38.11,47.79,51.6,55.18,58.49]:
            puff(x,.23,.0076 if x<43 else .004)
        bump(30.55,.034,-.12);bump(30.76,.026,.07)
        tick(41.645,.13,.095,.73);wood(41.67,.046,.04,1.81);tick(42.21,.14,.054,1.06)
        for x in [41.78,49.65,55.1,62.34]:pin(x,.013,-.22,.74)
        for x in [57.49,57.91,59.4,61.25,61.69,63.76]:bird(x,.27*math.sin(x),.0096)
    else:
        cue(64,1.12,16.78,0,-24.42,.72,1.97)
        cue(240,21.16,34.46,15.01,-25.74,2.45,2.15)
        cue(64,25.66,42.89,27.54,-23.84,1.77,2.24)
        cue(240,195.24,204.64,43.5,-27.33,1.7,1.61)
        cue(64,50.54,63.72,50.79,-23.38,1.68,1.93)
        bed(-48,128,1024,env((0,.49),(3,.96),(24,.57),(30,.83),(43,.42),(50,.93),(T,.31)))
        bed(-55,1414,6420,env((0,.62),(24,1),(39,.51),(59,1),(64,.53)))
        for x in [.676,1.28]:
            wood(x,.075,-.04,.68);pin(x+.014,.047,.07,.78);tick(x,-.17,.05,.59)
        creak(1.65,2.13,.25,.031)
        for x in [3.11,6.73,12.26,19.88,26.94,34.22,42.29,52.16,58.11]:gust(x,3.72,.013,.19*math.sin(x))
        for x in [3.71,4.07,7.23,8.49,14.54,20.63,25.26,26.05,29.69,36.83,40.21,49.69,53.21,58.67,59.23]:
            bird(x,.55*math.sin(x),.009)
        for j,x in enumerate([5.68,6.53,7.37,8.35,9.07,14.67,15.76,27.07,42.52,43.39]):
            step(x,(-.15 if x<10 else .26),.034)
        for x in [5.03,9.96,11.23,13.81,14.51,16.38,19.01,22.69,23.98,26.82,28.43,30.11,32.39,36.13,39.91,42.06,44.36,45.37,46.35,47.55,49.37,53.91,56.51,57.53]:
            cloth(x,1.15,.36*math.sin(5*x),.011)
        for j,x in enumerate([47.08,48.23,57.46]):
            bump(x,.093-.01*j,.05);wood(x+.008,.031,.03,1.38+.076*j);pin(x+.126,.016,.06,.74+.3*j)
        for x in [3.03,13.37,23.71,31.32,38.19,43.41,52.76,59.34]:pin(x,.013,.13,.83)
    for k in range(2):
        F.a[:,k]+=echoes(F.a[:,k],.214 if i!=2 else .122)
    mix=(music+F.a)*win(0,T,.26,.72)[:,None]
    mix=signal.sosfilt(signal.butter(2,36,btype='highpass',fs=R,output='sos'),mix,axis=0)
    val=min(-20.7-db(amp(mix)) if i==0 else -19.8-db(amp(mix)),-.01-db(abs(mix).max()))
    mix*=gain(val)
    # Transparent peak control limited to the highest transients.
    maxlev=.84
    above=np.maximum(0,np.abs(mix)-.65)
    mix=np.clip(mix,-.65,.65)+np.sign(mix)*(maxlev-.65)*np.tanh(above/(maxlev-.65))
    print('episode',i,'s',len(mix)//R,'peak',round(db(abs(mix).max()),2),'RMS',round(db(amp(mix)),2),flush=True)
    sf.write(base/('mix%d.wav'%i),mix,R,subtype='PCM_24')

if __name__=='__main__':
 for i in ([int(x) for x in sys.argv[1:]] or range(3)):score(i)
