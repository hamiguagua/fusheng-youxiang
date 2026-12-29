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
# 剪用三首第一季主题的分段。每次落笔、袖子移动、树影停下都单独对帧。
def score(i):
    T=[64,68,64][i]
    F.D=T;F.N=R*T;F.a=np.zeros((F.N,2));F.t=np.arange(F.N)/R
    cue=next(p for p in (base.parent/'声音').glob('*.wav') if sf.info(p).frames==R*[72,56,64][i])
    m,rate=sf.read(cue);assert rate==R
    music=np.zeros_like(F.a)
    def cut(dest,start,end,level,up=.45,down=.85):
        a,b,ini=round(R*start),round(R*end),round(R*dest)
        part=m[a:b];n=min(len(part),len(music)-ini)
        x=np.arange(n)/R
        g=smooth(x/up)*smooth((x[-1]-x)/down)*gain(level)
        music[ini:ini+n]+=part[:n]*g[:,None]
    if i==0:
        cut(0,6.5,30.85,2,.57,.62)
        cut(23.77,31.44,40.55,.61,.31,1.16)
        cut(33.44,49.01,57.77,2.63,1.59,.87)
        cut(42,1,9.22,2.73,.39,1.4)
        cut(51.22,53.38,66.16,1.87,1.31,1.69)
        music*=env((0,1.2),(11,1.15),(18,.85),(26,.99),(30,.69),(32.3,0),(33.4,0),(37,1),(41,1.03),(43,.48),(48,.29),(51,.1),(54,1),(64,.96))[:,None]
        quiet=env((0,.84),(8,.4),(18,.61),(27,.38),(30,.53),(33,.91),(42,1),(43,.12),(51,.09),(53,.89),(58,.81),(64,.46))
        bed(-45,112,1077,quiet);bed(-52,1860,6160,quiet)
        for v in (.9,2.8,4.75,5.96,7.52,18.65,27.52,29.51,44.94,46.67):
            creak(v,.45,.35*math.sin(v),.015)
        for j,v in enumerate([9.04,12.66,13.42,16.85,21.81,23.85,25.43,26.95,27.31,28.91,29.75,30.14,44.54,46.23,47.86]):
            crumple(v,.66 if j<5 else .48,.45*(-1)**j,.027,38)
            if j in (0,2,7,8):wood(v+.43,.026,(-1)**j*.31,.94)
        for j,u in enumerate([22.34,22.98,24.59,25.23,25.77,26.2,27.66,28.71,30.23]):
            wood(u,.021,.46*(-1)**j,.72+.49*(j%2))
        for v,d in [(0,4.71),(9.61,2.97),(18.25,2.56),(30.92,3.98),(33.31,5.05),(36.34,4.38),(51.16,3.71),(53.48,5.57),(57.23,6.72)]:
            gust(v,d,.016,-.27 if v<35 else .26)
        for v in (32,34.28,37.6,38.76,51.55,52.39,53.74,56.02,58.14):
            crumple(v,.82,.33*math.sin(v),.018,62)
        pin(38.9,.017,.32,1.13);pin(56.14,.022,-.14,1.15);pin(60.16,.014,.04,.73)
    elif i==1:
        cut(.21,32.06,54,11.09,1.11,2.51)
        cut(21.47,0,29.95,-.29,.24,2.7)
        cut(48.61,33.38,52.77,10.27,2.35,1.68)
        music*=env((0,.76),(18,.89),(22,.71),(27,.48),(29,.89),(34,1.21),(39,1.34),(45,1.16),(47,.12),(50,.37),(54,.95),(59,.91),(63,.55),(68,.72))[:,None]
        bed(-45,64,514,env((0,1),(15,.67),(23,.53),(29,.76),(49,1.22),(58,.43),(64,.89),(68,.44)))
        bed(-51,1431,3442,env((0,.55),(8,.93),(16,.4),(23,.71),(44,.51),(47,1),(49,.03),(60,.58),(68,.17)))
        gust(0,4.9,.014,-.28)
        for v in (.69,2.98,3.66,29.38,31.99,33.92,35.91,42.1,51.26,54.54,56.67,59.73):
            creak(v,.67,-.43,.024)
        for j in range(5):crumple(5.17+j*.84,.15,.12,.009,7)
        creak(10.13,.72,.21,.035);crumple(11.21,1.76,.25,.019,57)
        wood(14.85,.053,.14,.8);wood(15.09,.024,.14,1.21)
        crumple(18.01,.88,-.25,.062,80)
        gust(17.84,1.41,.018,.2)
        for j in range(16):
            u=22+5.36*j/16
            scratch(u,.234+.047*(j%2),-.15+.022*j,.036)
            wood(u,.01,-.16+.019*j,.79)
        thud(27.41,.127);crumple(27.45,.91,.03,.037,40)
        for v in [32.1,33.62,35.21,37.28,40.69,41.03,41.49,41.96,42.43,42.89,43.34,43.87,44.36,44.81,45.27]:
            step(v,.59*math.sin(v*2.07),.09 if v<38 else .072)
        scratch(37.84,2.41,.27,.027)
        gust(45.94,2.61,.036,.12)
        for j in range(6):crumple(49.12+j*.271,1.19,(-1)**j*.39,.024,48)
        thud(50.29,.14);gust(49.38,4.29,.022,.14)
        for j in range(6):step(57.85+j*.37,.49*math.sin(j),.056)
        scratch(61.76,1.65,.17,.025);thud(64,.12)
        gust(63.89,4.06,.014)
    else:
        cut(.31,7.93,16.32,2.71,.31,.61)
        cut(8.92,.04,7.6,2.52,.19,.68)
        cut(16.1,17.76,36.91,1.03,.79,1.66)
        cut(35.11,8.02,15.69,1.19,.53,2.1)
        cut(43.31,37.02,57.71,-1.71,.68,1.92)
        music*=env((0,1.16),(8,1.13),(14,.78),(20,.83),(28,.87),(34,.98),(36,.69),(39,.38),(41,.26),(43,.32),(47,1.08),(49,.84),(53,1.04),(63,.84))[:,None]
        bed(-47,105,1280,env((0,1),(9,.81),(21,.54),(32,.76),(40,.53),(48,.64),(53,.54),(64,.9)))
        bed(-53,2250,6980,env((0,.66),(12,.86),(32,.56),(42,.31),(58,1),(64,.52)))
        for v in (.01,6.47,10.62,17.78,22.04,30.15,35.01,39.98,45.31,49.18,52.77,57.18,60.03):
            gust(v,2.5,.011,.36*math.sin(v))
        for j,v in enumerate([5.09,7.71,9.34,10.67,11.89,12.74,14.27,15.48,17.37]):
            creak(v,.52,.28*(-1)**j,.02)
        for j,v in enumerate([12.95,13.53,15.32,15.89,17.69,18.38,19.77,21.35,23.62,24.65,26.43,27.11,28.82,31.25,37.81,39.29,41.51,43.97]):
            crumple(v,.61,(-1)**j*.32,.016,21)
        for j,v in enumerate([13.6,15.76,21.66,25.71,28.04,39.1,40.21,43.04]):
            pan=-.46 if j in [0,2,7] else .47
            wood(v,.023,pan,1.79)
            if j in (3,4,5,6,7):
                pin(v+.007,.052 if j in (3,4,7) else .024,pan,.69+.09*(j%2))
        for i0 in (30.14,30.72,31.27):step(i0,.57,.046)
        crumple(55.81,1.12,-.23,.032,36);crumple(56.78,1.32,-.32,.044,72)
        wood(58.09,.021,.21,.78);pin(60.11,.017,-.23,.92)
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
    title=['名字','香火','一样的红鸡蛋'][i];ep=['纸上身','一身轻重','恰逢春'][i]
    out=base.parents[1]/ep/(ep+'-S01E02-'+title+'.mp4')
    subprocess.run([ff,'-hide_banner','-nostdin','-loglevel','error','-y','-i',str(base/('scene%d.mp4'%i)),'-i',str(base/('mix%d.wav'%i)),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','224k','-ar','48000','-metadata','title='+ep+' · 第一季第二集《'+title+'》','-metadata','album=浮生有相','-movflags','+faststart',str(out)],check=True)
if __name__=='__main__':
 for i in range(3):score(i);mux(i)
