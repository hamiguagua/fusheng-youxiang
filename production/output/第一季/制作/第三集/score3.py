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
R=48000;r=np.random.default_rng(76217)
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
    T=[64,68,64][i]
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
    def wheels(t0,d,pan=1):
        x=clock(d)
        put(t0,(noise(len(x),52,250)+.34*noise(len(x),670,1880))*np.sin(np.pi*x/d)**1.34*.03,.19)
        for n in range(int(d/.483)):
            t=t0+n*.483
            q=math.sin(n*.483/d*math.pi)
            for dd,v in [(0,1),(.098,.66)]:
                wood(t+dd,.021*q*v,pan*(.76-1.52*(t-t0)/d),.63+.05*v)
                tick(t+dd,.24,.031*q*v,.65)
    def brass(at,pan,level):
        for j,z in enumerate([.0,.037,.072,.22,.39,.74,1.16]):
            v=level*[.77,.67,1,.61,.42,.39,.21][j]
            pin(at+z,v,pan+[.09,.03,-.08][j%3],[1.24,1,.763][j%3])
            tick(at+z,pan,v*.69,1.34)
    if i==0:
        cue(240,1.1,15.25,0,-25.4,1.4,1.26)
        cue(72,21,31.5,13.28,-24,.91,1.94,-.19,0)
        cue(240,30.5,46,23.25,-24,1.72,1.79,.18,.1)
        cue(72,31.55,45.81,37.83,-23.8,.61,2.53)
        cue(240,207.8,220.5,51.26,-23.7,1.83,2.47)
        bed(-47,109,980,env((0,.5),(4,1),(17,.77),(42,.8),(46,.14),(52,.7),(57,.53),(64,.2)))
        bed(-55,2100,6215,env((0,.8),(18,.61),(38,1.15),(44,.51),(52,.54),(64,.32)))
        for n,j in enumerate([.26,1.67,2.9,4.33,5.66,7.08,8.42,16.67,19.86,21.34,29.74,32.91,35.14,37.95,39.17,40.53,55.34,56.76,58.13]):
            creak(j,.61,.38*(-1)**n,.022 if j<9 else .015)
        for t in [9.47,13.61,16.4,23.4,25.49,27.72,37.76]:cloth(t,.91,.19*math.cos(t),.022)
        for t in [14.36,15.25,19.61,38.35,55.67]:brass(t,-.39,.042 if t<18 else .019)
        for t in [27.95,28.44,29.29,30.06,33.47,39.61,51.3,56.34,58.74]:
            crumple(t,.71,.42,.04 if t<30 else .021,44)
        for t in [0.16,4.28,22.61,29.23,32.5,37.5,42.3,50.62,54.24,58.7]:gust(t,3.21,.012,-.15)
        wood(42.3,.058,-.21,.69);creak(42.68,2.05,-.23,.051);wheels(45.31,7.2)
        wood(54.75,.038,-.39,.74);creak(55.64,1.47,-.39,.024)
        for j in range(10):wood(55.11+j*.285,.016*(1-.061*j),.41,.51)
        brass(59.69,-.21,.018)
    elif i==1:
        cue(56,27.26,41.68,0,-27,1.1,2.14)
        cue(240,4.43,16.83,12.64,-25,.55,1.83)
        cue(56,1.05,23.41,24.2,-24.1,.71,1.97)
        cue(240,148.72,156.75,45.23,-24,.89,1.75)
        cue(56,29.23,44.79,52.53,-27.1,1.45,1.92)
        bed(-45,46,584,env((0,.9),(12,.66),(24,.25),(36,.78),(45,1.34),(50,.46),(58,1),(68,.21)))
        bed(-54,1670,4187,env((0,.82),(25,.41),(34,.77),(51,.22),(64,.83),(68,.49)))
        for t0 in [1.07,3.63,7.47,11.6,17.32,20.86,32.44,37.7,41.83,48.41,55.07,59.4]:creak(t0,.67,.19,.019)
        gust(0,4.6,.012,-.1);wood(9.74,.045,-.12,.67);brass(10.08,.12,.026);creak(10.6,1.9,-.26,.063)
        for z in [11.4,13.83,15.04,18.76,23.42,24.38,25.42,26.73,28.58,30.04,31.53,32.94,33.45,35.69,36.7,38.45,40.23,41.94,43.9,45.52,48.24,52.77,57.48,61.57]:
            cloth(z,1.45,.36*math.sin(z),.039 if z>23 else .023)
        for z in [12.66,14.43,16.26,19.06]:crumple(z,.72,-.2,.032,41)
        for z in [19.83,21.22,22.74,26.34,31.88,34.31,37.25,42.35]:pin(z,.023,.33,.65)
        wheels(41.08,6.45,-1)
        thud(47.61,.12);wood(47.64,.041,.4,.54);brass(47.65,.33,.038)
        gust(48.2,3.13,.024,-.22);gust(54.81,3.18,.016,.2)
        for n in range(9):
            wood(57.9+.52*n,.021,.51-.096*n,.65)
            tick(58.06+.52*n,.41-.081*n,.012,.73)
        wood(62.51,.062,-.29,.89);pin(62.54,.037,-.29,.86);gust(63.24,4.3,.017,.32)
    else:
        # 先分左右，随后让同一个乐句在两间屋里回应，最后合到中央。
        cue(64,2.3,13.97,.08,-23,.92,1.96,-.6,-.41)
        cue(64,2.3,13.97,10.76,-24.1,1.16,1.58,.58,.43)
        cue(64,14.14,27.88,21.08,-24.3,1,1.51,-.32,.24)
        cue(64,26.8,38.81,33.74,-23.16,1.31,2.13,.21,.01)
        cue(240,211.83,230.77,44.72,-25.65,1.88,2.29)
        bed(-49,120,1328,env((0,1),(13,.7),(21,.94),(33,.65),(46,.61),(57,1.06),(64,.24)))
        bed(-56,1830,5350,env((0,.81),(8,.39),(20,.58),(39,.79),(51,.49),(64,.16)))
        for j in range(22):
            t0=4.84+2.51*j
            v=.015*(1-.8*smooth((j-13)/8))
            creak(t0,.62,-.52,v)
            creak(t0+1.14*(1-smooth((j-7)/7)),.71,.51,.012 if j<15 else v*.59)
        for z in [.4,3.71,9.56,15.55,21.27,27.02,32.19,38.26,42.73,51.48,56.81,60.19]:
            gust(z,3.67,.009 if z<41 else .006,math.sin(z)*.38)
        for z in [6.53,11.37,15.54,17.43,23.56,30.33,35.26,40.43,43.76,47.61,48.31,51.11,54.4]:cloth(z,1.41,math.cos(z)*.41,.012)
        for z in [8.71,18.81,26.03,33.34,42.66,55.69,58.71]:pin(z,.011,.21*math.cos(z),.89)
        # 夜间屋檐下的细小虫声。
        for j in range(39):
            w=clock(.39);y=noise(len(w),3940,4570)*np.sin(np.pi*w/.39)**1.8*(.5+.5*np.cos(2*np.pi*w*21))**4
            put(j*1.61+.15,y*.0031,math.sin(j*.27)*.54)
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

if __name__=='__main__':
 for i in range(3):score(i)
