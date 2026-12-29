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
R=48000;r=np.random.default_rng(78041)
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
    T=[64,64,68][i]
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
    if i==0:
        cue(72,7.61,26.51,0,-24.05,.8,1.52)
        cue(240,83.43,94.91,20.23,-25.69,1.64,1.85)
        cue(72,36.43,47.36,30.22,-24.7,1.51,2.02)
        cue(240,158.2,169.37,41.58,-25.16,1.92,2.16)
        cue(72,57.26,70.76,50.48,-24.3,2.36,1.91)
        bed(-48,81,672,env((0,.49),(9,.97),(18,.48),(29,.83),(38,.41),(47,.76),(62,.6),(64,.18)))
        bed(-57,1623,5800,env((0,1),(17,.77),(20,.48),(30,1),(44,.47),(50,.68),(63,.14)))
        for x in [.72,1.08,1.34,1.57,1.76,1.95,2.17,2.44,2.78,3.25]:
            wood(x,.013,.68-.27*x,1.03)
        for x in [1.45,2.65,9.98,10.7,11.4,12.15,12.89,40.36,41.08,57.29,58.5,59.53]:
            flutter(x,.22,.023 if x<56 else .015)
        for x in [3.51,10.39,12.97,17.23,32.41,36.5,40.49,44.38,56.71]:
            pin(x,.021,.37 if x<22 else .14,1.09 if x!=32.41 else 1.21)
        for x in [4.58,6.61,14.18,15.35,19.17,22.39,23.05,24.44,26.79,28.35,30.6,31.44,33.31,35.31,42.51,43.36,45.36,46.18,48.15,49.23,50.06]:
            cloth(x,.96,.34*math.cos(x),.02 if x<12 else .032)
        for x in [3.58,10.25,18.57,22.37,28.06,39.36,44.6,52.38,55.2]:
            creak(x,.69,-.41,.017)
        for x in [30.89,31.88,32.36,33.57,49.16,50.6]:crumple(x,.61,.11,.047 if x<34 else .024,38)
        tick(32.37,.08,.078,1.22);wood(32.38,.025,.09,1.17)
        tick(44.48,.08,.053,1.22)
        gust(52.17,5.57,.017,-.12);wood(56.82,.018,.04,.9)
    else:
        # 同一个球、同一跤，在两座院子听见两种回声。
        cue(240,51.94,64.04,0,-24.48,1.25,.92)
        bed(-47 if i==1 else -48,67,791,env((0,.54),(3,.92),(10,.89),(11.7,.25),(13,.23),(17,.64),(25,.91),(39,.74),(46,.43),(61,.7),(T,.19)))
        bed(-57,1164,6540,env((0,.82),(12,.27),(21,.61),(46,.31),(52,.74),(T,.16)))
        for x,v,p in [(1.92,.087,.11),(2.93,.072,.31),(4.18,.051,.4),(5,.07,-.66),(5.51,.06,-.21),(6.01,.053,.04),(6.53,.05,.46),(7.04,.034,.74),(12.92,.079,-.51),(13.57,.064,-.29),(14.24,.038,.26),(14.9,.025,.52),(15.41,.013,.54)]:
            bounce(x,p,v)
        for n in range(16):
            x=5.26+.3765*n
            pan=-.73+.42*(x-5) if x<8.25 else .03
            step(x,pan,.048 if x<8.25 else .059)
        for x in [5.12,6.76,8.33,9.32,10.74,11.22,11.63,12.02,15.54,16.53,18.74,19.45,22.61]:
            cloth(x,.67,.16*math.sin(x),.016 if x<10 else .031)
        wood(10.89,.053,.06,.59);scratch(10.91,.39,.02,.039)
        thud(11.72,.116);burst(11.76,.082,.03);step(11.78,.44,.061)
        cloth(11.62,.45,.03,.056);scratch(11.75,.42,.33,.043)
        gust(11.78,1.12,.011,-.2);gust(17.65,3.34,.009,-.22)
        if i==1:
            cue(56,9.47,24.9,13.46,-25,1.67,1.71)
            cue(240,117.06,129.17,29.37,-25.5,.95,2.12)
            cue(56,33.04,44.68,40.13,-24.01,1.7,2.26)
            cue(240,196.82,207.01,53.72,-24,1.79,2.16)
            for x in [22.96,25.12,27.39,28.66,30.25,31.65,32.76,34.12,35.47,36.22,38.32,40.66,42.67,44.94,45.87,46.76,47.29,49.56,51.21,55.92]:
                cloth(x,.96,.26*math.cos(x),.029)
            for j,x in enumerate([33.94,34.91,35.69,36.21,36.65,37.04,37.42,37.8,38.2,38.63,39.19,39.92]):
                step(x,.31-j*.03,.073-.0039*j)
            creak(39.41,1.61,.05,.034)
            gust(40.5,2.7,.012,.21);gust(47.4,3.2,.016,-.23)
            scratch(46.51,.92,-.13,.01);wood(47.34,.019,-.1,.57)
            tick(54.22,-.1,.016,.66);pin(54.22,.013,-.1,.6)
            for j in range(37):
                w=clock(.38);s=noise(len(w),3890,4452)*np.sin(np.pi*w/.38)**2*(.5+.5*np.cos(2*np.pi*w*20))**4
                put(.23+j*1.72,s*.0035,.52*math.cos(j))
            gust(55.37,5.88,.012,.3);creak(58.76,.71,.19,.011)
        else:
            cue(64,16.83,28.57,13.07,-24.47,1.39,1.79)
            cue(240,170.91,184.52,23.06,-25.36,1.41,1.99)
            cue(64,31.66,47.92,35.31,-23.88,1.19,2.14)
            cue(240,212.57,229.84,50.69,-23.81,2,2.28)
            for x in [22.61,23.36,24.1,24.88,26.87,27.68,29.96,32.37,34.6,36.85,38.74,40.21,42.39,44.77,49.39,51.06,53.61,56.62,59.22,61.48]:
                cloth(x,1.13,.21*math.sin(x),.036 if x<27 else .021)
            for x in [22.28,22.87,23.35]:step(x,-.29,.031)
            for start,pan in [(26.91,-.23),(53.43,.23)]:
                puff(start+1.24,pan,.032);puff(start+3.28,pan,.026)
                for i0 in [1.61,1.95,3.74]:scratch(start+i0,.27,-pan,.0054)
            for x in [.11,4.27,8.48,20.66,31.42,38.76,44.97,51.17,58.43,63.61]:gust(x,3.8,.009,.27*math.sin(x))
            for x in [4.1,26.73,34.26,40.23,52.25,58.59,62.91]:pin(x,.009,.16,.78)
    for k in range(2):
        F.a[:,k]+=echoes(F.a[:,k],.214 if i!=2 else .122)
    mix=(music+F.a)*win(0,T,.26,.72)[:,None]
    mix=signal.sosfilt(signal.butter(2,36,btype='highpass',fs=R,output='sos'),mix,axis=0)
    if i==0:
        # 木燕子及窗上回声的乐段收住，留出纸声。缓慢过渡，衣袖和铺里环境声不作骤然变化。
        env_db=env((0,3.6),(5.6,3.3),(7,0),(8.9,0),(10,-5.2),(11.2,-4.7),(12.9,-3.4),(13.41,0),(15,1),(16,0),(25,0),(28,-1.1),(31,-.8),(34,0),(48,0),(53.7,1.02),(54.6,-3.51),(55.4,-5.52),(56.1,-4.93),(57.8,0),(59.4,2.8),(64,2.8))
        mix*=gain(env_db)[:,None]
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
