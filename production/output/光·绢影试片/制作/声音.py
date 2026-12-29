from pathlib import Path
import sys, os
import numpy as np, soundfile as sf
from scipy import signal
here=Path(__file__).resolve().parent
os.chdir(here)
sys.path.insert(0,str(Path('../../先导片/制作').resolve()))
import foley as F
R=48000;N=55*R
F.N=N;F.D=55;F.t=t=np.arange(N)/R;F.r=r=np.random.default_rng(8489);F.a=np.zeros((N,2))
def env(*pts):return np.interp(t,*zip(*pts))
def stereo(s,v):return s*v[:,None]
def read(p):
 a,s=sf.read(p)
 assert s==R and a.shape[1]==2
 return a
score=read(next(here.glob('music-55s-*.wav')))
assert len(score)==N
# 取同一 IP 原创主题曲开篇的两次呼吸
theme=read(next(Path('../../音乐/浮生有相').glob('*纯音乐版.wav')))
def follow(a,target,cap):
 m=int(R/5)
 y=np.sqrt(np.mean(a.reshape((-1,m,2))**2,axis=(1,2)))
 z=np.maximum(.001,np.convolve(y,[.08,.22,.4,.22,.08],mode='same'))
 gain=np.clip((target/z)**.77,.28,cap)
 return stereo(a,np.interp(t,np.arange(len(gain))*.2+.10,gain))
mix=follow(score,.032,5.7)
mix=stereo(mix,env((0,.89),(4.2,1),(5.1,.79),(10.5,1),(16,1.24),(29,1.0),(33,1.15),(34.6,.65),(37,.78),(38,1),(41,1.23),(46.3,1.33),(52,1.1),(55,.42)))
lay=np.zeros_like(mix)
start=round(9.24*R)
lay[start:]=theme[:N-start]
mix+=stereo(follow(lay,.037,2.41),env((0,0),(9.24,0),(11.13,.74),(13.4,.89),(17.8,1.04),(20.81,.62),(22,.36),(25.5,.48),(27.2,.61),(29.64,.81),(31,.77),(33.92,0),(39.55,0),(41.4,.44),(44.65,.76),(46.51,.34),(48.6,.9),(50.5,.87),(51.76,.41),(52.25,0)))
# 下雨的车站、轨缝、雨滴
ramp=env((0,.67),(2,.87),(4.96,.64),(5.69,.034),(28,.027),(34.5,.01),(37.89,.014),(39.51,.73),(42,.85),(43.93,.34),(46.5,.19),(51.13,.089),(52.2,.49),(54.84,.31),(55,0))
for i in range(2):
 mix[:,i]+=ramp*(.012*F.noise(N,900,6100)+.013*F.noise(N,104,482))
for i in range(6):
 u=.12+i*.911
 F.wood(u,.012,-.65,.44);F.wood(u+.145,.017,.29,.47);F.thud(u+.095,.036)
F.pin(1.42,.041,.26,.57);F.pin(1.625,.025,.64,.572)
F.gust(2.66,2.95,.013,-.51)
F.gong(5.53,.027,-.12,1.06)
for j in range(7):
 F.gust(6.25+1.13*j,1.21,.0061,-.58+.17*j)
for j in range(13):
 F.crumple(7.8+j*.53,.63,r.uniform(-.72,.72),.009,18)
F.pin(13.82,.038,.36,1.076)
F.crumple(14.17,1.28,.34,.018,38)
F.gust(15.47,2.86,.019,.06)
F.pin(16.97,.044,-.09,1.19)
F.crumple(17.81,2.91,.17,.022,121)
F.gust(18.12,2.52,.013,.46)
for j,u in enumerate([21.45,22.84,24.26]):
 d=[-.42,.49,-.11][j]
 F.wood(u,.047,d,.77+j*.1)
 F.gust(u+.12,1.15,.011,d)
 F.crumple(u+.13,1.23,d,.022,44)
F.thud(26.07,.081)
for u in [27.3,28.64,29.66,30.82]:
 F.thud(u,.076);F.thud(u+.206,.038)
F.crumple(26.49,3.37,-.32,.026,196)
F.crumple(28.55,2.42,.31,.018,124)
F.crumple(30.51,2.19,.52,.028,183)
F.gust(30.09,3.58,.014,-.23)
F.wood(33.08,.042,.02,1.76)
F.pin(33.15,.029,-.48,1.04)
# 月亮一镜只留很淡的堂音
F.wood(38.11,.04,.15,.58)
F.creak(38.14,1.94,-.38,.015)
F.creak(38.82,1.93,.47,.011)
F.gust(38.37,3.7,.013,0)
for i in range(5):
 u=41.03+i*.66;d=.13*(-1)**i
 F.step(u,d,.039+i*.011)
 F.crumple(u,.55,d,.012,21)
F.pin(45.59,.026,.38,1.18)
F.thud(46.51,.082)
F.wood(46.53,.066,-.08,.69)
for j in range(13):
 u=46.85+j*.32
 F.crumple(u,.67,r.uniform(-.93,.93),.019+j*.00074,43)
F.gust(48.41,3.54,.015)
F.crumple(50.41,1.56,.0,.032,77)
F.pin(52.02,.049,.26,.57);F.pin(52.23,.028,.64,.572)
for i in [0,1]:
 F.a[:,i]+=F.echoes(F.a[:,1-i],.172)
mix+=F.a
mix=signal.sosfilt(signal.butter(2,35,fs=R,btype='highpass',output='sos'),mix,axis=0)
mix=stereo(mix,env((0,0),(.17,1),(53.88,1),(54.98,0)))
mix=.86*np.tanh(mix*3.24)
print('peak', np.max(abs(mix)),np.round(10*np.log10((mix.reshape(-1,R,2)**2).mean(axis=(1,2)))).astype(int))
sf.write('声场.wav',mix,R,subtype='PCM_24')
